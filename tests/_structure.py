"""The source rules a definition module and the clauses module are written to, checked over their
syntax trees. Nothing here runs at render: the suite asserts `check_structure` empty over the
package, and proves each rule on a fixture. `definition_paths` is the one walk of the definition
modules, subpackages included, `definition_sources` the one reader of their text as discovery
groups it, a definition package as one source, and `kbase_skill_output_paths` the one reader of the
definitions themselves: a test needing a definition's paths takes them from the definition rather
than spelling them a second time.

A definition module holds imports, string constants and `DEFINITIONS`. Its constants are string
literals or f-strings over its own constants. A definition package's module also takes the names it
imports from a sibling as its own, and holds its bodies as constants walked under the body= rule.
Its only calls are `Definition(...)` as a
`DEFINITIONS` element, `SkillFile(...)` as a `files=` element, and, inside a `body=` or
`description=` value or a `SkillFile` body, `clauses.<name>(...)` and `<constant>.format(...)` on one of its string literals,
every argument a string literal or a constant. The clauses module holds string constants and text
functions: at most three keyword-only parameters, one returned string over the parameters and its
constants, and no call.
"""

import ast
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

from devpro.definitions import discover, is_private
from devpro.install.install_base import KBASE_SKILL_DIR, PACKAGE_ROOT
from devpro.vocabulary import Kind

TEXT_MODULE = "clauses.py"
CLAUSES = "clauses"

ASSIGNMENT_RULE = (
    "a module-level assignment is a string literal, an f-string over the module's constant names, or a tuple of "
    "those names"
)
CALL_RULE = (
    "a definition module calls only Definition(...) in DEFINITIONS, SkillFile(...) in a files= value, and "
    "clauses.<name>(...) or .format(...) on a string literal inside a body= or description= value"
)
ARGUMENT_RULE = "an argument to a text function or a .format is a string literal or a module-level constant"
BODY_RULE = "a body= or description= expression is a module constant, a clauses.<name>, or a permitted call"
DEFINITION_CALL_RULE = "a Definition(...) in DEFINITIONS takes keyword arguments only"
FILES_RULE = "files= is a tuple of SkillFile(path=<string literal>, body=<body>) calls"
FUNCTION_RULE = (
    "a text function takes at most three keyword-only parameters and returns one string over its "
    "parameters and module constants, with no call"
)
DEFINITION_TOP_RULE = "a definition module's top level holds only imports, string constants and DEFINITIONS"
TEXT_TOP_RULE = "the text module's top level holds only string constants and text functions"
IMPORT_RULE = "the clauses module is imported only as `from devpro import clauses`"
FOLDER_KIND_RULE = "a module under agents/ declares Kind.AGENT, under skills/ Kind.SKILL, and one at the top neither"
PACKAGE_IMPORT_RULE = (
    "a definition package's modules import names one way: skill.py from no sibling, each other module from "
    "skill.py alone, and __init__.py from the others"
)


def definition_paths() -> tuple[Path, ...]:
    """Every definition module's path, its subpackages and each definition package's modules walked, in
    path order; a module below a "_"-prefixed segment is the subpackages' own and is not one, and an
    `__init__.py` is one only where it is a definition package's."""
    root = PACKAGE_ROOT / "definitions"
    return tuple(
        sorted(
            path
            for path in root.rglob("*.py")
            if not is_private(path.relative_to(root).parent.parts)
            and (
                not is_private((path.name,))
                or (path.name == f"{INIT_MODULE}.py" and _is_definition_package(path.parent))
            )
        )
    )


def definition_sources() -> dict[str, str]:
    """Each definition source's dotted name, as discovery names it, mapped to one module's source text: a
    definition module's own, and a definition package's as `joined_package_source` joins it."""
    sources = {}
    for path in definition_paths():
        package = _package_module(path)
        if package is None:
            sources[_dotted(path.with_suffix(""))] = path.read_text(encoding="utf-8")
        elif package.stem == INIT_MODULE:
            sources[_dotted(path.parent)] = joined_package_source(package.sources)
    return sources


def _dotted(path: Path) -> str:
    return ".".join(path.relative_to(PACKAGE_ROOT.parent).parts)


