"""record• payload• bytes• model"""

import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import pytest

from devpro.profiler.capture import capture, subagent_transcript
from devpro.profiler.pages.presentation import DATA_MARK
from devpro.profiler.read import running_dispatches
from devpro.profiler.values import SCHEMA_VERSION
from tests.conftest import page_data

from .conftest import (
    _CALL_KEYS,
    _HERE,
    _PACKAGE_ROOT,
    _PAGE_KEYS,
    _PAYLOAD,
    _RECORD_FIELDS,
    _installed_wrapper,
    _plan,
    _run,
    _run_ts,
    _write_store,
)


def test_a_capture_writes_the_record_the_page_and_tree_read(tmp_path: Path, _wrapper: Path) -> None:
    """One well-formed hook payload appends one line to the project's trace, carrying the capture's
    schema and the field names the unchanged page and tree read; the html page's data carries the keys
    `view.html` parses."""
    project = tmp_path / "project"
    project.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)
    _plan(project, "a plan")
    definition = project / ".claude" / "skills" / "devpro" / "agents" / "coder.md"
    definition.parent.mkdir(parents=True)
    definition.write_text("<!-- !GENERATED! from devpro/definitions/agents/coder.py -->\nbody\n", encoding="utf-8")
    capture = _run(_wrapper, "capture", "claude", cwd=project, stdin=_PAYLOAD)
    assert capture.returncode == 0, capture.stderr
    assert capture.stdout == "" and capture.stderr == ""
    trace = project / ".devpro-temp" / ".profiler-claude" / "s-profiler.jsonl"
    [record] = [json.loads(line) for line in trace.read_text(encoding="utf-8").splitlines() if line]
    assert record["v"] == SCHEMA_VERSION
    assert _RECORD_FIELDS <= set(record), sorted(record)
    assert record["session"] == "s-profiler"
    assert record["tool"] == "Bash"
    assert record["ok"] is True
    assert record["args"] == "ls"
    page = _run(_wrapper, "tree", "--format", "html", cwd=project)
    assert page.returncode == 0, page.stderr
    data = page_data(page.stdout)
    assert _PAGE_KEYS <= set(data), sorted(data)
    assert data["session"] == "s-profiler"
    assert _CALL_KEYS <= set(data["calls"][0]), sorted(data["calls"][0])
    assert data["calls"][0]["tool"] == "Bash"


def test_a_capture_records_the_model_its_transcript_names(tmp_path: Path, _wrapper: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect is a capture that leaves out the model its transcript
    names: before the change the record has `context_tokens` 10 and no `model`, so a claude session's
    calls show which model spent the tokens and never which model itself.

    A transcript holding the assistant message that made the call — its `model` and its `usage`, its
    `tool_use` carrying the call's id — gives the record both facts from that one line, and the page's
    data names the model for the call, for the context that made it and for the session."""
    project = tmp_path / "project"
    project.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)
    transcript = tmp_path / "transcript.jsonl"
    transcript.write_text(
        json.dumps(
            {
                "type": "assistant",
                "message": {
                    "model": "claude-opus-4-5",
                    "usage": {"input_tokens": 10},
                    "content": [{"type": "tool_use", "id": "toolu_1"}],
                },
            }
        )
        + "\n",
        encoding="utf-8",
    )
    payload = {**json.loads(_PAYLOAD), "transcript_path": str(transcript), "tool_use_id": "toolu_1"}
    capture = _run(_wrapper, "capture", "claude", cwd=project, stdin=json.dumps(payload))
    assert capture.returncode == 0, capture.stderr

    trace = project / ".devpro-temp" / ".profiler-claude" / "s-profiler.jsonl"
    [record] = [json.loads(line) for line in trace.read_text(encoding="utf-8").splitlines() if line]
    page = _run(_wrapper, "tree", "--format", "html", cwd=project)

    assert (record["model"], record["context_tokens"]) == ("claude-opus-4-5", 10)
    assert page.returncode == 0, page.stderr
    data = page_data(page.stdout)
    assert (data["calls"][0]["model"], data["contexts"][0]["models"], data["models"]) == (
        "claude-opus-4-5",
        ["claude-opus-4-5"],
        ["claude-opus-4-5"],
    )


def test_a_session_whose_trace_holds_the_data_mark_renders(tmp_path: Path, _wrapper: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the page's data was inlined with `/` unescaped, so a
    trace carrying the data mark's own text, `/*DATA*/null`, made the strict fill refuse a value holding
    its mark and `tree --format html` failed for that session."""
    project = tmp_path / "project"
    project.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)
    args = f"grep -n '{DATA_MARK}' view.html"
    _write_store(
        project, ".profiler-claude", "s-mark", "2026-01-01T00:00:00.000Z", harness="claude", extra={"args": args}
    )

    page = _run(_wrapper, "tree", "--format", "html", cwd=project)

    assert page.returncode == 0, page.stderr
    assert page_data(page.stdout)["calls"][0]["args"] == args


def test_a_capture_writes_its_line_in_the_bytes_it_measured(tmp_path: Path, _wrapper: Path) -> None:
    """A lone surrogate in a tool argument, and a non-ASCII one, measure as the bytes the store holds:
    the line is ASCII, so the length `serialize` bounds and the file's bytes are one count, and
    `read_text` reads the same JSON back on a host whose default encoding is not utf-8."""
    project = tmp_path / "project"
    project.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)
    payload = dict(json.loads(_PAYLOAD), tool_input={"command": "echo h\u00e9 \ud800"})
    capture = _run(_wrapper, "capture", "claude", cwd=project, stdin=json.dumps(payload))
    assert capture.returncode == 0, capture.stderr
    trace = project / ".devpro-temp" / ".profiler-claude" / "s-profiler.jsonl"
    line = trace.read_bytes().decode("ascii")
    assert json.loads(line)["args"] == "echo h\u00e9 \ud800"


def test_a_capture_stamps_every_record_with_the_sessions_operational_context(tmp_path: Path, _wrapper: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a capture wrote records with no operational context, so
    the render had no plan and no directives to answer what a session ran under.

    A project holding an installed-looking definition under a harness directory, its `AGENTS.md` and a
    plan: the first record's `plan` is the plan's first level-1 heading, and its `directives` the digest
    the harness files and the agents file hash to, with that digest's manifest holding each file's own.
    A directive and the plan then change, and the session's later records keep the stamp it started
    under — taken once, not re-read per record."""
    project = tmp_path / "project"
    project.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)
    _plan(project, "the plan as it started")
    definition = project / ".opencode" / "plugins" / "devpro" / "agents" / "coder.md"
    definition.parent.mkdir(parents=True)
    definition.write_text("<!-- !GENERATED! from devpro/definitions/agents/coder.py -->\nbody\n", encoding="utf-8")
    agents_file = project / "AGENTS.md"
    agents_file.write_text("# agents\n", encoding="utf-8")
    capture = _run(_wrapper, "capture", "claude", cwd=project, stdin=_PAYLOAD)
    assert capture.returncode == 0, capture.stderr
    trace = project / ".devpro-temp" / ".profiler-claude" / "s-profiler.jsonl"
    [first] = [json.loads(line) for line in trace.read_text(encoding="utf-8").splitlines() if line]

    expected = hashlib.sha256(
        json.dumps(
            sorted(
                {
                    "AGENTS.md": hashlib.sha256(agents_file.read_bytes()).hexdigest(),
                    ".opencode/plugins/devpro/agents/coder.md": hashlib.sha256(definition.read_bytes()).hexdigest(),
                }.items()
            ),
            separators=(",", ":"),
        ).encode("ascii")
    ).hexdigest()
    assert (first["plan"], first["directives"]) == ("the plan as it started", expected)
    manifest = project / ".devpro-temp" / ".profiler-directives" / f"{expected}.json"
    assert sorted(json.loads(manifest.read_text(encoding="utf-8"))) == [
        ".opencode/plugins/devpro/agents/coder.md",
        "AGENTS.md",
    ]

    agents_file.write_text("# agents, edited\n", encoding="utf-8")
    _plan(project, "the plan as it moved")
    capture = _run(_wrapper, "capture", "claude", cwd=project, stdin=_PAYLOAD)
    assert capture.returncode == 0, capture.stderr
    records = [json.loads(line) for line in trace.read_text(encoding="utf-8").splitlines() if line]
    assert [(record["plan"], record["directives"]) for record in records] == [(first["plan"], expected)] * 2


def test_a_capture_leaves_out_the_stamp_fields_a_project_gives_it_nothing_for(tmp_path: Path, _wrapper: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a capture wrote a stamp field for a project that gives it
    nothing — no plan, no file carrying an installed banner — so a record stated a context the project
    never had.

    A project holding neither a plan nor an installed file: the record carries neither `plan` nor
    `directives`, and no manifest stands."""
    project = tmp_path / "project"
    project.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)
    capture = _run(_wrapper, "capture", "claude", cwd=project, stdin=_PAYLOAD)
    assert capture.returncode == 0, capture.stderr
    trace = project / ".devpro-temp" / ".profiler-claude" / "s-profiler.jsonl"
    [record] = [json.loads(line) for line in trace.read_text(encoding="utf-8").splitlines() if line]

    assert "plan" not in record and "directives" not in record
    assert not (project / ".devpro-temp" / ".profiler-directives").exists()


