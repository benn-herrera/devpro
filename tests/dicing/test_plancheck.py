"""Unit tests for check_plan, check_design and check_roadmap: which document each checks with no
argument, their exit statuses, and the values each breach message carries."""

import errno
import io
import os
from pathlib import Path

import pytest

from devpro.dicing.dicedoc import dice
from devpro.doccheck import plancheck, planform
from devpro.doccheck.plancheck import check_design, check_plan, check_roadmap
from devpro.doccheck.planform import BreachKind, read_design, read_plan, read_roadmap

_TABLE = "| Package | State | Rating |\n|---|---|---|\n"
_CONFORMING = "# Plan\n\n## Status\n\n" + _TABLE + "| P1 | landed | expert |\n"
_BREACHING = "# Plan\n\n## Status\n\n" + _TABLE + "| P1 | done | expert |\n"


def _write(root: Path, files: dict[str, str]) -> None:
    for name, text in files.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text, encoding="utf-8")


def _run(plan, start: str = "") -> tuple[int, str, str]:
    """check_plan's status, stdout and stderr, run from start."""
    out, err = io.StringIO(), io.StringIO()
    status = check_plan(plan, start=start, stdout=out, stderr=err)
    return status, out.getvalue(), err.getvalue()


@pytest.mark.parametrize(
    "files, checked, status",
    [
        pytest.param({"ACTIVE_PLAN.md": _BREACHING}, "ACTIVE_PLAN.md", 1, id="monolith"),
        pytest.param({"ACTIVE_PLAN/entry-point.md": _BREACHING}, "ACTIVE_PLAN/entry-point.md", 1, id="tree"),
    ],
)
def test_default_is_the_active_plan(tmp_path, files, checked, status):
    project = tmp_path / "proj"
    (project / ".git").mkdir(parents=True)
    (project / "sub").mkdir()
    _write(project, files)

    got, out, err = _run(None, start=str(project / "sub"))

    assert got == status
    assert str(project / checked) in out
    assert str(project / checked) in err


def test_the_default_plan_reads_its_status_document(tmp_path):
    project = tmp_path / "proj"
    (project / ".git").mkdir(parents=True)
    (project / "sub").mkdir()
    _write(
        project,
        {
            "ACTIVE_PLAN.md": "# Plan\n\n## P1 — One\n",
            "ACTIVE_PLAN_STATUS.md": "## Status\n\n" + _TABLE + "| P1 | landed | expert |\n",
        },
    )

    status, out, err = _run(None, start=str(project / "sub"))

    assert (status, err) == (0, "")
    assert "work packages: 1" in out


@pytest.mark.parametrize(
    "plan, document",
    [
        pytest.param("ROADMAP_DESIGNS/T_PLAN.md", "ROADMAP_DESIGNS/T_PLAN_STATUS.md", id="set-aside-monolith"),
        pytest.param("ACTIVE_PLAN/entry-point.md", "ACTIVE_PLAN_STATUS.md", id="named-active-tree"),
    ],
)
def test_a_named_plan_reads_the_status_document_named_beside_it(tmp_path, plan, document):
    """The status document is the plan's name with `_STATUS` appended, beside the monolith or the
    tree's directory; a lookup of `ACTIVE_PLAN_STATUS.md` in the named plan's own directory misses
    both, and reads the plan's own breaching table instead."""
    project = tmp_path / "proj"
    (project / ".git").mkdir(parents=True)
    _write(
        project,
        {plan: _BREACHING + "\n## P1 — One\n", document: "## Status\n\n" + _TABLE + "| P1 | landed | expert |\n"},
    )

    status, out, err = _run(str(project / plan), start=str(project))

    assert (status, err) == (0, "")
    assert "work packages: 1" in out


@pytest.mark.parametrize(
    "row, problem",
    [
        pytest.param("| P1 | landed: a note | expert |", "State cell holds more than its state word", id="state"),
        pytest.param("| P1 | landed | expert: a note |", "Rating cell holds more than its rating word", id="rating"),
    ],
)
def test_a_cell_holding_text_after_its_word_is_a_breach(tmp_path, row, problem):
    """The row's note is its Notes cell: a reader taking the text after the word as a note passes
    the cell."""
    _write(tmp_path, {"plan.md": "## Status\n\n" + _TABLE + row + "\n\n## P1 — One\n"})
    plan = str(tmp_path / "plan.md")

    status, _, err = _run(plan)

    assert status == 1
    assert err.startswith(f"{plan}:5: {problem}: found ")


