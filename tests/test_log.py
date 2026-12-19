"""The logging layer: console routing, held records and the fatal report of an escaping exception."""

import contextlib
import io
import logging
import os
import re
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

import pytest

from devpro import log
from tests.logcheck import Logged

RunVerb = Callable[[list[str]], tuple[int, str, str]]

# check-links' breach line and summary, in their SPEC forms, for a file holding one broken and one good link.
LINKED_DOC = "[good](doc.md)\n[bad](missing.md)\n"
BREACH = "doc.md:2: missing.md: missing file"
SUMMARY = "links checked: 2, broken: 1"


def _linked_tree(root: Path) -> None:
    (root / ".git").mkdir()
    (root / "doc.md").write_text(LINKED_DOC, encoding="utf-8")


def test_log_tees_every_printed_line(
    run_verb: RunVerb, logged: Logged, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    _linked_tree(tmp_path)
    monkeypatch.chdir(tmp_path)

    monkeypatch.delenv(log.LOG_PATH_VARIABLE)
    unset = run_verb(["check-links", "doc.md"])
    monkeypatch.setenv(log.LOG_PATH_VARIABLE, str(logged.path))
    logged.expect("warning", BREACH)
    first = run_verb(["check-links", "doc.md"])
    logged.expect("warning", BREACH)
    second = run_verb(["check-links", "doc.md"])

    assert unset == (1, SUMMARY + "\n", BREACH + "\n")
    assert first == unset
    assert second == unset
    records = logged.records()
    assert [(record["level"], record["message"]) for record in records] == [
        ("warning", BREACH),
        ("info", SUMMARY),
        ("warning", BREACH),
        ("info", SUMMARY),
    ]
    for record in records:
        assert set(record) == {"time", "level", "pid", "source", "message"}
        assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{3}Z", str(record["time"]))
        assert record["pid"] == os.getpid()


def test_unwritable_log_is_reported_once(run_verb: RunVerb, monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    _linked_tree(tmp_path)
    blocker = tmp_path / "blocker"
    blocker.write_text("a file, so no log can sit below it\n", encoding="utf-8")
    unwritable = blocker / "devpro.log"
    monkeypatch.setenv(log.LOG_PATH_VARIABLE, str(unwritable))
    monkeypatch.chdir(tmp_path)

    status, out, err = run_verb(["check-links", "doc.md"])

    assert status == 1
    assert out == SUMMARY + "\n"
    assert BREACH in err.splitlines()
    prefix = f"cannot write the log: {unwritable}: "
    reports = [line for line in err.splitlines() if line.startswith(prefix)]
    assert len(reports) == 1
    assert reports[0] != prefix


def test_console_routes_by_level(capsys: pytest.CaptureFixture[str], logged: Logged) -> None:
    log.configure()
    logger = logging.getLogger("devpro.test")
    logger.debug("d")
    logger.info("i")
    logger.warning("w")
    logger.error("e")
    logger.critical("c")
    logged.expect("warning", "w")
    logged.expect("error", "e")
    logged.expect("fatal", "c")
    assert capsys.readouterr() == ("i\n", "w\ne\nc\n")

    with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()) as err:
        logger.info("redirected info")
        logger.warning("redirected warning")
    logged.expect("warning", "redirected warning")
    assert (out.getvalue(), err.getvalue()) == ("redirected info\n", "redirected warning\n")
    assert capsys.readouterr() == ("", "")

    log.console_to_stderr()
    logger.info("hook info")
    assert capsys.readouterr() == ("", "hook info\n")

    assert [(record["level"], record["message"]) for record in logged.records()] == [
        ("debug", "d"),
        ("info", "i"),
        ("warning", "w"),
        ("error", "e"),
        ("fatal", "c"),
        ("info", "redirected info"),
        ("warning", "redirected warning"),
        ("info", "hook info"),
    ]


class _BrokenStream(io.StringIO):
    """A stream with no descriptor whose every write fails as a pipe with no reader does."""

    def __init__(self) -> None:
        super().__init__()
        self.writes = 0

    def write(self, text: str) -> int:
        self.writes += 1
        raise BrokenPipeError


def test_failed_stream_is_written_no_more(capsys: pytest.CaptureFixture[str], logged: Logged) -> None:
    stream = _BrokenStream()
    logger = logging.getLogger("devpro.test")
    with contextlib.redirect_stdout(stream):
        logger.info("one")
        logger.warning("two")
        logger.info("three")
    logged.expect("warning", "two")

    assert stream.writes == 1
    assert capsys.readouterr().err == "two\n"
    assert [(record["level"], record["message"]) for record in logged.records()] == [
        ("info", "one"),
        ("warning", "two"),
        ("info", "three"),
    ]


def test_closed_stdout_prints_nothing(logged: Logged, tmp_path: Path) -> None:
    (tmp_path / "d.md").write_text("# Doc\n\n## One\n\nfirst\n\n## Two\n\nsecond\n", encoding="utf-8")
    read_end, write_end = os.pipe()
    try:
        os.close(read_end)
        result = subprocess.run(
            [sys.executable, "-m", "devpro", "dice", "d.md", "--out", "tree"],
            cwd=tmp_path,
            stdin=subprocess.DEVNULL,
            stdout=write_end,
            stderr=subprocess.PIPE,
            text=True,
            timeout=60,
        )
    finally:
        os.close(write_end)

    assert (result.returncode, result.stderr) == (0, "")
    last = logged.records()[-1]
    assert last["level"] == "info"
    assert str(last["message"]).startswith("links checked:")


@pytest.mark.parametrize("log_set", [True, False], ids=["DEVPRO_LOG set", "DEVPRO_LOG unset"])
def test_unformattable_record_raises(
    log_set: bool, capsys: pytest.CaptureFixture[str], logged: Logged, monkeypatch: pytest.MonkeyPatch
) -> None:
    if not log_set:
        monkeypatch.delenv(log.LOG_PATH_VARIABLE)
        log.configure()
    with pytest.raises(TypeError):
        logging.getLogger("devpro.test").info("%s %s", "one")
    assert capsys.readouterr().err == ""


def test_held_records_reach_no_handler(capsys: pytest.CaptureFixture[str], logged: Logged) -> None:
    log.configure()
    logger = logging.getLogger("devpro.test")
    with log.held() as kept:
        logger.info("held info")
        logger.warning("held warning")
    logger.info("after")

    assert [(record.levelno, record.getMessage()) for record in kept] == [
        (logging.INFO, "held info"),
        (logging.WARNING, "held warning"),
    ]
    assert capsys.readouterr() == ("after\n", "")
    assert [(record["level"], record["message"]) for record in logged.records()] == [("info", "after")]


def test_escaping_exception_is_fatal(
    run_verb: Callable[[list[str]], tuple[int, str, str]],
    logged: Logged,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    def boom(*args: object, **kwargs: object) -> bool:
        raise RuntimeError("boom")

    monkeypatch.setattr("devpro.dicing.linkcheck.check_markdown_links", boom)
    monkeypatch.chdir(tmp_path)
    logged.expect("fatal", "fatal: RuntimeError: boom")

    status, _, err = run_verb(["check-links", "."])

    assert status == 1
    lines = err.splitlines()
    assert lines[0] == "fatal: RuntimeError: boom"
    assert lines[-1] == "RuntimeError: boom"
    last = logged.records()[-1]
    assert last["level"] == "fatal"
    assert "RuntimeError: boom" in str(last["traceback"])