def test_a_capture_copies_the_whole_stamp_off_the_sessions_store(tmp_path: Path, _wrapper: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the copy off the store carried only the stamp keys the
    earliest record happened to hold, so a session that started with no plan gained a `plan` key the
    moment one arrived — the taken-once contract broken on the second record.

    A store already holding two records of the session, both stamped with one digest and no plan,
    and a project whose plan and directive stand now: the record the capture appends next carries that
    digest and still no `plan`, and the digest gains a manifest whose per-file digests are recomputed
    from the files as they stand — the state the store's digest was taken from, as a manifest may
    postdate the digest it is keyed by."""
    project = tmp_path / "project"
    project.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)
    digest = "0" * 64
    directory = project / ".devpro-temp" / ".profiler-claude"
    directory.mkdir(parents=True)
    stored = [
        {
            "v": 5,
            "harness": "claude",
            "at": f"2026-01-01T00:00:0{k}.000Z",
            "session": "s-profiler",
            "directives": digest,
        }
        for k in range(2)
    ]
    (directory / "s-profiler.jsonl").write_text(
        "".join(f"{json.dumps(record)}\n" for record in stored), encoding="utf-8"
    )
    _plan(project, "a plan that arrived late")
    definition = project / ".opencode" / "plugins" / "devpro" / "agents" / "coder.md"
    definition.parent.mkdir(parents=True)
    definition.write_text("<!-- !GENERATED! from devpro/definitions/agents/coder.py -->\nbody\n", encoding="utf-8")

    capture = _run(_wrapper, "capture", "claude", cwd=project, stdin=_PAYLOAD)

    assert capture.returncode == 0, capture.stderr
    records = [json.loads(line) for line in (directory / "s-profiler.jsonl").read_text(encoding="utf-8").splitlines()]
    assert [(record.get("plan"), record["directives"]) for record in records] == [(None, digest)] * 3
    expected = hashlib.sha256(
        json.dumps(
            sorted(
                {
                    ".opencode/plugins/devpro/agents/coder.md": hashlib.sha256(definition.read_bytes()).hexdigest()
                }.items()
            ),
            separators=(",", ":"),
        ).encode("ascii")
    ).hexdigest()
    manifest = project / ".devpro-temp" / ".profiler-directives" / f"{expected}.json"
    assert sorted(json.loads(manifest.read_text(encoding="utf-8"))) == [".opencode/plugins/devpro/agents/coder.md"]


def test_a_capture_leaves_a_store_of_unstamped_records_unstamped(tmp_path: Path, _wrapper: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a store holding records with neither stamp field was
    stamped fresh on the next record, so one session's records disagreed on the context they ran
    under while the leaf named a store holding no stamped record legacy and left unstamped.

    A store already holding a record with neither field, and a project whose plan and directive stand
    now: the record the capture appends next carries neither field — it writes no fresh stamp beside
    records the store already holds — and the fresh digest's manifest stands beside them, as a
    manifest may postdate the digest it is keyed by."""
    project = tmp_path / "project"
    project.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)
    _plan(project, "a plan")
    definition = project / ".opencode" / "plugins" / "devpro" / "agents" / "coder.md"
    definition.parent.mkdir(parents=True)
    definition.write_text("<!-- !GENERATED! from devpro/definitions/agents/coder.py -->\nbody\n", encoding="utf-8")
    directory = project / ".devpro-temp" / ".profiler-claude"
    directory.mkdir(parents=True)
    legacy = {"v": 1, "harness": "claude", "at": "2026-01-01T00:00:00.000Z", "session": "s-profiler", "tool": "Bash"}
    (directory / "s-profiler.jsonl").write_text(f"{json.dumps(legacy)}\n", encoding="utf-8")

    capture = _run(_wrapper, "capture", "claude", cwd=project, stdin=_PAYLOAD)

    assert capture.returncode == 0, capture.stderr
    records = [json.loads(line) for line in (directory / "s-profiler.jsonl").read_text(encoding="utf-8").splitlines()]
    assert [{"plan", "directives"} & set(record) for record in records] == [set(), set()]
    [manifest] = (project / ".devpro-temp" / ".profiler-directives").iterdir()
    assert sorted(json.loads(manifest.read_text(encoding="utf-8"))) == [".opencode/plugins/devpro/agents/coder.md"]