def test_an_unreadable_status_document_is_refused(tmp_path):
    project = tmp_path / "proj"
    (project / ".git").mkdir(parents=True)
    (project / "ACTIVE_PLAN.md").write_text(_CONFORMING, encoding="utf-8")
    document = project / "ACTIVE_PLAN_STATUS.md"
    document.symlink_to("missing.md")

    status, out, err = _run(None, start=str(project))

    assert (status, out) == (2, "")
    assert str(document) in err


def test_both_forms_of_the_active_plan_are_refused(tmp_path):
    project = tmp_path / "proj"
    (project / ".git").mkdir(parents=True)
    (project / "sub").mkdir()
    _write(project, {"ACTIVE_PLAN.md": _BREACHING, "ACTIVE_PLAN/entry-point.md": _CONFORMING})

    status, out, err = _run(None, start=str(project / "sub"))

    assert (status, out) == (2, "")
    assert str(project / "ACTIVE_PLAN.md") in err
    assert str(project / "ACTIVE_PLAN/entry-point.md") in err
    assert "remove one" in err


def test_both_forms_are_refused_before_a_dangling_link_in_the_tree_is_read(tmp_path):
    project = tmp_path / "proj"
    (project / ".git").mkdir(parents=True)
    _write(project, {"ACTIVE_PLAN.md": _BREACHING, "ACTIVE_PLAN/entry-point.md": _CONFORMING})
    (project / "ACTIVE_PLAN/leaf.md").symlink_to("missing.md")

    status, out, err = _run(None, start=str(project))

    assert (status, out) == (2, "")
    assert str(project / "ACTIVE_PLAN.md") in err
    assert str(project / "ACTIVE_PLAN/entry-point.md") in err
    assert "remove one" in err


def test_a_named_plan_is_checked_where_both_forms_exist(tmp_path):
    project = tmp_path / "proj"
    (project / ".git").mkdir(parents=True)
    _write(project, {"ACTIVE_PLAN.md": _BREACHING, "ACTIVE_PLAN/entry-point.md": _CONFORMING, "named.md": _BREACHING})

    status, out, err = _run(str(project / "named.md"), start=str(project))

    assert status == 1
    assert str(project / "named.md") in out
    assert str(project / "named.md") in err


def test_no_active_plan_passes(tmp_path):
    (tmp_path / ".git").mkdir()
    _write(tmp_path, {"ACTIVE_DESIGN.md": _BREACHING, "ACTIVE_PLAN/status.md": _BREACHING})

    status, out, err = _run(None, start=str(tmp_path))

    assert (status, err) == (0, "")
    assert str(tmp_path) in out


def test_a_plan_is_not_read_by_a_status_document_alone(tmp_path):
    (tmp_path / ".git").mkdir()
    _write(tmp_path, {"ACTIVE_PLAN_STATUS.md": _BREACHING, "ACTIVE_PLAN/status.md": _BREACHING})

    status, out, err = _run(None, start=str(tmp_path))

    assert (status, err) == (0, "")
    assert "no active plan" in out


def test_no_project_root_is_refused(tmp_path, monkeypatch):
    _write(tmp_path, {"ACTIVE_PLAN.md": _BREACHING})
    monkeypatch.setattr(planform.os.path, "lexists", lambda path: False)

    status, out, err = _run(None, start=str(tmp_path))

    assert (status, out) == (2, "")
    assert str(tmp_path) in err


