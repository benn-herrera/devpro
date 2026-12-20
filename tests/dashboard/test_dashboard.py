from pathlib import Path

import pytest

from devpro.dashboard.server import DashboardServer
from tests.logcheck import Logged


def test_failed_request_is_one_error_line(tmp_path: Path, logged: Logged, capsys: pytest.CaptureFixture[str]) -> None:
    server = DashboardServer(str(tmp_path), port=0)
    try:
        try:
            raise RuntimeError("boom")
        except RuntimeError:
            server.handle_error(None, ("127.0.0.1", 0))
        failed = capsys.readouterr().err
        try:
            raise ConnectionResetError()
        except ConnectionResetError:
            server.handle_error(None, ("127.0.0.1", 0))
        gone = capsys.readouterr().err
    finally:
        server.server_close()

    logged.expect("error", "request failed: RuntimeError: boom")
    assert failed == "request failed: RuntimeError: boom\n"
    assert gone == ""
    errors = [record for record in logged.records() if record["level"] == "error"]
    assert [record["message"] for record in errors] == ["request failed: RuntimeError: boom"]
    assert "traceback" not in errors[0]