def test_the_opencode_capture_reads_the_store_it_opens_after_an_unstamped_one(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a store holding records with neither stamp field —
    what opencode wrote before this capture stamped anything — was read as holding no stamp, and the
    plugin minted a fresh one beside those records, so one process's records disagreed on the context
    they ran under. This session's store follows the plugin's own in the directory, so a read that
    starts at the first of the two cannot open the session's.

    A project whose plan and installed definition stand now: the stamp the plugin's next record for
    the session carries is unstamped — the window read no stamped record, so no fresh digest is taken
    beside the records it holds — and the session's records keep the state they were written under,
    the fresh digest's manifest written beside them as a manifest may postdate the digest it is keyed
    by."""
    project = tmp_path / "project"
    project.mkdir()
    _plan(project, "a plan")
    definition = project / ".opencode" / "plugins" / "devpro" / "agents" / "coder.md"
    definition.parent.mkdir(parents=True)
    definition.write_text("<!-- !GENERATED! from devpro/definitions/agents/coder.py -->\nbody\n", encoding="utf-8")
    legacy = {"v": 1, "harness": "opencode", "at": "2026-01-01T00:00:00.000Z", "session": "ses_stamp", "tool": "shell"}
    store = project / ".devpro-temp" / ".profiler-opencode"
    store.mkdir(parents=True)
    (store / "ses_stamp.jsonl").write_text(f"{json.dumps(legacy)}\n", encoding="utf-8")
    # The plugin's store holds a record of another session too: this session's store follows it, and a
    # read that starts at the first of the two holds a record the session's is not.
    (store / "ses_first.jsonl").write_text(
        f"{json.dumps({'v': 1, 'harness': 'opencode', 'at': '2026-01-01T00:00:00.000Z', 'session': 'ses_first'})}\n",
        encoding="utf-8",
    )
    for name in ("ses_first.jsonl", "ses_stamp.jsonl"):
        os.utime(store / name, (0, 0))

    out = json.loads(
        _run_ts(
            _HERE / "profiler_stamp_runner.ts",
            directory=project,
            stdin=json.dumps({"directory": str(project), "session": "ses_stamp"}),
        ).stdout
    )

    assert out["stamp"] == {"plan": None, "directives": None}
    assert out["stores"][".profiler-opencode"] == [None]
    [manifest] = (project / ".devpro-temp" / ".profiler-directives").iterdir()
    assert sorted(json.loads(manifest.read_text(encoding="utf-8"))) == [".opencode/plugins/devpro/agents/coder.md"]


def test_the_capture_keeps_its_childs_output_off_the_hooks_stdout(tmp_path: Path, _wrapper: Path) -> None:
    """A hook's stdout is the host's protocol alone, so the capture's own output never reaches it. The
    defect: the capture printed the record's path through `sys.stdout`, so a line it wrote there
    reached Claude Code as its hook result."""
    project = tmp_path / "project"
    project.mkdir()

    done = _run(_wrapper, "capture", "claude", cwd=project, stdin=_PAYLOAD)

    assert (done.returncode, done.stdout) == (0, ""), done.stderr
    assert (project / ".devpro-temp" / ".profiler-claude" / "s-profiler.jsonl").is_file()


@pytest.mark.parametrize("command", ["capture", "tree"])
def test_a_wrapper_whose_run_fails_reports_its_failure(tmp_path: Path, command: str) -> None:
    """The installed wrapper whose own run fails — a deleted copy of devpro, a broken interpreter
    record — exits nonzero with the failure named on stderr, stdout silent, for every subcommand.
    Defect: the retired launcher answered the capture's failure with exit 0 and a drained stdin, so a
    wrapper that could not run at all reported a capture it never made as a success."""
    launcher = _installed_wrapper(tmp_path / "harness")
    payload = json.dumps({"hook_event_name": "PostToolUse", "session_id": "s-none", "tool_name": "Bash"})
    project = tmp_path / "project"
    project.mkdir()
    launcher.write_text("#!/bin/sh\necho 'devpro.sh: this wrapper is broken' >&2\nexit 1\n", encoding="utf-8")
    launcher.chmod(0o755)
    done = subprocess.run(
        [str(launcher), "profiler", command],
        input=payload,
        capture_output=True,
        text=True,
        cwd=project,
        env={**os.environ, "PATH": "/usr/bin:/bin"},
        check=False,
    )

    assert done.returncode == 1, done.stderr
    assert done.stdout == ""
    assert "devpro.sh: this wrapper is broken" in done.stderr
    assert not (project / ".devpro-temp").exists()


def test_the_capture_with_no_wrapper_and_no_payload_exits_0_writing_nothing(tmp_path: Path) -> None:
    """The capture subcommand run where the wrapper does not stand and the payload cannot be read: it
    exits 0 with nothing on stdout, and writes no store. Defect: with no launcher draining stdin, a
    capture whose wrapper is missing or whose payload is empty exits nonzero and blocks the tool call
    that fired it."""
    project = tmp_path / "project"
    project.mkdir()
    environment = {
        **os.environ,
        "PYTHONPATH": str(_PACKAGE_ROOT),
        "PYTHONDONTWRITEBYTECODE": "1",
        "PATH": "/usr/bin:/bin",
    }

    for payload in ("", "not json"):
        done = subprocess.run(
            [sys.executable, "-m", "devpro", "profiler", "capture", "claude"],
            input=payload,
            capture_output=True,
            text=True,
            cwd=project,
            env=environment,
            check=False,
        )
        assert (done.returncode, done.stdout) == (0, ""), (payload, done.stderr)
    assert not (project / ".devpro-temp").exists()


def test_the_wrapper_the_install_writes_captures_with_no_devpro_on_path(tmp_path: Path, _wrapper: Path) -> None:
    """The wrapper the install writes is the one the hook runs: a capture through it writes the record,
    with no `devpro` on PATH at all — the wrapper names its own copy of devpro, so a bare PATH is where
    that is put to the proof."""
    assert (_wrapper.parent / "devpro").is_dir(), "the install writes its copy of devpro in tools/"
    project = tmp_path / "project"
    project.mkdir()
    done = _run(_wrapper, "capture", "claude", cwd=project, stdin=_PAYLOAD, path="/usr/bin:/bin")
    assert done.returncode == 0, done.stderr
    trace = project / ".devpro-temp" / ".profiler-claude" / "s-profiler.jsonl"
    [record] = [json.loads(line) for line in trace.read_text(encoding="utf-8").splitlines() if line]
    assert record["tool"] == "Bash" and record["args"] == "ls"


def test_a_tree_renders_an_opencode_store_beside_the_claude_capture(tmp_path: Path, _wrapper: Path) -> None:
    """A session in each harness's store under one project, and one `tree <id>` per store renders it:
    the read that walks both harnesses' stores, whose revert to claude's alone loses the opencode
    session silently.

    The opencode dispatch's record draws the context words claude's dispatch draws for the same
    fields — `new context <id>`, and `copy of <caller>` on the host's `fork` kind. A tree reading the
    context a call started from claude's `agent_id` alone draws the opencode dispatch with no child
    context, the two harnesses' dispatches differing on records that state one fact."""
    project = tmp_path / "project"
    project.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)
    capture = _run(_wrapper, "capture", "claude", cwd=project, stdin=_PAYLOAD)
    assert capture.returncode == 0, capture.stderr
    # A record the opencode capture writes, holding what `tree`'s render reads: an event at start and
    # the call, which only --verbose draws.
    opencode = project / ".devpro-temp" / ".profiler-opencode" / "s-opencode.jsonl"
    opencode.parent.mkdir()
    opencode.write_text(
        "\n".join(
            json.dumps(record)
            for record in (
                {
                    "v": 5,
                    "harness": "opencode",
                    "at": "2026-01-01T00:00:00.000Z",
                    "session": "s-opencode",
                    "event": "experimental.idle",
                    "trigger": None,
                    "source": None,
                    "context_tokens": None,
                    "transcript": None,
                },
                {
                    "v": 5,
                    "harness": "opencode",
                    "at": "2026-01-01T00:00:01.000Z",
                    "session": "s-opencode",
                    "agent_id": None,
                    "agent_type": None,
                    "tool_use_id": None,
                    "tool": "shell",
                    "name": "make test",
                    "duration_ms": 1000,
                    "ok": True,
                    "child_agent_id": None,
                    "child_agent_type": None,
                    "background": False,
                    "child_spend": None,
                    "tokens": None,
                    "context_tokens": None,
                    "branch": None,
                    "args": "make test",
                    "result": "ok",
                },
                {
                    "v": 5,
                    "harness": "opencode",
                    "at": "2026-01-01T00:00:02.000Z",
                    "session": "s-opencode",
                    "agent_id": None,
                    "agent_type": None,
                    "tool_use_id": None,
                    "tool": "Agent",
                    "name": "devpro-architect",
                    "duration_ms": 500,
                    "ok": True,
                    "child_agent_id": "ses_fork",
                    "child_agent_type": "fork",
                    "background": False,
                    "child_spend": None,
                    "tokens": None,
                    "context_tokens": None,
                    "branch": None,
                    "args": "fork it",
                    "result": "done",
                },
            )
        )
        + "\n",
        encoding="utf-8",
    )

    opencode_tree = _run(_wrapper, "tree", "--verbose", "s-opencode", cwd=project)
    assert opencode_tree.returncode == 0, opencode_tree.stderr
    assert "make test" in opencode_tree.stdout
    # The dispatch draws the context words the same fields draw under claude: the host's `fork` kind
    # makes the child a copy of its caller's history.
    assert "new context ses_fo, copy of main" in opencode_tree.stdout
    claude_tree = _run(_wrapper, "tree", "--verbose", "s-profiler", cwd=project)
    assert claude_tree.returncode == 0, claude_tree.stderr
    assert "ls" in claude_tree.stdout