def joined_package_source(sources: dict[str, str]) -> str:
    """A definition package's modules, given as source by stem, as one module's source: `skill.py`, the
    supporting files' modules and `__init__.py` in that order, each relative import dropped and each
    `body=` naming a sibling's constant given that constant's source text — so a reader of one module's
    `Definition(...)` calls reads the package whole, its bodies where the calls name them."""
    order = [SHARED_MODULE, *sorted(set(sources) - {SHARED_MODULE, INIT_MODULE}), INIT_MODULE]
    values: dict[str, str] = {}
    joined = []
    for stem in order:
        source = sources[stem]
        tree = ast.parse(source)
        spans: list[tuple[ast.stmt | ast.expr, str]] = [
            (node, "") for node in tree.body if isinstance(node, ast.ImportFrom) and node.level
        ]
        if stem == INIT_MODULE:
            spans += [
                (node.value, values[node.value.id])
                for node in ast.walk(tree)
                if isinstance(node, ast.keyword)
                and node.arg == "body"
                and isinstance(node.value, ast.Name)
                and node.value.id in values
            ]
        else:
            values |= {name: _segment(source, value) for name, value in _constants(tree).items()}
        joined.append(_spliced(source, spans))
    return "\n".join(joined)


def _segment(source: str, node: ast.expr) -> str:
    text = ast.get_source_segment(source, node)
    assert text is not None, "a parsed node carries its position"
    return text


def _spliced(source: str, spans: list[tuple[ast.stmt | ast.expr, str]]) -> str:
    """`source` with each node's text replaced by its paired text. A node's column is a UTF-8 byte offset,
    so the splice runs over the encoded source."""
    encoded = source.encode("utf-8")
    starts = [0]
    for line in encoded.splitlines(keepends=True):
        starts.append(starts[-1] + len(line))

    def offset(line: int | None, column: int | None) -> int:
        assert line is not None and column is not None, "a parsed node carries its position"
        return starts[line - 1] + column

    for node, text in sorted(spans, key=lambda span: offset(span[0].lineno, span[0].col_offset), reverse=True):
        start = offset(node.lineno, node.col_offset)
        end = offset(node.end_lineno, node.end_col_offset)
        encoded = encoded[:start] + text.encode("utf-8") + encoded[end:]
    return encoded.decode("utf-8")


def kbase_skill_output_paths() -> tuple[PurePosixPath, ...]:
    """The kbase skill's rendered paths — its router and every reference beneath it — read off its
    definition: one definition owns the directory, so a run keeps or drops the set whole."""
    (definition,) = (
        defn
        for _, entries in discover()
        for defn in entries
        if defn.kind is Kind.SKILL and defn.output_path.parent == PurePosixPath(KBASE_SKILL_DIR)
    )
    return definition.output_paths


def carried_clauses(source: str) -> dict[str, set[str]]:
    """For each `Definition(...)` call in a definition module's source, its `name=` literal mapped to
    the `clauses.<name>` attributes the call names, whether read or called."""
    return {
        name: {node.attr for node in ast.walk(call) if _is_clause(node)} for name, call in _definition_calls(source)
    }


def _definition_calls(source: str) -> Iterator[tuple[str, ast.Call]]:
    """Each `Definition(...)` call in a definition module's source, with its `name=` literal; a
    `name=` that is not a string literal raises ValueError."""
    for call in ast.walk(ast.parse(source)):
        if not (isinstance(call, ast.Call) and isinstance(call.func, ast.Name) and call.func.id == "Definition"):
            continue
        name = next((keyword.value for keyword in call.keywords if keyword.arg == "name"), None)
        if not (name is not None and _is_literal(name)):
            raise ValueError(f"line {call.lineno}: a Definition(...) call's name= is not a string literal")
        yield name.value, call


@dataclass(frozen=True)
class ClauseNode:
    """A clauses-module constant or text function: the names its string interpolates, in order, and
    for a text function each keyword parameter mapped to its constant default, or None where the
    default is a literal or absent."""

    edges: tuple[str, ...]
    defaults: dict[str, str | None]


@dataclass(frozen=True)
class ClauseRoot:
    """A `clauses.<name>` a body names, with the keyword parameters a call to it passes."""

    name: str
    passed: frozenset[str]


