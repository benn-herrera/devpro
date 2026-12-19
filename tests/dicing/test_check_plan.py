"""`devpro check-plan`: the plan form, the status document, and how the check verbs find and refuse their documents."""

import re
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import pytest

from tests.logcheck import Logged

RunVerb = Callable[[list[str]], tuple[int, str, str]]

# Problem phrases copied from the SPEC leaf check-plan, asserted only where they separate two breaches of one line.
STATE_NO_WORD = "State cell opens with no state word"
STATE_MORE = "State cell holds more than its state word"
RATING_NO_WORD = "Rating cell opens with no rating word"
RATING_MORE = "Rating cell holds more than its rating word"
RELEASE_ELSEWHERE = "`Release:` line is not the first non-blank line after the H1 heading"
RELEASE_NO_VERSION = "`Release:` line names no version"

# `<file>:<line>: <problem>: <found>; accepted: <accepted form>`, the found text in a code span padded with a
# space each side and delimited by one backtick more than its longest backtick run.
BREACH_LINE = re.compile(
    r"(?P<file>.+?):(?P<line>\d+): (?P<problem>.+?): "
    r"found (?:an empty cell|(?P<fence>`+) (?P<found>.*?) (?P=fence)); accepted: .+"
)
ACCEPTED_MARK = "; accepted: "

STATUS_HEADER = "| Package | State | Rating |"
STATUS_RULE = "|---|---|---|"
FIRST_ROW_LINE = 7  # `_plan` puts the H1 at line 1 and the first row after the header and its rule


def _breaches(err: str) -> list[tuple[str, int, str, str | None]]:
    """Each stderr breach line as its file, line number, problem and found text (None for an empty cell)."""
    parsed = []
    for line in err.splitlines():
        match = BREACH_LINE.fullmatch(line)
        assert match, line
        parsed.append((match["file"], int(match["line"]), match["problem"], match["found"]))
    return parsed


def _plan(
    rows: list[str],
    *,
    headings: list[str] | None = None,
    header: str = STATUS_HEADER,
    rule: str = STATUS_RULE,
    release: str | None = None,
) -> str:
    """A plan: the H1, an optional release line, the status table with its rows, then a heading per package."""
    ids = [row.split("|")[1].strip() for row in rows]
    heads = headings if headings is not None else [f"### {package} Work" for package in ids]
    lines = ["# Plan", ""]
    if release is not None:
        lines += [release, ""]
    return "\n".join([*lines, "## Status", "", header, rule, *rows, "", *heads, ""])


LANDED_ROW = "| P1 | landed | mechanical |"

# (plan text, expected breaches as (line, found, problem or None to leave unasserted), work packages)
PLAN_CASES = [
    pytest.param(
        _plan([LANDED_ROW, LANDED_ROW]),
        [(FIRST_ROW_LINE + 1, f"P1 (first row: line {FIRST_ROW_LINE})", None)],
        2,
        id="repeated-id",
    ),
    pytest.param(_plan(["| P 2 | landed | mechanical |"]), [(FIRST_ROW_LINE, "P 2", None)], 1, id="id-with-a-space"),
    pytest.param(
        _plan(["| P1 | Landed | mechanical |"]), [(FIRST_ROW_LINE, "Landed", STATE_NO_WORD)], 1, id="state-capitalized"
    ),
    pytest.param(
        _plan(["| P1 | **landed** | mechanical |"]), [(FIRST_ROW_LINE, "**landed**", None)], 1, id="state-in-markup"
    ),
    pytest.param(_plan(["| P1 |  | mechanical |"]), [(FIRST_ROW_LINE, None, None)], 1, id="state-empty"),
    pytest.param(
        _plan(["| P1 | landed today | mechanical |"]),
        [(FIRST_ROW_LINE, "landed today", STATE_MORE)],
        1,
        id="state-with-text",
    ),
    pytest.param(
        _plan(["| P1 | landed |"], header="| Package | State |", rule="|---|---|"),
        [(5, "| Package | State |", None)],
        1,
        id="no-rating-column",
    ),
    pytest.param(_plan(["| P1 | landed | high |"]), [(FIRST_ROW_LINE, "high", RATING_NO_WORD)], 1, id="rating-no-word"),
    pytest.param(
        _plan(["| P1 | landed | expert now |"]), [(FIRST_ROW_LINE, "expert now", RATING_MORE)], 1, id="rating-with-text"
    ),
    pytest.param(
        _plan(["| P1 | a`b | mechanical |"]), [(FIRST_ROW_LINE, "a`b", None)], 1, id="state-holding-a-backtick"
    ),
    pytest.param(
        "# Plan\n\nA paragraph.\n\nRelease: 1.2.3\n",
        [(5, "Release: 1.2.3", RELEASE_ELSEWHERE)],
        0,
        id="release-after-a-paragraph",
    ),
    pytest.param("# Plan\n\nRelease:\n", [(3, "Release:", RELEASE_NO_VERSION)], 0, id="release-without-a-version"),
    pytest.param(
        _plan([LANDED_ROW], headings=["### P1 Post-plan review"]),
        [(FIRST_ROW_LINE, "P1 Post-plan review", None)],
        1,
        id="review-without-burndown",
    ),
    pytest.param(
        _plan([LANDED_ROW], headings=["### P1 Post-plan burndown"]),
        [(FIRST_ROW_LINE, "P1 Post-plan burndown", None)],
        1,
        id="burndown-without-review",
    ),
    pytest.param(
        _plan(
            ["| P2 | landed | mechanical |", "| P3 | landed | mechanical |"],
            headings=["### P2 — Post-plan review", "### P3 Post-plan burndown"],
        ),
        [],
        2,
        id="review-beside-burndown",
    ),
    pytest.param(
        _plan([LANDED_ROW], headings=["### P10 Other"]),
        [(FIRST_ROW_LINE, "P1", None)],
        1,
        id="id-is-a-prefix-of-another",
    ),
    pytest.param("# Plan\n\nNo status table here.\n", [], 0, id="no-status-table"),
    pytest.param(
        _plan(
            [
                "| P1 | drafted | mechanical |",
                "| P2 | dispatchable | expert |",
                "| P3 | in progress | mechanical |",
                "| P4 | landed | expert |",
            ],
            release="Release: 1.2.3",
        ),
        [],
        4,
        id="in-form",
    ),
]


