"""devpro: agent definitions as code.

A definition module is its rendered text with holes: `DEFINITIONS`, a tuple of
`Definition` values whose body is a string built at import from the module's
own triple-quoted text and the shared text of `devpro.clauses`, so two
definitions cannot disagree about text they share. The only holes left for
render time are the placeholders `vocabulary.hole` spells for a harness string
or a family overlay anchor, filled once by `render.filled_body`.

    errors.py        the one error, InputError, reported as exit 2
    vocabulary.py    categories, tools, anchors, kinds, harness texts and the placeholder spelling
    loading.py       the one loader of the instance packages below
    definition.py    the Definition and SkillFile values: kind, output paths, frontmatter values, text
    clauses.py       shared text: constants, and small functions for text with slots
    harness.py       the harness dataclass, its `{plugin}` templates and their binding
    harnesses/       one module per harness, each defining HARNESS
    components.py    the one name every install takes and each optional component's member list
    identity.py      where the package sits, the installed wrapper's path and the marks devpro recognizes
                     its own text by; it imports nothing from the package
    family.py        the family dataclass and its overlays, and how to author one
    families/        one module per family, each defining FAMILY
    context.py       Render, the devpro settings file and the map's grammar
    definitions/     one module per definition, each defining DEFINITIONS; the modules that render
                     agents and skills sit in agents/ and skills/, the agents file's at the top
    render.py        definition to file text, the banner, the writer, and the agents file's text
    install/         the install modules: install_target.py, where an install lands; install_base.py,
                     what they share; install.py, the install itself; uninstall.py, the uninstall;
                     runner_file.py, the runner include lines, one per snippet set the install passes
                     in; agents_file.py, the agents-file install and the block's removal: the marker
                     span, the redirect file, and the rolling backup
    preflight.py     the install or uninstall run into a scratch copy first: up to date, --dry-run, or the
                     real run
    profiler/        the absorbed activity profiler: the capture, tree and page render, its hook wiring
    dashboard/       the dashboard verb's loopback server: the board and profiler views
    kanban/          the board panel the dashboard serves
    dicing/          the absorbed dicing engine: the dicing verbs, `check-links` and `check-tree`
    doccheck/        the plan, design and roadmap checks the check verbs run
    runner-snippets/ the shipped runner snippets a project install writes an include line for
    development-tools/ the development component's shipped scripts
    kb-tools/        the kbase component's shipped runner snippets
    cli.py           the argparse surface
    __main__.py      the `-m` entry

Usage, where `python3 -m devpro` is the same command as `devpro`; a checkout
runs it from the repository root with that root on PYTHONPATH:

    devpro install TARGET [--components=CSV] [--subdir DIR] [--verbose]
        [--dry-run] [--harness NAME] [--family NAME] [--config-file=FILE]
    devpro uninstall TARGET [--harness=NAME] [--subdir=DIR] [--dry-run]
    devpro --version

and, only where the environment's DEVPRO_DEV is 1, the maintainer verbs:

    devpro dev-render --out DIR [--components=CSV] [--harness NAME] [--family NAME]
        [--config-file=FILE]
    devpro render-agents-file HARNESS OUT [--components=CSV]
    devpro harness NAME KEY

The one name is `components.NAME`: every install writes it, and every `{plugin}` template fills it.
`--components` turns optional components on, comma-separated. The render is deterministic:
the text of every file is a function of the definition, the components, the harness,
the family and the category map, and of nothing else.
"""

# The floor, checked before any other module of this package is imported: every module after this one
# may use the floor's syntax, and this one must not. `sys` is built in, so it is here with no import of
# this package above it; an interpreter older than the floor runs only the version test, whose
# `version_info` is read with `getattr` so no syntax but this statement's is on the path to the refusal.
import sys

if getattr(sys, "version_info") < (3, 11):
    _running = "%s.%s.%s" % tuple(sys.version_info[:3])
    sys.stderr.write("error: devpro needs Python 3.11 or later, running under %s (%s)\n" % (_running, sys.executable))
    sys.exit(1)

__version__ = "0.20.3"