def test_the_capture_builds_its_record_over_host_shape_inputs(tmp_path: Path) -> None:
    """The shipped `profiler.ts` through a stub plugin context: a completed call, a failed one, a
    skill call and subagent dispatches each append their record. The failed call's text is its
    `Tool.Error`'s message, the skill and subagent carry the host's own names, and a dispatch's child
    session is the one its result names — at the result's top level, or in a background result
    string's `(sessionID: ses_…)` prose — with a top-level id that is not a string refused, the read
    falling through to the prose. Each session's idle appends its lifecycle record, the signal's keys
    on it whether or not the host named them; a dispatch's return carries `background: true`, every
    other call `false`.

    `clauses.TEST_PRECONDITION`. The defect: an opencode record that names no model where its
    session's request named one, or one that names a model no request reported, or — the background
    dispatch's, seen live — a dispatch whose result is the prose string alone, which recorded
    `child_agent_id` `null` and left the running subagent off the board's agents column. Each
    `ses_capture` call carries the model the one fired `model.request` named, a call in a session that
    fired none carries `null`, and `call_6`'s record carries `ses_background`. The idle stamp's own
    defects are the same paragraph's second half above.

    The host shapes and the plugin context are inputs, both shaped here: nothing the test asserts is a
    claim about what the host reports, only about what the capture builds from them."""
    project = tmp_path / "project"
    project.mkdir()
    out = json.loads(_run_ts(_HERE / "profiler_contract_runner.ts", directory=project).stdout)
    records = out["records"]

    calls = [record for record in records if record.get("event") is None and record["session"] == "ses_capture"]
    assert [(record["tool"], record["name"]) for record in calls] == [
        ("shell", "printf 'hi\\n'"),
        ("shell", "rm -rf /"),
        ("Skill", "profiler"),
        ("Agent", "devpro-python-coder"),
        ("Agent", "devpro-typescript-coder"),
        ("Agent", "devpro-go-coder"),
    ]
    # The completed and failed texts, the failure's being the host's error object's message.
    assert calls[0]["result"] == "hi"
    assert (calls[1]["ok"], calls[1]["result"]) == (False, "The user rejected this tool call")
    assert calls[2]["result"] == "loaded"
    # A subagent dispatch: the child's id the result names, and the kind its input names.
    assert (calls[3]["child_agent_id"], calls[3]["child_agent_type"]) == ("ses_output", "devpro-python-coder")
    # The top-level id is not a string: the guard refuses it, and no read follows — a non-string there
    # is no child.
    assert (calls[4]["child_agent_id"], calls[4]["child_agent_type"]) == (None, "devpro-typescript-coder")
    # A background result carrying no field: the child's id is the one its prose names.
    assert (calls[5]["child_agent_id"], calls[5]["child_agent_type"]) == ("ses_background", "devpro-go-coder")
    # A dispatch returns at once and its child runs in the background; any other call runs in its own
    # session's foreground. The dispatch rows carry no joined field: the join is the render's, at read.
    assert [record["background"] for record in calls] == [False, False, False, True, True, True]
    assert {record["event"] for record in records if record.get("event")} == {"experimental.idle", "resume", "ended"}
    # The model: the one request `ses_capture` fired, `providerID/id`, on every call the session made
    # after it; `null` on a call in a session that fired none.
    fired = "wafer.ai/GLM-5.3-Flash"
    assert [record["model"] for record in calls] == [fired] * 6
    [modelless] = [record for record in records if record.get("session") == "ses_modelless"]
    assert modelless["model"] is None
    # The child's own idles: the agent and the model its call request named are stamped on each, and
    # each states the background work it was seen with — the first one's shell, the end signal's none.
    [first, end] = [record for record in records if record.get("session") == "ses_child"]
    stamp = {"agent_type": "devpro-go-coder", "model": "reaper/Qwen3.8-Flash-Next"}
    assert ({key: first[key] for key in stamp}, first["background"]) == (stamp, 1)
    assert ({key: end[key] for key in stamp}, end["background"]) == (stamp, 0)

    # `clauses.TEST_PRECONDITION`. The defect (R4): the idle record's stamp grew `background`,
    # `agent_type` and `model` only where a signal carried them, so a record could arrive missing keys;
    # a payload naming no agent persisted the text `"undefined"`; and a title request's agent and model
    # were stamped as the run's. Every event record carries the signal's three keys, `null` where the
    # host reported none, and only a `call` request's fields are the session's.
    events = [record for record in records if record.get("event") is not None]
    idle_keys = {"v", "harness", "at", "session", "event", "trigger", "source", "context_tokens", "transcript"}
    assert [{key for key in record if key not in idle_keys} for record in events] == [
        {"background", "agent_type", "model", "plan", "directives"}
    ] * len(events)
    # The session whose only request was the host's own title request: it names no model or agent, and
    # the call the session made after it names neither, as a claude record with no transcript does.
    worker = [record for record in records if record.get("session") == "ses_worker"]
    [titled] = [record for record in worker if record.get("event") is not None]
    [untitled] = [record for record in worker if record.get("event") is None]
    assert (titled["agent_type"], titled["model"]) == (None, None)
    assert untitled["model"] is None
    # A call request naming no agent: the model stands, the agent is `null` and never `"undefined"`.
    [anonymous] = [record for record in events if record["session"] == "ses_anonymous"]
    assert (anonymous["agent_type"], anonymous["model"]) == (None, "reaper/Qwen3.8-Flash-Next")