Reach = tuple[str, tuple[str, ...]]
"""Where a node was reached: the label of the roots that reached it, and the chain from the root."""


def clause_graph(source: str) -> dict[str, ClauseNode]:
    """Every constant and text function of the clauses module's source, by name."""
    graph = {}
    for node in ast.parse(source).body:
        if name := _target(node):
            graph[name] = ClauseNode(edges=_interpolated(node.value), defaults={})
        elif isinstance(node, ast.FunctionDef):
            returned = next(statement.value for statement in node.body if isinstance(statement, ast.Return))
            defaults = {
                argument.arg: default.id if isinstance(default, ast.Name) else None
                for argument, default in zip(node.args.kwonlyargs, node.args.kw_defaults)
            }
            graph[node.name] = ClauseNode(edges=_interpolated(returned), defaults=defaults)
    return graph


def body_roots(source: str, graph: dict[str, ClauseNode]) -> dict[tuple[str, str | None], tuple[ClauseRoot, ...]]:
    """For each body in a definition module's source, keyed by its definition's `name=` and its
    `SkillFile` `path=` (None for the definition's own body), the `clauses.<name>` it names in source
    order. A text-function call's argument is listed once for each time the function, per `graph`,
    interpolates that parameter."""
    roots = {}
    for name, call in _definition_calls(source):
        keywords = {keyword.arg: keyword.value for keyword in call.keywords}
        roots[name, None] = tuple(_clause_roots(keywords["body"], graph))
        for file in keywords["files"].elts if "files" in keywords else ():
            file_keywords = {keyword.arg: keyword.value for keyword in file.keywords}
            roots[name, file_keywords["path"].value] = tuple(_clause_roots(file_keywords["body"], graph))
    return roots


def repeated_clause_reaches(
    graph: dict[str, ClauseNode], rooted: list[tuple[str, tuple[ClauseRoot, ...]]], *, uncounted: frozenset[str]
) -> list[tuple[str, Reach, Reach]]:
    """Each node a depth-first walk from the labeled roots reaches a second time, with the reach that
    came first and the repeat. A node in `uncounted` is not walked; nothing below a repeat is walked,
    so a node is never reported under a parent already reported. A parameter's constant default is
    an edge only where the root's call does not pass that parameter."""
    first: dict[str, Reach] = {}
    repeats = []

    def visit(name: str, *, label: str, chain: tuple[str, ...], passed: frozenset[str]) -> None:
        if name in uncounted:
            return
        path = (*chain, name)
        if name in first:
            repeats.append((name, first[name], (label, path)))
            return
        first[name] = (label, path)
        node = graph[name]
        for edge in node.edges:
            if edge in node.defaults:
                default = node.defaults[edge]
                if default is None or edge in passed:
                    continue
                edge = default
            visit(edge, label=label, chain=path, passed=frozenset())

    for label, roots in rooted:
        for root in roots:
            visit(root.name, label=label, chain=(), passed=root.passed)
    return repeats


def _interpolated(value: ast.expr) -> tuple[str, ...]:
    """The bare names an f-string interpolates, in order; none for a string literal."""
    if not isinstance(value, ast.JoinedStr):
        return ()
    return tuple(part.value.id for part in value.values if isinstance(part, ast.FormattedValue))


def _clause_roots(node: ast.AST, graph: dict[str, ClauseNode]) -> list[ClauseRoot]:
    if isinstance(node, ast.Call) and _is_clause(node.func):
        edges = graph[node.func.attr].edges
        roots = [ClauseRoot(node.func.attr, frozenset(keyword.arg for keyword in node.keywords))]
        for keyword in node.keywords:
            roots += _clause_roots(keyword.value, graph) * edges.count(keyword.arg)
        return roots
    if _is_clause(node):
        return [ClauseRoot(node.attr, frozenset())]
    return [root for child in ast.iter_child_nodes(node) for root in _clause_roots(child, graph)]


def _is_clause(node: ast.AST) -> bool:
    return isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == CLAUSES