@pytest.mark.parametrize(
    "text, kind",
    [
        pytest.param(
            "## Status\n\n" + _TABLE + "| P1 | drafted | expert |\n| P1 | drafted | expert |\n",
            BreachKind.ID_REPEATED,
            id="id-repeated",
        ),
        pytest.param("## Status\n\n" + _TABLE + "| P 1 | drafted | expert |\n", BreachKind.ID_SPACE, id="id-space"),
        pytest.param("## Status\n\n" + _TABLE + "| P1 | Landed | expert |\n", BreachKind.STATE_WORD, id="state-word"),
        pytest.param("# Plan\n\nIntro.\n\nRelease: 1\n", BreachKind.RELEASE_MISPLACED, id="release-misplaced"),
        pytest.param("# Plan\n\nRelease:\n", BreachKind.RELEASE_EMPTY, id="release-empty"),
        pytest.param(
            "## Status\n\n| Package | State |\n|---|---|\n| P1 | landed |\n",
            BreachKind.RATING_MISSING,
            id="rating-missing",
        ),
        pytest.param("## Status\n\n" + _TABLE + "| P1 | drafted | high |\n", BreachKind.RATING_WORD, id="rating-word"),
        pytest.param(
            "## Status\n\n" + _TABLE + "| P1 | drafted | expert |\n\n## P1 — Post-plan review\n",
            BreachKind.REVIEW_UNPAIRED,
            id="review-unpaired",
        ),
        pytest.param(
            "## Status\n\n" + _TABLE + "| P1 | drafted | expert |\n\n## P1 — Post-plan burndown\n",
            BreachKind.BURNDOWN_UNPAIRED,
            id="burndown-unpaired",
        ),
    ],
)
def test_breach_message_carries_file_line_found_and_accepted(tmp_path, text, kind):
    _write(tmp_path, {"plan.md": text})
    plan = str(tmp_path / "plan.md")
    breach = next(b for b in read_plan(plan).breaches if b.kind == kind)
    assert breach.kind == kind

    status, out, err = _run(plan)

    assert status == 1
    # A fixture plan may carry more than one breach at the same line with the same found (the ID);
    # the accepted text is the per-kind discriminator.
    (line,) = [line for line in err.splitlines() if breach.accepted in line]
    assert f"{plan}:{breach.line}" in line
    assert breach.found in line
    assert breach.accepted in line
    assert plan in out


@pytest.mark.parametrize(
    "row, found",
    [
        pytest.param("| P1 | a`b | expert |", "found `` a`b ``", id="backtick-in-the-text"),
        pytest.param("| P1 | drafted | |", "found an empty cell", id="empty-cell"),
    ],
)
def test_found_text_is_quoted_whole(tmp_path, row, found):
    _write(tmp_path, {"plan.md": "## Status\n\n" + _TABLE + row + "\n"})

    status, _, err = _run(str(tmp_path / "plan.md"))

    assert status == 1
    # The plan may carry a second breach (the missing-heading one) beside the named one.
    (line,) = [line for line in err.splitlines() if found in line]


def test_a_read_failure_naming_no_file_names_the_plan(tmp_path, monkeypatch):
    plan = str(tmp_path / "plan.md")
    _write(tmp_path, {"plan.md": _CONFORMING})
    (tmp_path / ".git").mkdir()

    def read_fails(_path):
        raise OSError(errno.EIO, os.strerror(errno.EIO))

    monkeypatch.setattr(planform, "read_text", read_fails)
    monkeypatch.setattr(plancheck, "ACTIVE_PLAN", "plan.md")
    status, out, err = _run(None, start=str(tmp_path))

    assert (status, out) == (2, "")
    assert plan in err


_DESIGN_BREACHING = "# Design\n\n## Background\n"


def _run_design(design, start: str = "", *, deltas_applied: bool = False) -> tuple[int, str, str]:
    """check_design's status, stdout and stderr, run from start."""
    out, err = io.StringIO(), io.StringIO()
    status = check_design(design, start=start, stdout=out, stderr=err, deltas_applied=deltas_applied)
    return status, out.getvalue(), err.getvalue()


def test_default_is_the_active_design(tmp_path):
    project = tmp_path / "proj"
    (project / ".git").mkdir(parents=True)
    (project / "sub").mkdir()
    _write(project, {"ACTIVE_DESIGN.md": _DESIGN_BREACHING})

    status, out, err = _run_design(None, start=str(project / "sub"))

    assert status == 1
    assert str(project / "ACTIVE_DESIGN.md") in out
    assert str(project / "ACTIVE_DESIGN.md") in err


def test_both_forms_of_the_active_design_are_refused(tmp_path):
    project = tmp_path / "proj"
    (project / ".git").mkdir(parents=True)
    _write(project, {"ACTIVE_DESIGN.md": _DESIGN_BREACHING, "ACTIVE_DESIGN/entry-point.md": _DESIGN_BREACHING})

    status, out, err = _run_design(None, start=str(project))

    assert (status, out) == (2, "")
    assert str(project / "ACTIVE_DESIGN.md") in err
    assert str(project / "ACTIVE_DESIGN/entry-point.md") in err
    assert "remove one" in err


def test_no_active_design_passes(tmp_path):
    (tmp_path / ".git").mkdir()
    _write(tmp_path, {"ACTIVE_PLAN.md": _DESIGN_BREACHING, "ACTIVE_DESIGN/leaf.md": _DESIGN_BREACHING})

    status, out, err = _run_design(None, start=str(tmp_path))

    assert (status, err) == (0, "")
    assert str(tmp_path) in out