def test_the_plugin_resolver_discovers_the_child_the_held_list_omits(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the plugin's resolver's pass gated on a session read the
    live host's context never exposed — the stub's `session.active`, which the live host's `ctx.session`
    answers no member for — so every tick exited before the host's held list could decide, and the child
    the host has ended stood in the stores' running set forever, its card beside no session the host
    holds.

    The runner's stub carries no session status at all and its held list names `c1`, `c6` and `c8` and no
    other candidate: of the acknowledged open children, `c2`, `c5` and `c7` are omitted and `c1`, `c6` and
    `c8` are held. The omissions are discovered — `c2`, `c5` and `c7` each gain the discovery record of the
    accepted shape, `v` at the capture's `SCHEMA_VERSION`, `harness`, `session`, the `event` naming the
    discovery, its `discovery` field `post-hoc` and `at` the comparison's own moment, no tool beside them —
    `c1` is not, and `c5`'s store holds its call and its discovery alone. `c3` holds no store, and `c4`'s
    store holds a close: neither gains a record. The cycles after omit the discovered children, and the
    close stands as the record that ends them: no second close is written."""
    project = tmp_path / "project"
    project.mkdir()
    out = json.loads(_run_ts(_HERE / "profiler_contract_runner.ts", directory=project).stdout)["resolver"]
    omitting = out["named"]

    # Three discoveries, one per omission: `c7` and `c2` land on the turn that omits them, and `c5`'s with
    # `c6`'s and `c8`'s on the turn after — `c5`'s store the lift left is read late, and `c6` and `c8` were
    # the first list's held children, omitted by the second. `u-stale`, the store-less child past its start
    # grace, is the first turn's too: the dispatch records name it, and no store file did. Its own cases are
    # `test_the_plugin_resolver_discovers_a_store_less_child_past_the_start_grace`'s.
    assert sorted({*omitting["written"], *out["omitted"]["written"]}) == ["c2", "c5", "c6", "c7", "c8", "u-stale"]
    assert [record.get("event") for record in out["named"]["stores"]["c8"]] == [None]
    assert "c8" not in out["bootstrap"]["written"] and "c8" not in omitting["written"]
    call = {
        "v": 5,
        "harness": "opencode",
        "at": "2026-01-01T00:00:09.000Z",
        "session": "c5",
        "tool": "shell",
        "ok": True,
    }
    stamped, discovered = out["closed"]["stores"]["c5"]
    assert {key: value for key, value in discovered.items() if key != "at"} == {
        "v": 5,
        "harness": "opencode",
        "session": "c5",
        "event": "discovered",
        "discovery": "post-hoc",
    }
    # Each omission its own close, of the one shape: `c2`'s names `c2`, and the held list's omission is its
    # bracket class.
    assert {key: value for key, value in omitting["stores"]["c2"][1].items() if key != "at"} == {
        "v": 5,
        "harness": "opencode",
        "session": "c2",
        "event": "discovered",
        "discovery": "post-hoc",
    }
    # The `at` is the wall clock's, so it is read as a moment and nowhere pinned: it records the
    # comparison's time, not a termination.
    assert datetime.fromisoformat(discovered["at"].replace("Z", "+00:00")).tzinfo is not None
    assert stamped == call
    # The close is idempotent: the list's next cycle omits the discovered children, and the stores they
    # stand in write no second record.
    assert [record.get("event") for record in out["closed"]["stores"]["c5"]] == [None, "discovered"]
    assert out["closed"]["stores"]["c2"] == omitting["stores"]["c2"]
    # `c1` is a live child the first list held and this one omits: the pass discovers it.
    assert out["closed"]["written"] == ["c1"]


def test_the_plugin_resolver_discovers_a_store_less_child_past_the_start_grace(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the candidate derivation scanned store files alone, and
    the started-store guard excluded a store-less child besides, so a dispatch whose spawn died before its
    first record — refused at capacity, killed — was named by its dispatcher's acknowledgment and by
    nothing the pass read: its card stood on the board, and nothing could ever close it.

    The runner's `u-stale` is acknowledged and holds no store at all, its acknowledgment's `at` six minutes
    behind the tick's own `now()` — the grace exercised through the fixture's data, no clock stubbed — and
    the held list omits it: the turn writes the usual `post-hoc` discovery into the store its id names,
    creating it. `u-fresh` is the same shape one minute behind, inside the grace: it is no zombie and gains
    no store. Both sides of the boundary ride one record's moment, so an implementation reading the grace
    from any other field, or with none, discovers both or neither."""
    project = tmp_path / "project"
    project.mkdir()
    cases = json.loads(_run_ts(_HERE / "profiler_contract_runner.ts", directory=project).stdout)["resolver"]

    # The store the write created, its one record the discovery of the accepted shape: `post-hoc` is the
    # class the held list's omission is, and it is the record's first, so no second close follows it.
    created = cases["named"]["stores"]["u-stale"]
    assert [{key: value for key, value in record.items() if key != "at"} for record in created] == [
        {"v": 5, "harness": "opencode", "session": "u-stale", "event": "discovered", "discovery": "post-hoc"}
    ]
    assert datetime.fromisoformat(created[0]["at"].replace("Z", "+00:00")).tzinfo is not None
    assert "u-stale" in cases["named"]["written"]
    assert cases["closed"]["stores"]["u-stale"] == created
    # The child inside the grace: no tick's write names it, and the pass creates no store for it.
    for case in ("named", "omitted", "closed", "naming", "failed", "empty"):
        assert "u-fresh" not in cases[case]["written"], case
    assert cases["named"]["stores"]["u-fresh"] == []
    assert cases["unstarted"] == {"stale": "u-stale", "fresh": "u-fresh", "freshStore": False}


def test_the_plugin_resolver_discovers_a_child_the_next_tick_after_the_list_omits_it(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the scan adopts every store's digest and not only the
    candidates it decided, so a child the host's held list names is stamped with the bytes it held while
    held. The list's next tick omits it and nothing appends to its store — a session idle between ticks
    writes nothing — so the digest is unchanged, the child is in no candidate set, and no tick discovers
    it: the ghost stands on the board forever.

    `c8` is acknowledged and its child makes a call after the runner's startup pass, and the first held
    list names it: the tick that reads the call writes nothing, and `c8`'s store holds the call and no
    record beside it. The second list omits it with no intervening append, and the tick discovers it.
    Without the fix the second tick writes nothing. `c6` is the same child one turn earlier: the startup
    pass closed it, the first list held it, and the omitted list writes its discovery beside `c8`'s."""
    project = tmp_path / "project"
    project.mkdir()
    out = json.loads(_run_ts(_HERE / "profiler_contract_runner.ts", directory=project).stdout)["resolver"]

    # The pass that holds `c8` writes its store nothing: the call alone.
    assert [record.get("event") for record in out["named"]["stores"]["c8"]] == [None]
    # The tick that omits it discovers it, and the close stands in its store.
    assert "c8" in out["omitted"]["written"]
    assert [record.get("event") for record in out["omitted"]["stores"]["c8"]] == [None, "discovered"]
    # `c6` — held by the first list, omitted by the second, its store moved by neither — writes its close.
    assert [record.get("event") for record in out["omitted"]["stores"]["c6"]] == [None, "discovered"]


def test_the_plugin_resolver_leaves_a_dispatchers_own_store_undiscovered(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the scan's candidates are every open store under the
    root, the leaf's "children acknowledged" read wider than written, so the dispatcher's own store
    stands a candidate and a false `discovered` record lands in it.

    The runner's `s-dispatcher` acknowledges `c7` and idles, and that idle is its last record. The
    scan reads nothing as a close there — no `ENDED` and no `discovered` — so the dispatcher's store
    stands open, the held list omits it, and only the acknowledgment rule keeps it out of the candidates.
    The store's records are pinned whole: the acknowledgment and the idle, no event beside them.
    `c7` is an acknowledgment's child, and the held list omits it: its discovery is written."""
    project = tmp_path / "project"
    project.mkdir()
    out = json.loads(_run_ts(_HERE / "profiler_contract_runner.ts", directory=project).stdout)["resolver"]

    dispatch = {
        "v": 5,
        "harness": "opencode",
        "at": "2026-01-01T00:00:11.000Z",
        "session": "s-dispatcher",
        "tool": "Agent",
        "ok": True,
        "name": "devpro-coder",
        "child_agent_id": "c7",
    }
    idle = {
        "v": 5,
        "harness": "opencode",
        "session": "s-dispatcher",
        "event": "experimental.idle",
        "background": [],
        "at": "2026-01-01T00:00:12.000Z",
    }
    assert out["acknowledged"]["dispatcher"] == [dispatch, idle]
    assert [record.get("event") for record in out["empty"]["stores"]["c7"]] == [None, "discovered"]


def test_the_plugin_resolver_writes_no_second_close_for_an_idle_only_store(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the plugin's `isClose` counts `ENDED` and `DISCOVERED`
    alone, so a store the reader's last-record rule closes stands open to the scan and receives a
    false `discovered` record.

    The runner's `s-idle` holds one record, an idle with an empty background array, and the held list
    omits its id. The reader closes the run the idle names; the scan writes nothing, and the store
    stands as the one idle."""
    project = tmp_path / "project"
    project.mkdir()
    out = json.loads(_run_ts(_HERE / "profiler_contract_runner.ts", directory=project).stdout)["resolver"]

    assert out["acknowledged"]["idle"] == [
        {
            "v": 5,
            "harness": "opencode",
            "session": "s-idle",
            "event": "experimental.idle",
            "background": [],
            "at": "2026-01-01T00:00:14.000Z",
        }
    ]


def test_the_discovery_record_names_its_bracket_class(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the discovery write path carries no `discovery` field, so
    the record cannot say which bracket it bounds — the class the host's held list decides.

    The runner's stub host holds none of the candidates, and the turn that omits every open child
    discovers each, and each record names the `post-hoc` bracket the held list's omission is. The list
    read then fails on every tick after, and those write nothing — a list nobody read discovers nothing,
    and names no bracket. The record's `v` is the capture's `SCHEMA_VERSION`, the field's arrival the
    schema's own bump."""
    project = tmp_path / "project"
    project.mkdir()
    cases = json.loads(_run_ts(_HERE / "profiler_contract_runner.ts", directory=project).stdout)["resolver"]

    discovered = {child: cases["closed"]["stores"][child][1]["discovery"] for child in ("c2", "c5")}
    assert discovered == {"c2": "post-hoc", "c5": "post-hoc"}
    assert cases["failed"]["written"] == []
    assert [record.get("event") for record in cases["failed"]["stores"]["c5"]] == [None, "discovered"]
    assert cases["schema"] == SCHEMA_VERSION


def test_the_plugin_resolver_discovers_nothing_for_a_held_child_or_a_failed_read(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: an export absent from the plugin — the call raises — so
    neither the child the held list holds nor the read that failed is shown to write nothing.

    One runner run, the resolver called over the same stores. Where the list holds `c1`, `c2` and `c5`,
    every candidate is one the list holds and nothing is written. Where the list's read fails, `c5` gains
    nothing either — a list nobody read discovers nothing. An empty store — a child acknowledged and never
    started — gains none: the started-store guard, the module's `open()`."""
    project = tmp_path / "project"
    project.mkdir()
    cases = json.loads(_run_ts(_HERE / "profiler_contract_runner.ts", directory=project).stdout)["resolver"]

    assert cases["naming"]["written"] == []
    assert [record.get("event") for record in cases["naming"]["stores"]["c2"]] == [None, "discovered"]
    assert cases["failed"]["written"] == []
    assert [record.get("event") for record in cases["failed"]["stores"]["c5"]] == [None, "discovered"]
    assert cases["empty"]["written"] == []
    assert cases["empty"]["stores"]["c1"] == []


def test_the_plugin_resolver_reads_only_the_stores_that_changed(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the resolver read and parsed every store on every tick,
    though it digests each store's stat beside the read, and read the host's held list on a tick with
    nothing to decide.

    The runner's `d-k` acknowledges `k`, and after the tick that reads it its bytes are swapped for an
    acknowledgment of `q` — a store-less child past the start grace — at the same length and modification
    time. A pass that re-reads the unchanged store discovers `q`; one deciding on its earlier read
    discovers `k`, the held list's omission. The tick after has no candidate and no store-less child, and
    reads no list."""
    project = tmp_path / "project"
    project.mkdir()
    reread = json.loads(_run_ts(_HERE / "profiler_contract_runner.ts", directory=project).stdout)["resolver"]["reread"]

    assert (reread["held"], reread["omitted"], reread["quiet"]) == ([], ["k"], [])
    assert reread["quietListReads"] == 0


def test_a_second_runner_run_over_one_directory_writes_its_own_dispatches(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the runner re-run over a directory holding an earlier
    run's store reclassifies its own first acknowledgments, so a second run's records hold a resume
    record where its dispatch record stands.

    The capture decides a follow-up on the child's own store file being there, so a store the first run
    left makes the second run's first four dispatches — `ses_output` among them — read as resumes. Each
    run writes its store under a root of its own, and the second run's records are the first's."""
    project = tmp_path / "project"
    project.mkdir()
    runner = _HERE / "profiler_contract_runner.ts"
    first = json.loads(_run_ts(runner, directory=project).stdout)["records"]
    second = json.loads(_run_ts(runner, directory=project).stdout)["records"]
    # `at` and `duration_ms` are the wall clock the capture measures, so the runs are compared without
    # them; an event record carries no duration.
    for record in first + second:
        del record["at"]
        record.pop("duration_ms", None)
    assert second == first
    assert [record["tool"] for record in second if record.get("child_agent_id") == "ses_output"] == ["Agent"]
    assert [record["session"] for record in second if record.get("event") == "resume"] == ["ses_output"]


def test_a_follow_up_to_a_dispatched_child_writes_the_resume_record(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a follow-up to a dispatched child writes a second
    dispatch record, so the stores hold two dispatches of one child — one card's dispatch counted
    twice, and the board's agents column read as two runs where one reopened.

    The runner's follow-up names `ses_output` again, the child an earlier call's record already
    names and whose store the capture wrote: the return writes the child's next run's opening into
    the child's store — the resume event, an event and no tool key at all, its `session` the child's
    id, as the idle record is, and that record's fields with it — and one dispatch record for the
    child stands, the first call's. The runner writes no store the case reads: the assertions are over
    the records the capture built."""
    project = tmp_path / "project"
    project.mkdir()
    out = json.loads(_run_ts(_HERE / "profiler_contract_runner.ts", directory=project).stdout)
    records = out["records"]

    dispatches = [record for record in records if record.get("child_agent_id") == "ses_output"]
    assert len(dispatches) == 1
    assert dispatches[0]["tool"] == "Agent"
    [resume] = [record for record in records if record.get("event") == "resume"]
    assert (resume["session"], "tool" in resume) == ("ses_output", False)


def test_the_reconciliation_closes_the_child_the_idles_own_array_ends(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the reconciliation's close consulted a session map the
    live host's context never exposed — `ctx.session.active` among the keys the debug sink captured —
    so every idle's close was silently dead, and the sink's reconciliation-only `no-active-on-ctx` lines,
    carrying no `map-unread` sibling, are the field's witness. The fixture's stub carries no `active` at
    all, the live sink's captured keys.

    The runner's parent dispatches five children and idles over stores holding their calls. Its first
    idle's `background` array names one of them: the acknowledged child the array omits, `ses_ended`,
    gains its `ended` record — an event and no tool, its `session` the child's id, its `at` the idle's
    own moment — and the idle stamps its array's own length, 1, with no subtraction for the child it
    closed. The array's next idle is empty, and it closes the acknowledged children still open,
    `ses_running` among them; the parent idles again on the close it wrote and writes no second. A child
    whose own store holds a call but which no parent acknowledged, `ses_nameless`, keeps its store. An
    idle carrying no array closes nothing — the array's absence is not its emptiness — and stamps
    `null`."""
    project = tmp_path / "project"
    project.mkdir()
    output = json.loads(_run_ts(_HERE / "profiler_contract_runner.ts", directory=project).stdout)

    record = output["reconcile"]["ended"]["record"]
    # The close: an event and no tool, its `session` the child's id, its `at` the idle's own moment —
    # after every record the replay's store held.
    assert (record["session"], record["event"], "tool" in record) == ("ses_ended", "ended", False)
    assert record["at"] > "2026-01-01T00:02:00.000Z"
    # The child no parent acknowledged keeps its store: no close beside its call.
    assert output["reconcile"]["ended"]["nameless"] == [None]
    # The idle's count is its array's own length, 1, and no subtraction counts the child it closed.
    assert output["reconcile"]["ended"]["stamped"] == [1]
    # The idle carrying no array: no close written over the one the empty array's idle wrote, and the
    # count stamped `null` beside the empty array's own 0.
    assert output["reconcile"]["absent"] == {"ended": 2, "stamped": [1, None]}
    # The capture's own run, through the idle hook: the parent's idles — an array's length is the count.
    # Its second idle, an empty array after the first idle closed `ses_ended`, closes the rest of the
    # parent's acknowledged children, `ses_running` and `ses_idleonly` among them, so the run carries both
    # closes; `ses_nameless` is no acknowledgment's and stays open, and the nested case's `ses_runner` is
    # the close of a second parent, `ses_nesting`.
    records = output["records"]
    idles = [
        record["background"]
        for record in records
        if record.get("session") == "ses_reconciler" and record.get("event") == "experimental.idle"
    ]
    assert idles == [1, 0, 1, 0]
    ended = [record["session"] for record in records if record.get("event") == "ended"]
    # `ses_runner` closes here too: B16's nested case's idle names only the grandchild, so the array
    # rule leaves the child to the close set — the close is this run's, not a second reconciliation's.
    assert ended == ["ses_ended", "ses_running", "ses_runner"]


def test_a_nested_array_item_names_the_grandchild_and_leaves_the_child_to_close(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The regression: a store-wide acknowledgment set in place of the idle's
    own array closes the grandchild's store while the child still runs, and the array's rule collapses to
    naming nothing — the grandchild's run ended by a wait that was not its own.

    The declaration lists work a descendant owns "for information only" (`session.d.ts:185-189`): an
    array's `subagent` item carries the child it runs in `childSessionID`, its `sessionID` the session
    that owns the job. The runner's `ses_nesting` idles on one such item, `sessionID` its child
    `ses_runner`, `childSessionID` the grandchild it dispatched, `ses_grandchild`; both stores hold a
    call when the parent idles. The item is read as the grandchild, so the array names no acknowledged
    child and the child's store gains its `ended` record — the array's rule's own consequence, not a
    defect. The grandchild is a child of the child and outside the parent's close set, so its store gains
    nothing. What stays open, for the host's observation and the owner: whether the host's array surfaces
    a descendant's work this way, and so whether the reconciliation should read an item's
    `childSessionID` or its `sessionID`."""
    project = tmp_path / "project"
    project.mkdir()
    records = json.loads(_run_ts(_HERE / "profiler_contract_runner.ts", directory=project).stdout)["records"]

    nested_sessions = ("ses_runner", "ses_grandchild")
    # The child's store gains the close and the grandchild's none: `["ses_runner"]` where the array rule
    # holds, `["ses_runner", "ses_grandchild"]` where a store-wide acknowledgment set closes both.
    ended = [r["session"] for r in records if r.get("event") == "ended" and r["session"] in nested_sessions]
    assert ended == ["ses_runner"]
    # The parent's own idle stamps its array's length, 1.
    idles = [r for r in records if r.get("session") == "ses_nesting" and r.get("event") == "experimental.idle"]
    assert [record["background"] for record in idles] == [1]


def test_the_reconciliations_pass_and_catch_leave_sink_lines(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: `reconcileIdle`'s catch swallowed its failure and
    `reconcile` wrote no sink line — the one hook mechanism in the plugin whose passes left no
    testimony, so a `readStore` that failed, a malformed array item that silently dropped a running
    child from the close set, or any raise out of the hook's start was indistinguishable from a
    reconciliation that never ran. Before the change the file's write set holds no reconciliation
    line, and both assertions below fail.

    The runner fires an idle over its own stores whose `background` array decides the close set, and
    reads the sink the resolver's passes use: the pass's line carries the array's own length, the
    children considered for a close and the closes written. The reconciliation's catch carries its
    sink line too, but no staged shape raises it — every malformed input the reconciliation reads
    answers null or empty rather than raising — so the catch's line is code-reviewed, not
    fixture-pinned, and this test asserts the pass's line alone."""
    project = tmp_path / "project"
    project.mkdir()
    reconcile = json.loads(_run_ts(_HERE / "profiler_contract_runner.ts", directory=project).stdout)["reconcile"]
    pass_line = reconcile["pass"]
    assert pass_line["background"] == 1
    assert pass_line["candidates"] == ["ses_ended", "ses_running"]
    assert pass_line["closed"] == ["ses_ended"]


def test_the_resolver_discovers_the_child_the_host_does_not_hold(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the resolver's pass gated on the same dead session map
    read, exiting before the host's held list could decide, so a child the host no longer holds was
    never discovered.

    The fixture drops the `active` stand-in entirely — the map cannot discriminate what cannot be read —
    and the held list's answer is the case: the stub's `list` omitting an acknowledged open child writes
    its discovery, `discovery: "post-hoc"`; the stub's `list` holding a second acknowledged open child
    writes none, and it stays for the idle reconciliation."""
    project = tmp_path / "project"
    project.mkdir()
    cases = json.loads(_run_ts(_HERE / "profiler_contract_runner.ts", directory=project).stdout)["resolver"]

    # `c1`, `c6` and `c8` are held by the first list; `c2` and `c5` are omitted and discovered, `c7`
    # omitted and left undecided by that turn; `c1` is no zombie. The store-less children the dispatch
    # records name are read out: the grace's two sides are that case's own subject.
    written = [child for child in cases["named"]["written"] if not child.startswith("u-")]
    assert written == ["c7", "c2"]
    assert sorted({*written, "c5"}) == ["c2", "c5", "c7"]
    assert cases["named"]["stores"]["c2"][1]["discovery"] == "post-hoc"
    # The list holds `c1`, `c2` and `c5`: no candidate is written.
    assert cases["naming"]["written"] == []


def test_the_resolvers_first_pass_runs_at_setup(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the plugin's setup registered the resolver's timer and ran
    no pass, so the post-hoc backlog waited one `RESOLVE_MS` at best after the host started.

    The same active-less fixture — the stub's `session.active` absent, the live sink's captured keys — and
    setup's own run writes the discoveries while it runs: the runner's stores all stand before the second
    setup, no tick is fired and no interval awaited. The held list names none of the candidates, so the
    pass discovers every acknowledged open child that has started, `c1`, `c2`, `c5`, `c6` and `c7` — `c4`
    no candidate, its store's last record a close; `c8` acknowledged and its child's call made after the
    pass, so `c8`'s store stands empty when the pass reads it; `c3`'s empty beside it. The sink's pass
    line is its witness, and the run's first tick reads them as closed and writes none beside them."""
    project = tmp_path / "project"
    project.mkdir()
    cases = json.loads(_run_ts(_HERE / "profiler_contract_runner.ts", directory=project).stdout)["resolver"]

    assert [line["result"] for line in cases["bootstrap"]["passes"]] == ["pass"]
    assert cases["bootstrap"]["written"] == ["c1", "c2", "c5", "c6", "c7"]
    # `clauses.TEST_PRECONDITION`. The defect: the pass's success line carried counts alone, so a
    # discovery whose append threw silently still read as decided, and the ids a post-install reading
    # wants reached no reader of the sink. The line names the candidates and zombies it decided.
    # The scan's order is the directory's, so the ids are read as a set: the empty list holds none, and
    # every candidate is a zombie.
    [pass_line] = cases["bootstrap"]["passes"]
    assert sorted(pass_line["candidates"]) == ["c1", "c2", "c5", "c6", "c7"]
    assert sorted(pass_line["zombies"]) == ["c1", "c2", "c5", "c6", "c7"]
    # The first tick after the pass writes no second close: the pass's discovery stands in each store.
    # `u-stale` is that tick's alone — its acknowledgment's `at` stands seconds behind the pass's own
    # setup, inside the grace, so the pass discovers no store-less child.
    assert cases["named"]["written"] == ["c7", "c2", "u-stale"]
    assert [record.get("event") for record in cases["named"]["stores"]["c2"]] == [None, "discovered"]


def test_the_close_set_reopens_a_dispatch_a_resume_follows_a_discovered_close(tmp_path: Path) -> None:
    """The close-set's rule the replaced leaf sentence now states, as the reader computes it: each
    close is tested against the resumes of its dispatch, and no close against another. The precedence
    reading this guards against — a `discovered` close ending the dispatch unconditionally, the
    synthetic close surviving a resume that follows it — would leave `a-child` ended.

    The runner's `a-child` store holds the discovery the resolver writes and then a resume the capture
    writes for the same child, later than the discovery. The reader (`read.py`'s `_ended`) tests the
    close against the run's resumes, so the resume reopens it and the dispatch runs again."""
    project = tmp_path / "project"
    project.mkdir()
    out = json.loads(_run_ts(_HERE / "profiler_contract_runner.ts", directory=project).stdout)
    running = {dispatch.id for dispatch in running_dispatches(out["closeSet"]["directory"])}
    assert "a-child" in running


def test_the_close_set_ends_a_dispatch_two_closes_no_resume_leaves(tmp_path: Path) -> None:
    """The close-set's rule the replaced leaf sentence now states, as the reader computes it: the
    closes accumulate, each tested against the resumes of its dispatch. The precedence reading this
    guards against — the close-set reading the earliest close, a newer `ended` losing to an earlier
    discovery — is the reading the replaced sentence stated.

    The runner's `b-child` store holds a discovery then a newer `ended`, and no resume: the closes
    accumulate and the dispatch ends, the newer `ended` not losing to the earlier discovery."""
    project = tmp_path / "project"
    project.mkdir()
    out = json.loads(_run_ts(_HERE / "profiler_contract_runner.ts", directory=project).stdout)
    running = {dispatch.id for dispatch in running_dispatches(out["closeSet"]["directory"])}
    assert "b-child" not in running


def _captured(project: Path, wrapper: Path, *payloads: dict) -> list[subprocess.CompletedProcess[str]]:
    """Each payload run through the installed wrapper's capture in `project`, in order."""
    return [_run(wrapper, "capture", "claude", cwd=project, stdin=json.dumps(payload)) for payload in payloads]


def _store_records(project: Path, session: str) -> list[dict]:
    """The records `session`'s claude store holds, in order, none where it holds no store."""
    trace = project / ".devpro-temp" / ".profiler-claude" / f"{session}.jsonl"
    if not trace.exists():
        return []
    return [json.loads(line) for line in trace.read_text(encoding="utf-8").splitlines() if line]


def _git_project(tmp_path: Path) -> Path:
    """An empty git repository under `tmp_path`, the project a capture writes its store into."""
    project = tmp_path / "project"
    project.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)
    return project


def test_a_stop_records_the_subagents_its_background_tasks_name(tmp_path: Path, _wrapper: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: `Stop` is not captured, so a claude run an API error
    ends — no `SubagentStop` of its own — has no record that could close it, and reads as running for
    good.

    A `Stop` payload whose `background_tasks` holds a `subagent` entry and a `shell` entry writes a
    record whose `background_agents` names the subagent alone; one carrying no `background_tasks`
    writes a record with no such field, which closes nothing."""
    project = _git_project(tmp_path)
    stop = {"hook_event_name": "Stop", "session_id": "s-stop", "cwd": str(project)}
    tasks = [
        {"id": "a1", "type": "subagent", "status": "running"},
        {"id": "b1", "type": "shell", "status": "running"},
    ]

    _captured(project, _wrapper, {**stop, "background_tasks": tasks}, stop)

    [listed, bare] = _store_records(project, "s-stop")
    assert (listed["event"], listed["background_agents"]) == ("Stop", ["a1"])
    assert bare["event"] == "Stop" and "background_agents" not in bare


def test_a_send_message_records_the_child_it_resumes(tmp_path: Path, _wrapper: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a `SendMessage` call records its `to` only inside the
    clipped, masked `args` text, so nothing the read takes names the child it resumes, and a resumed
    claude dispatch reads as ended after its first stop.

    At `PostToolUse` the record carries `resumes`, the call's `to`; a failed call resumes nothing."""
    project = _git_project(tmp_path)
    call = {
        "session_id": "s-resume",
        "cwd": str(project),
        "tool_name": "SendMessage",
        "tool_input": {"to": "a1", "summary": "revision", "message": "Continue with the review's findings."},
        "tool_use_id": "toolu_send",
    }

    _captured(
        project,
        _wrapper,
        {**call, "hook_event_name": "PostToolUse"},
        {**call, "hook_event_name": "PostToolUseFailure", "tool_use_id": "toolu_failed"},
    )

    [sent, failed] = _store_records(project, "s-resume")
    assert sent["resumes"] == "a1"
    assert "resumes" not in failed


def _pre_tool_use(
    project: Path, *, tool_name: str = "Agent", prompt: str = "devpro-dispatch: plan\nRead README.md."
) -> dict:
    """A `PreToolUse` payload in the third probe's recorded shape, its session `s-start`."""
    return {
        "session_id": "s-start",
        "transcript_path": str(project.parent / "transcripts" / "s-start.jsonl"),
        "cwd": str(project),
        "prompt_id": "def78689-cfef-4528-8a18-bdf4abc3fa97",
        "permission_mode": "default",
        "effort": {"level": "medium"},
        "hook_event_name": "PreToolUse",
        "tool_name": tool_name,
        "tool_input": {
            "description": "bd10 probe",
            "prompt": prompt,
            "subagent_type": "general-purpose",
            "run_in_background": False,
        },
        "tool_use_id": "toolu_1",
    }


def _subagent_start(project: Path) -> dict:
    """A `SubagentStart` payload in the first probe's recorded shape, for child `a1` of session `s-start`."""
    return {
        "session_id": "s-start",
        "transcript_path": str(project.parent / "transcripts" / "s-start.jsonl"),
        "cwd": str(project),
        "prompt_id": "4b461df4-ed7e-42ec-b7fa-17177e619d33",
        "agent_id": "a1",
        "agent_type": "general-purpose",
        "hook_event_name": "SubagentStart",
    }


def _metadata(project: Path, fields: dict) -> None:
    """Child `a1`'s metadata file, in the directory `subagent_transcript` names for its transcript."""
    directory = subagent_transcript(project.parent / "transcripts" / "s-start.jsonl", "a1").parent
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "agent-a1.meta.json").write_text(json.dumps(fields), encoding="utf-8")


def test_an_agent_calls_pre_tool_use_records_its_target_and_opens_nothing(tmp_path: Path, _wrapper: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the dispatching call's brief stands nowhere the child's
    start can read it, so a foreground dispatch's target is known only once the child has returned.

    An `Agent` call's `PreToolUse` writes a record holding the call's `tool_use_id` and the target its
    brief's header line names, and nothing a reader takes for a call or a dispatch; another tool's
    `PreToolUse` writes nothing."""
    project = _git_project(tmp_path)

    _captured(project, _wrapper, _pre_tool_use(project), _pre_tool_use(project, tool_name="Bash"))

    [record] = _store_records(project, "s-start")
    assert (record["event"], record["tool_use_id"], record["plan_target"]) == ("PreToolUse", "toolu_1", "plan")
    assert not {"tool", "agent_id", "child_agent_id"} & set(record)


def test_a_subagent_start_opens_the_child_with_its_calls_target(tmp_path: Path, _wrapper: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: `SubagentStart` is not captured, so a foreground
    dispatch has no record while its child runs — its only opening is the `Agent` call's, written once
    the child has returned.

    The child's metadata file names the dispatching call's `toolUseId`, and the session's store holds
    that call's `PreToolUse` record: the `SubagentStart` record names the child and its type, and
    carries the call's target."""
    project = _git_project(tmp_path)
    _metadata(
        project,
        {
            "agentType": "general-purpose",
            "description": "bd10 probe",
            "toolUseId": "toolu_1",
            "requestShape": "foreground",
        },
    )

    [_, started] = _captured(project, _wrapper, _pre_tool_use(project), _subagent_start(project))

    assert started.stderr == ""
    [_, record] = _store_records(project, "s-start")
    assert (record["event"], record["child_agent_id"], record["agent_type"], record["plan_target"]) == (
        "SubagentStart",
        "a1",
        "general-purpose",
        "plan",
    )


@pytest.mark.parametrize(
    ("metadata", "cause"),
    [
        pytest.param(None, "metadata file", id="no-metadata-file"),
        pytest.param({"agentType": "general-purpose", "requestShape": "foreground"}, "toolUseId", id="no-tool-use-id"),
        pytest.param({"toolUseId": "toolu_other"}, "PreToolUse", id="no-matching-record"),
    ],
)
def test_a_subagent_start_whose_lookup_misses_stands_without_a_target(
    tmp_path: Path, _wrapper: Path, metadata: dict | None, cause: str
) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a lookup miss drops the `SubagentStart` record, or
    leaves it silent, so a dispatch whose target cannot be read either vanishes from the board or
    gives no account of why it shows unjoined.

    No metadata file, one with no `toolUseId`, or a `toolUseId` no `PreToolUse` record carries: the
    record still stands, naming the child and no target, and one stderr line names the child and the
    miss."""
    project = _git_project(tmp_path)
    if metadata is not None:
        _metadata(project, metadata)

    [_, started] = _captured(project, _wrapper, _pre_tool_use(project), _subagent_start(project))

    [_, record] = _store_records(project, "s-start")
    assert (record["child_agent_id"], "plan_target" in record) == ("a1", False)
    [line] = started.stderr.splitlines()
    assert "a1" in line and cause in line


def test_a_pre_tool_use_record_writes_no_note_and_raises_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the note write fires on any record carrying a package
    target, so a `PreToolUse` record — a target and no child — raises `KeyError: 'child_agent_id'`,
    which the wrapper's catch-all hides from every case run through it.

    `capture` called directly on a `PreToolUse` payload whose brief names `BD3` returns the store
    file, which holds the record and its target."""
    monkeypatch.delenv("CLAUDE_PROJECT_DIR", raising=False)
    project = _git_project(tmp_path)

    file = capture("claude", json.dumps(_pre_tool_use(project, prompt="devpro-dispatch: BD3\nWork the package.")))

    assert file is not None
    [record] = [json.loads(line) for line in file.read_text(encoding="utf-8").splitlines() if line]
    assert record["plan_target"] == "BD3"
