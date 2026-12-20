"""The logging layer's configuration: the console handler and the `DEVPRO_LOG` JSON-lines file handler.

Every module logs through `logging.getLogger(__name__)`; this module alone installs handlers, on the
`devpro` logger.
"""

import contextlib
import json
import logging
import os
import sys
from collections.abc import Iterator
from datetime import UTC, datetime
from pathlib import Path
from typing import TextIO

LOG_PATH_VARIABLE = "DEVPRO_LOG"

_ROOT = logging.getLogger("devpro")
_logger = logging.getLogger(__name__)
_formatter = logging.Formatter("%(message)s")


def _point_at_null_device(stream: TextIO) -> None:
    """Point `stream`'s file descriptor, where it has one, at the null device, so the interpreter's
    flush of it at exit fails no more."""
    try:
        descriptor = stream.fileno()
    except (OSError, ValueError):
        return
    null_device = os.open(os.devnull, os.O_WRONLY)
    os.dup2(null_device, descriptor)
    os.close(null_device)


class _ConsoleHandler(logging.Handler):
    """Writes `INFO` to stdout, or to stderr once `info_to_stderr` is set, and `WARNING` and above to
    stderr. The stream is looked up at each record, so a redirect made after configuration receives it.

    A stream whose write or flush fails is written no more, and nothing is printed about it; the
    other stream is still written. A record whose message cannot be formatted raises from the
    logging call: `handleError` is never called.
    """

    def __init__(self) -> None:
        super().__init__(logging.INFO)
        self.setFormatter(_formatter)
        self.info_to_stderr = False
        self._failed: set[TextIO] = set()

    def emit(self, record: logging.LogRecord) -> None:
        line = self.format(record) + "\n"
        to_stderr = record.levelno >= logging.WARNING or self.info_to_stderr
        stream = sys.stderr if to_stderr else sys.stdout
        if stream in self._failed:
            return
        try:
            stream.write(line)
            stream.flush()
        except (OSError, ValueError):
            self._failed.add(stream)
            _point_at_null_device(stream)


def _level_word(record: logging.LogRecord) -> str:
    return "fatal" if record.levelno >= logging.CRITICAL else record.levelname.lower()


def _utc_time(created: float) -> str:
    """`created` as ISO 8601 in UTC, with milliseconds and a `Z` suffix."""
    stamp = datetime.fromtimestamp(created, UTC).isoformat(timespec="milliseconds")
    return stamp.removesuffix("+00:00") + "Z"


def _report_unwritable(path: str, exc: OSError) -> None:
    _logger.warning("cannot write the log: %s: %s", path, exc.strerror or exc)


class _FileHandler(logging.Handler):
    """Appends each record to an open file as one JSON object and its newline, in one write.

    The first failed write is reported, the file is closed, and every later record is dropped.
    """

    def __init__(self, path: str, file: TextIO) -> None:
        super().__init__(logging.DEBUG)
        self._path = path
        self._file: TextIO | None = file

    def emit(self, record: logging.LogRecord) -> None:
        if self._file is None:
            return
        entry: dict[str, object] = {
            "time": _utc_time(record.created),
            "level": _level_word(record),
            "pid": record.process,
            "source": record.name,
            "message": record.getMessage(),
        }
        if record.exc_info:
            entry["traceback"] = _formatter.formatException(record.exc_info)
        try:
            self._file.write(json.dumps(entry) + "\n")
            self._file.flush()
        except OSError as exc:
            file, self._file = self._file, None
            # The failure is reported below; a close that fails the same way has nothing to add.
            with contextlib.suppress(OSError):
                file.close()
            _report_unwritable(self._path, exc)

    def close(self) -> None:
        if self._file is not None:
            self._file.close()
            self._file = None
        super().close()


def configure() -> None:
    """Install the console handler, and the file handler where `DEVPRO_LOG` names a file, on the `devpro`
    logger, closing and removing every handler an earlier call installed.

    A log file that cannot be opened is reported once, on the console alone, and the run goes on without it.
    """
    for handler in list(_ROOT.handlers):
        _ROOT.removeHandler(handler)
        handler.close()
    _ROOT.setLevel(logging.DEBUG)
    _ROOT.propagate = False
    _ROOT.addHandler(_ConsoleHandler())
    path = os.environ.get(LOG_PATH_VARIABLE)
    if not path:
        return
    try:
        file = Path(path).open("a", encoding="utf-8")
    except OSError as exc:
        _report_unwritable(path, exc)
        return
    _ROOT.addHandler(_FileHandler(path, file))


def console_to_stderr() -> None:
    """Send `INFO` to stderr as well, until the next `configure()`."""
    for handler in _ROOT.handlers:
        if isinstance(handler, _ConsoleHandler):
            handler.info_to_stderr = True


class _HoldingHandler(logging.Handler):
    def __init__(self, kept: list[logging.LogRecord]) -> None:
        super().__init__(logging.DEBUG)
        self._kept = kept

    def emit(self, record: logging.LogRecord) -> None:
        self._kept.append(record)


@contextlib.contextmanager
def held() -> Iterator[list[logging.LogRecord]]:
    """A context in which the `devpro` logger's records reach neither the console nor the file.

    It yields the list it keeps them in, in order, each with its level.
    """
    kept: list[logging.LogRecord] = []
    handlers = list(_ROOT.handlers)
    for handler in handlers:
        _ROOT.removeHandler(handler)
    holder = _HoldingHandler(kept)
    _ROOT.addHandler(holder)
    try:
        yield kept
    finally:
        _ROOT.removeHandler(holder)
        for handler in handlers:
            _ROOT.addHandler(handler)
