"""The logging layer: console routing, held records and the fatal report of an escaping exception."""

import contextlib
import io
import logging
from collections.abc import Callable
from pathlib import Path

import pytest

from devpro import log
from tests.logcheck import Logged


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