@pytest.mark.parametrize(("plan_text", "expected_breaches", "work_packages"), PLAN_CASES)
def test_plan_form_breaches(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
    plan_text: str,
    expected_breaches: list[tuple[int, str | None, str | None]],
    work_packages: int,
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "plan.md").write_text(plan_text, encoding="utf-8")

    status, out, err = run_verb(["check-plan", "plan.md"])

    assert out == f"plan checked: plan.md, work packages: {work_packages}, problems: {len(expected_breaches)}\n"
    assert status == (1 if expected_breaches else 0)
    breaches = _breaches(err)
    assert len(breaches) == len(expected_breaches)
    for (file, line, problem, found), (expected_line, expected_found, expected_problem) in zip(
        breaches, expected_breaches, strict=True
    ):
        assert file.endswith("plan.md")
        assert (line, found) == (expected_line, expected_found)
        if expected_problem is not None:
            assert problem == expected_problem
    for err_line in err.splitlines():
        logged.expect("warning", err_line)


PLAN_STATUS_TABLE = "## Status\n\n| Package | State | Rating |\n|---|---|---|\n| P1 | landed | mechanical |\n"
STATUS_DOCUMENT = "# Status\n\n## Status\n\n| Package | State | Rating |\n|---|---|---|\n| P1 | Landed | mechanical |\n"


@pytest.mark.parametrize(
    ("files", "plan_arg"),
    [
        pytest.param(
            {"ACTIVE_PLAN.md": f"# Plan\n\n{PLAN_STATUS_TABLE}\n### P1 Work\n"},
            "ACTIVE_PLAN.md",
            id="monolith",
        ),
        pytest.param(
            {
                "ACTIVE_PLAN/entry-point.md": f"# Plan\n\n{PLAN_STATUS_TABLE}",
                "ACTIVE_PLAN/work.md": "### P1 Work\n",
            },
            "ACTIVE_PLAN/entry-point.md",
            id="diced",
        ),
    ],
)
def test_status_document_holds_the_table(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
    files: dict[str, str],
    plan_arg: str,
) -> None:
    monkeypatch.chdir(tmp_path)
    for name, text in {**files, "ACTIVE_PLAN_STATUS.md": STATUS_DOCUMENT}.items():
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    status, out, err = run_verb(["check-plan", plan_arg])

    assert status == 1
    assert out == f"plan checked: {plan_arg}, work packages: 1, problems: 1\n"
    [(file, line, _, found)] = _breaches(err)
    assert file.endswith("ACTIVE_PLAN_STATUS.md")
    assert "ACTIVE_PLAN/" not in file
    assert (line, found) == (7, "Landed")
    logged.expect("warning", err.splitlines()[0])


# Messages copied from the SPEC leaves check-plan, check-design and check-roadmap.
BOTH_FORMS = "both forms of the active {noun} exist: {monolith} and {entry_point}: remove one"
CANNOT_READ = "cannot read: "


@dataclass(frozen=True)
class CheckVerb:
    name: str
    monolith: str
    tree: str | None  # the diced form's directory, None where the verb has no diced form
    no_active: str
    not_a_file: str
    breaching_text: str  # a document the verb would report a breach of, were it read

    @property
    def noun(self) -> str:
        return self.name.removeprefix("check-")