def check_structure(paths: list[Path]) -> list[str]:
    """Every violation in the given files, as `<path>:<line>: <rule>`; the file named `clauses.py`
    is read as the clauses module, any other as a definition module, and the folder a definition
    module sits in fixes the kind its definitions declare — for a module of a definition package, the
    folder holding the package."""
    violations = []
    for path in paths:
        source = path.read_text(encoding="utf-8")
        text_module = path.name == TEXT_MODULE
        package = None if text_module else _package_module(path)
        violations += check_source(source, where=str(path), text_module=text_module, package=package)
        if not text_module:
            folder = path.parent.parent if package else path.parent
            violations += [f"{path}:{line}: {rule}" for line, rule in _folder_kind_violations(source, folder=folder)]
    return violations


@dataclass(frozen=True)
class PackageModule:
    """A module of a definition package — a package whose `__init__.py` assigns `DEFINITIONS`: its stem,
    and the source of every module of the package by stem."""

    stem: str
    sources: dict[str, str]


SHARED_MODULE = "skill"
"""The definition package's module whose constants the others import."""
INIT_MODULE = "__init__"


def _package_module(path: Path) -> PackageModule | None:
    """`path` as a module of the definition package its folder is, or None where the folder is no
    definition package."""
    if not _is_definition_package(path.parent):
        return None
    sources = {module.stem: module.read_text(encoding="utf-8") for module in path.parent.glob("*.py")}
    return PackageModule(stem=path.stem, sources=sources)


def _is_definition_package(directory: Path) -> bool:
    init = directory / f"{INIT_MODULE}.py"
    return init.is_file() and any(
        _target(node) == "DEFINITIONS" for node in ast.parse(init.read_text(encoding="utf-8")).body
    )


_FOLDER_KINDS = {"agents": Kind.AGENT, "skills": Kind.SKILL}


def _folder_kind_violations(source: str, *, folder: Path) -> list[tuple[int, str]]:
    """Each `Definition(...)` in `source` whose declared kind disagrees with `folder`, the folder its
    module, or its module's definition package, sits in: `agents/` an agent, `skills/` a skill, the
    package's top neither. A `kind=` that is not a `Kind` member reads as no declared kind."""
    expected = _FOLDER_KINDS.get(folder.name)
    violations = []
    for call in ast.walk(ast.parse(source)):
        if not (isinstance(call, ast.Call) and isinstance(call.func, ast.Name) and call.func.id == "Definition"):
            continue
        kind = next((keyword.value for keyword in call.keywords if keyword.arg == "kind"), None)
        named = isinstance(kind, ast.Attribute) and isinstance(kind.value, ast.Name) and kind.value.id == "Kind"
        declared = Kind.__members__.get(kind.attr) if named else None
        if expected is None:
            disagrees = declared in (Kind.AGENT, Kind.SKILL)
        else:
            disagrees = declared is not expected
        if disagrees:
            violations.append((call.lineno, FOLDER_KIND_RULE))
    return violations


def check_source(source: str, *, where: str, text_module: bool, package: PackageModule | None = None) -> list[str]:
    """`check_structure` for one module's source. Where `package` places it in a definition package, a
    name it imports from a sibling stands as one of its own constants, and a constant whose f-string
    names `clauses` is a body, walked under the body= rule; only `__init__.py` holds `DEFINITIONS`."""
    tree = ast.parse(source)
    found: list[tuple[int, str]] = []
    constants = _constants(tree)
    if package:
        imported, found = _sibling_imports(tree, package)
        constants |= imported
    for index, node in enumerate(tree.body):
        if index == 0 and isinstance(node, ast.Expr) and _is_literal(node.value):
            continue
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            if text_module:
                found.append((node.lineno, TEXT_TOP_RULE))
            elif _imports_text_wrongly(node):
                found.append((node.lineno, IMPORT_RULE))
        elif text_module and isinstance(node, ast.FunctionDef):
            if not _is_text_function(node, constants):
                found.append((node.lineno, FUNCTION_RULE))
        elif not text_module and _target(node) == "DEFINITIONS":
            if package and package.stem != INIT_MODULE:
                found.append((node.lineno, DEFINITION_TOP_RULE))
            else:
                found += _definitions_violations(node, constants)
        elif isinstance(node, ast.Assign) and _target(node):
            if package and _names_clauses(node.value):
                found += _body_violations(node.value, constants)
            elif not _is_constant_text(node.value, names=_plain(constants), tuple_of_names=text_module):
                found.append((node.lineno, ASSIGNMENT_RULE))
        else:
            found.append((node.lineno, TEXT_TOP_RULE if text_module else DEFINITION_TOP_RULE))
    return [f"{where}:{line}: {rule}" for line, rule in sorted(set(found))]