def test_no_project_root_is_refused_for_a_design(tmp_path, monkeypatch):
    _write(tmp_path, {"ACTIVE_DESIGN.md": _DESIGN_BREACHING})
    monkeypatch.setattr(planform.os.path, "lexists", lambda path: False)

    status, out, err = _run_design(None, start=str(tmp_path))

    assert (status, out) == (2, "")
    assert str(tmp_path) in err


def test_an_unreadable_contents_target_is_refused(tmp_path):
    _write(tmp_path, {"d/entry-point.md": _DESIGN_BREACHING + "\nContents:\n\n- [gone](gone.md)\n"})

    status, out, err = _run_design(str(tmp_path / "d/entry-point.md"))

    assert (status, out) == (2, "")
    assert str(tmp_path / "d/gone.md") in err


def test_design_breach_message_carries_file_line_found_and_accepted(tmp_path):
    _write(tmp_path, {"design.md": "## Background\n\n## SPEC delta\n"})
    design = str(tmp_path / "design.md")
    (breach,) = read_design(design).breaches
    assert set(plancheck._PROBLEMS) == set(BreachKind)

    status, out, err = _run_design(design)

    assert status == 1
    (line,) = err.splitlines()
    assert f"{design}:{breach.line}" in line
    assert breach.found in line
    assert breach.accepted in line
    assert design in out


def test_an_empty_found_line_is_named(tmp_path):
    _write(tmp_path, {"design.md": "\nText.\n"})

    status, _, err = _run_design(str(tmp_path / "design.md"))

    assert status == 1
    (line,) = err.splitlines()
    assert "found an empty line" in line


def test_the_default_designs_delta_claims_are_checked(tmp_path):
    """Defect: the active design's pairs are read without the flag the command was given, so a design
    whose pair has landed is reported as though its delta claims were not checked. Fails: `just test`."""
    project = tmp_path / "project"
    (project / ".git").mkdir(parents=True)
    _write(
        project,
        {
            "ACTIVE_DESIGN.md": "## SPEC delta\n\n### [target.md](target.md)\n\n**As it stands:**\n\n```\nold\n```"
            "\n\n**Becomes:**\n\n```\nnew\n```\n",
            "target.md": "new\n",
        },
    )

    status, out, err = _run_design(None, start=str(project), deltas_applied=True)

    assert (status, err) == (0, "")
    assert "pairs: 1" in out
    assert "landed: 1" in out


def test_an_addition_whose_target_holds_both_passages_is_landed(tmp_path):
    """Defect: without the addition rule, a pair whose becomes contains its from and whose target
    holds both of its passages is reported conflicting. Fails: `just test`."""
    _write(
        tmp_path,
        {
            "design.md": "## SPEC delta\n\n### [target.md](target.md)\n\n**As it stands:**\n\n```\nold\n```\n\n"
            "**Becomes:**\n\n```\nold and new\n```\n",
            "target.md": "old\n\nold and new\n",
        },
    )

    status, out, err = _run_design(str(tmp_path / "design.md"), deltas_applied=True)

    assert status == 0
    assert "landed: 1" in out
    assert "conflicting: 0" in out
    assert "conflicting" not in err


def _pair(old: str, new: str) -> str:
    return f"**As it stands:**\n\n```\n{old}\n```\n\n**Becomes:**\n\n```\n{new}\n```\n\n"


# One pair pending in each delta, one landed, one drifted; the deeper `#### Detail` exercises the ladder below
# an entry.
_DICED_DESIGN = (
    "# Design\n\nOpening text.\n\n## SPEC delta\n\n### [spec](spec.md)\n\n"
    + _pair("spec old", "spec new")
    + _pair("spec gone", "spec gone too")
    + "### [spec again](spec.md)\n\n"
    + _pair("spec was", "spec landed")
    + "## ARCHITECTURE delta\n\n### [arch](arch.md)\n\n#### Detail\n\n"
    + _pair("arch old", "arch new")
)


