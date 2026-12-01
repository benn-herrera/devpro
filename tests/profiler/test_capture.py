"""record• payload• bytes• model"""

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from devpro.profiler.capture import capture, subagent_transcript
from devpro.profiler.pages.presentation import DATA_MARK
from devpro.profiler.values import SCHEMA_VERSION
from tests.conftest import page_data

from .conftest import (
    _CALL_KEYS,
    _PACKAGE_ROOT,
    _PAGE_KEYS,
    _PAYLOAD,
    _RECORD_FIELDS,
    _installed_wrapper,
    _plan,
    _run,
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