CHECK_PLAN = CheckVerb(
    name="check-plan",
    monolith="ACTIVE_PLAN.md",
    tree="ACTIVE_PLAN",
    no_active="no active plan in {root}",
    not_a_file="no such plan file: {arg} (name a plan's markdown file, or a diced plan's entry-point.md)",
    breaching_text=_plan(["| P1 | Landed | mechanical |"]),
)
CHECK_DESIGN = CheckVerb(
    name="check-design",
    monolith="ACTIVE_DESIGN.md",
    tree="ACTIVE_DESIGN",
    no_active="no active design in {root}",
    not_a_file="no such design file: {arg} (name a design's markdown file, or a diced design's entry-point.md)",
    breaching_text="Just prose.\n",
)
CHECK_ROADMAP = CheckVerb(
    name="check-roadmap",
    monolith="ROADMAP.md",
    tree=None,
    no_active="no roadmap in {root}",
    not_a_file="no such roadmap file: {arg} (name a roadmap's markdown file)",
    breaching_text="Just prose.\n",
)

DOCUMENT_CASES = [
    (CHECK_PLAN, "no-document"),
    (CHECK_PLAN, "both-forms"),
    (CHECK_PLAN, "unreadable-diced-file"),
    (CHECK_PLAN, "unreadable-status-document"),
    (CHECK_PLAN, "not-a-file"),
    (CHECK_DESIGN, "no-document"),
    (CHECK_DESIGN, "both-forms"),
    (CHECK_DESIGN, "unreadable-diced-file"),
    (CHECK_DESIGN, "not-a-file"),
    (CHECK_ROADMAP, "no-document"),
    (CHECK_ROADMAP, "not-a-file"),
]


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


@pytest.mark.parametrize(
    ("verb", "case"), [pytest.param(verb, case, id=f"{verb.name}-{case}") for verb, case in DOCUMENT_CASES]
)
def test_check_verbs_find_and_refuse_their_documents(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb, logged: Logged, verb: CheckVerb, case: str
) -> None:
    base = tmp_path.resolve()
    project = base / "sub"
    (base / ".git").mkdir()
    (project / ".git").mkdir(parents=True)
    (project / "x").mkdir()
    _write(base / verb.monolith, verb.breaching_text)  # above the nearest .git, so never read
    monkeypatch.chdir(project)
    argv = [verb.name]

    if case == "no-document":
        monkeypatch.chdir(project / "x")
        assert run_verb(argv) == (0, verb.no_active.format(root=project) + "\n", "")
        return
    if case == "both-forms":
        assert verb.tree is not None
        _write(project / verb.monolith, verb.breaching_text)
        _write(project / verb.tree / "entry-point.md", verb.breaching_text)
        expected = BOTH_FORMS.format(
            noun=verb.noun,
            monolith=project / verb.monolith,
            entry_point=project / verb.tree / "entry-point.md",
        )
    elif case == "unreadable-diced-file":
        assert verb.tree is not None
        _write(project / verb.tree / "entry-point.md", verb.breaching_text)
        (project / verb.tree / "gone.md").symlink_to(base / "nowhere.md")
        expected = CANNOT_READ
    elif case == "unreadable-status-document":
        _write(project / verb.monolith, verb.breaching_text)
        (project / "ACTIVE_PLAN_STATUS.md").symlink_to(base / "nowhere.md")
        expected = CANNOT_READ
    else:
        (project / "adir").mkdir()
        argv.append("adir")
        expected = verb.not_a_file.format(arg="adir")

    status, out, err = run_verb(argv)

    assert status == 2
    assert out == ""
    assert ACCEPTED_MARK not in err
    if expected == CANNOT_READ:
        unreadable = [line for line in err.splitlines() if line.startswith(CANNOT_READ) and line.endswith(".md")]
        assert unreadable
        for line in unreadable:
            logged.expect("error", line)
    else:
        assert err.splitlines()[-1].endswith(expected)
        if case == "both-forms":
            logged.expect("error", expected)


@pytest.mark.parametrize(
    ("argv", "expected_fragments"),
    [
        pytest.param(
            ["check-plan"],
            [
                "no project root: neither / nor any directory above it holds .git; run devpro check-plan inside a "
                "project, or name the plan to check: devpro check-plan <plan>"
            ],
            id="check-plan",
        ),
        pytest.param(
            ["check-design"],
            [
                "no project root: neither / nor any directory above it holds .git",
                "devpro check-design",
                "devpro check-design <design>",
            ],
            id="check-design",
        ),
        pytest.param(
            ["check-roadmap"],
            [
                "no project root: neither / nor any directory above it holds .git",
                "devpro check-roadmap",
                "devpro check-roadmap <roadmap>",
            ],
            id="check-roadmap",
        ),
        pytest.param(
            ["edit-plan-ticket", "--note=x", "P1"],
            ["no project root: run devpro edit-plan-ticket inside a project"],
            id="edit-plan-ticket",
        ),
    ],
)
def test_verbs_refuse_without_a_project_root(
    monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb, logged: Logged, argv: list[str], expected_fragments: list[str]
) -> None:
    if Path("/.git").exists():
        pytest.skip("the file-system root holds .git, so a project root is found there")
    monkeypatch.chdir("/")

    status, out, err = run_verb(argv)

    assert status == 2
    assert out == ""
    message_line = err.splitlines()[-1]
    for fragment in expected_fragments:
        assert fragment in message_line
    logged.expect("error", message_line)