def _sibling_imports(tree: ast.Module, package: PackageModule) -> tuple[dict[str, ast.expr], list[tuple[int, str]]]:
    """The constants a definition package's module imports by name from its siblings, each with the value
    the sibling binds it to, and each relative import off the package's one-way shape as a violation."""
    imported: dict[str, ast.expr] = {}
    found = []
    for node in tree.body:
        if not (isinstance(node, ast.ImportFrom) and node.level):
            continue
        if package.stem == INIT_MODULE:
            allowed = node.module not in (None, INIT_MODULE)
        else:
            allowed = package.stem != SHARED_MODULE and node.module == SHARED_MODULE
        if node.level != 1 or not allowed or node.module not in package.sources:
            found.append((node.lineno, PACKAGE_IMPORT_RULE))
            continue
        exported = _constants(ast.parse(package.sources[node.module]))
        for alias in node.names:
            if alias.asname is not None or alias.name not in exported:
                found.append((node.lineno, PACKAGE_IMPORT_RULE))
            else:
                imported[alias.name] = exported[alias.name]
    return imported, found


def _names_clauses(value: ast.expr) -> bool:
    return any(_is_clause(node) for node in ast.walk(value))


def _plain(constants: dict[str, ast.expr]) -> dict[str, ast.expr]:
    """`constants` less the bodies: a constant naming `clauses` is a definition package's body, which
    stands only as a whole `body=` value, so nothing a call returns reaches a second substitution."""
    return {name: value for name, value in constants.items() if not _names_clauses(value)}


def _target(node: ast.stmt) -> str:
    """The one name a single-target assignment binds, or ""."""
    if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
        return node.targets[0].id
    return ""


def _constants(tree: ast.Module) -> dict[str, ast.expr]:
    """Every module-level single-name assignment but DEFINITIONS, by name, with its value."""
    return {_target(node): node.value for node in tree.body if _target(node) not in ("", "DEFINITIONS")}


def _is_literal(node: ast.expr) -> bool:
    return isinstance(node, ast.Constant) and isinstance(node.value, str)


def _is_constant_text(node: ast.expr, *, names: dict[str, ast.expr] | set[str], tuple_of_names: bool = False) -> bool:
    """A string literal; an f-string whose every expression is a bare name among `names`; or, where
    `tuple_of_names`, a tuple of bare names among `names`."""
    if _is_literal(node):
        return True
    if tuple_of_names and isinstance(node, ast.Tuple):
        return all(isinstance(element, ast.Name) and element.id in names for element in node.elts)
    return isinstance(node, ast.JoinedStr) and all(
        part.conversion == -1
        and part.format_spec is None
        and isinstance(part.value, ast.Name)
        and part.value.id in names
        for part in node.values
        if isinstance(part, ast.FormattedValue)
    )


def _imports_text_wrongly(node: ast.Import | ast.ImportFrom) -> bool:
    if isinstance(node, ast.Import):
        return any(alias.name == f"devpro.{CLAUSES}" for alias in node.names)
    if node.module == f"devpro.{CLAUSES}":
        return True
    return node.module == "devpro" and any(alias.name == CLAUSES and alias.asname is not None for alias in node.names)


def _is_text_function(node: ast.FunctionDef, constants: dict[str, ast.expr]) -> bool:
    arguments = node.args
    if node.decorator_list or arguments.posonlyargs or arguments.args or arguments.vararg or arguments.kwarg:
        return False
    if len(arguments.kwonlyargs) > 3:
        return False
    if not all(
        default is None or _is_literal(default) or (isinstance(default, ast.Name) and default.id in constants)
        for default in arguments.kw_defaults
    ):
        return False
    body = node.body[1:] if isinstance(node.body[0], ast.Expr) and _is_literal(node.body[0].value) else node.body
    names = {argument.arg for argument in arguments.kwonlyargs} | set(constants)
    return (
        len(body) == 1
        and isinstance(body[0], ast.Return)
        and body[0].value is not None
        and _is_constant_text(body[0].value, names=names)
    )