@pytest.mark.parametrize("deltas_applied", [False, True], ids=["from-matching", "deltas-applied"])
def test_a_diced_design_reads_as_its_monolith(tmp_path, deltas_applied):
    """Defect: the dicer writes each section's heading ladder re-based to a level-1 top, and the
    design reader took those levels as the design's own, so a design diced by `dice` read as having
    no delta. Fails before the fix on `design has no delta` and `entries: 0`."""
    _write(tmp_path, {"design.md": _DICED_DESIGN, "spec.md": "spec old\n\nspec landed\n", "arch.md": "arch old\n"})
    diced = io.StringIO()
    status = dice(
        [str(tmp_path / "design.md")], str(tmp_path / "tree"), root=str(tmp_path), stdout=diced, stderr=diced, deepest=3
    )
    assert status == 0, diced.getvalue()
    entry_point = tmp_path / "tree" / "entry-point.md"
    assert (tmp_path / "tree" / "spec-delta" / "index.md").read_text(encoding="utf-8").startswith("# SPEC delta\n")

    monolith = _run_design(str(tmp_path / "design.md"), deltas_applied=deltas_applied)
    tree = _run_design(str(entry_point), deltas_applied=deltas_applied)

    def problems(err: str) -> list[str]:
        return [line.split(": ", 1)[1] for line in err.splitlines()]

    def states(out: str) -> list[str]:
        return [line.split(": ", 1)[1] for line in out.splitlines()[:-1]]

    summary = "pairs: 4, landed: 1, pending: 2, drifted: 1" if deltas_applied else "entries: 3, problems: 1"
    assert summary in monolith[1]
    assert tree[0] == monolith[0]
    assert tree[1].splitlines()[-1] == monolith[1].splitlines()[-1].replace(
        str(tmp_path / "design.md"), str(entry_point)
    )
    assert states(tree[1]) == states(monolith[1])
    assert problems(tree[2]) == problems(monolith[2])


_ROADMAP_BREACHING = "# Roadmap\n"


def _run_roadmap(roadmap, start: str = "") -> tuple[int, str, str]:
    """check_roadmap's status, stdout and stderr, run from start."""
    out, err = io.StringIO(), io.StringIO()
    status = check_roadmap(roadmap, start=start, stdout=out, stderr=err)
    return status, out.getvalue(), err.getvalue()


def test_default_is_the_projects_roadmap(tmp_path):
    project = tmp_path / "proj"
    (project / ".git").mkdir(parents=True)
    (project / "sub").mkdir()
    _write(project, {"ROADMAP.md": _ROADMAP_BREACHING})

    status, out, err = _run_roadmap(None, start=str(project / "sub"))

    assert status == 1
    assert str(project / "ROADMAP.md") in out
    assert str(project / "ROADMAP.md") in err


@pytest.mark.parametrize(
    "files",
    [
        pytest.param(
            {"ROADMAP/entry-point.md": _ROADMAP_BREACHING, "ACTIVE_DESIGN.md": _ROADMAP_BREACHING}, id="absent"
        ),
        pytest.param({"ROADMAP.md/entry-point.md": _ROADMAP_BREACHING}, id="a-directory"),
    ],
)
def test_no_roadmap_passes(tmp_path, files):
    (tmp_path / ".git").mkdir()
    _write(tmp_path, files)

    status, out, err = _run_roadmap(None, start=str(tmp_path))

    assert (status, err) == (0, "")
    assert str(tmp_path) in out


def test_no_project_root_is_refused_for_a_roadmap(tmp_path, monkeypatch):
    _write(tmp_path, {"ROADMAP.md": _ROADMAP_BREACHING})
    monkeypatch.setattr(planform.os.path, "lexists", lambda path: False)

    status, out, err = _run_roadmap(None, start=str(tmp_path))

    assert (status, out) == (2, "")
    assert str(tmp_path) in err
    assert "devpro check-roadmap" in err


def test_a_roadmap_that_cannot_be_read_is_named(tmp_path):
    roadmap = tmp_path / "roadmap.md"
    roadmap.mkdir()

    status, out, err = _run_roadmap(str(roadmap))

    assert (status, out) == (2, "")
    assert str(roadmap) in err


@pytest.mark.parametrize(
    "text, kind",
    [
        pytest.param("### t\n\n## C\n", BreachKind.TICKET_OUTSIDE, id="ticket-outside"),
        pytest.param("## C\n\n- **Old** item\n", BreachKind.OLD_FORM_ITEM, id="old-form-item"),
        pytest.param("## C\n\n### \n", BreachKind.TICKET_EMPTY, id="ticket-empty"),
        pytest.param("# Roadmap\n", BreachKind.NO_CATEGORY, id="no-category"),
    ],
)
def test_roadmap_breach_message_carries_file_line_found_and_accepted(tmp_path, text, kind):
    _write(tmp_path, {"roadmap.md": text})
    roadmap = str(tmp_path / "roadmap.md")
    (breach,) = read_roadmap(roadmap).breaches
    assert breach.kind == kind

    status, out, err = _run_roadmap(roadmap)

    assert status == 1
    (line,) = err.splitlines()
    assert f"{roadmap}:{breach.line}" in line
    assert breach.found in line
    assert breach.accepted in line
    assert roadmap in out