def _definitions_violations(node: ast.stmt, constants: dict[str, ast.expr]) -> list[tuple[int, str]]:
    """DEFINITIONS is a non-empty tuple of Definition(...) calls; a call anywhere in it but in a body= or
    description= value or in a files= element is a violation, and in those only the permitted calls and
    names stand."""
    value = node.value if isinstance(node, ast.Assign) else None
    if not isinstance(value, ast.Tuple) or not value.elts:
        return [(node.lineno, DEFINITION_TOP_RULE)]
    found = []
    for element in value.elts:
        if not (
            isinstance(element, ast.Call) and isinstance(element.func, ast.Name) and element.func.id == "Definition"
        ):
            found.append((element.lineno, DEFINITION_TOP_RULE))
            continue
        if element.args:
            found.append((element.lineno, DEFINITION_CALL_RULE))
            continue
        for keyword in element.keywords:
            if keyword.arg in ("body", "description"):
                found += _body_violations(keyword.value, constants)
            elif keyword.arg == "files":
                found += _files_violations(keyword.value, constants)
            else:
                found += [(call.lineno, CALL_RULE) for call in ast.walk(keyword) if isinstance(call, ast.Call)]
    return found


def _files_violations(files: ast.expr, constants: dict[str, ast.expr]) -> list[tuple[int, str]]:
    """`files=` is a tuple of `SkillFile(path=<string literal>, body=<body>)` calls; each body is walked
    under the body= rule, and a call standing anywhere else in the value is a violation."""
    if not isinstance(files, ast.Tuple):
        return [(files.lineno, FILES_RULE)]
    found = []
    for element in files.elts:
        if not (
            isinstance(element, ast.Call) and isinstance(element.func, ast.Name) and element.func.id == "SkillFile"
        ):
            found.append((element.lineno, CALL_RULE))
            continue
        keywords = {keyword.arg: keyword.value for keyword in element.keywords}
        if element.args or None in keywords or set(keywords) != {"path", "body"}:
            found.append((element.lineno, FILES_RULE))
            continue
        if not _is_literal(keywords["path"]):
            found.append((keywords["path"].lineno, FILES_RULE))
        found += _body_violations(keywords["body"], constants)
    return found


def _body_violations(body: ast.expr, constants: dict[str, ast.expr]) -> list[tuple[int, str]]:
    if _is_literal(body) or _is_reference(body, constants):
        return []
    if not isinstance(body, ast.JoinedStr):
        return [(body.lineno, BODY_RULE)]
    constants = _plain(constants)
    found = []
    for part in body.values:
        if not isinstance(part, ast.FormattedValue):
            continue
        expression = part.value
        if part.conversion != -1 or part.format_spec is not None:
            found.append((expression.lineno, BODY_RULE))
        elif isinstance(expression, ast.Call):
            found += _call_violations(expression, constants)
        elif not _is_reference(expression, constants):
            found.append((expression.lineno, BODY_RULE))
    return found


def _is_reference(node: ast.expr, constants: dict[str, ast.expr]) -> bool:
    """A name among the module's constants, or `clauses.<name>`."""
    if isinstance(node, ast.Name):
        return node.id in constants
    return _is_clause(node)


def _call_violations(call: ast.Call, constants: dict[str, ast.expr]) -> list[tuple[int, str]]:
    function = call.func
    text_call = isinstance(function, ast.Attribute) and _is_reference(function, constants)
    receiver = function.value if isinstance(function, ast.Attribute) else None
    format_call = (
        isinstance(function, ast.Attribute)
        and function.attr == "format"
        and isinstance(receiver, ast.Name)
        and _is_literal(constants.get(receiver.id, ast.Constant(None)))
    )
    if not (text_call or format_call):
        return [(call.lineno, CALL_RULE)]
    values = [*call.args, *(keyword.value for keyword in call.keywords)]
    if any(keyword.arg is None for keyword in call.keywords) or not all(
        _is_literal(value) or _is_reference(value, constants) for value in values
    ):
        return [(call.lineno, ARGUMENT_RULE)]
    return []
