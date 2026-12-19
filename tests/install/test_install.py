import logging
from collections.abc import Sequence
from pathlib import Path

import pytest

from devpro.errors import InputError
from devpro.preflight import preflight
from tests.logcheck import Logged


@pytest.mark.parametrize(
    ("ending", "expected"),
    [
        (None, None),
        (InputError("refused"), InputError),
        (RuntimeError("boom"), RuntimeError),
    ],
    ids=["returns", "raises-input-error", "raises-other"],
)
def test_held_records_are_logged_again_under_their_source(
    tmp_path: Path, logged: Logged, ending: Exception | None, expected: type[Exception] | None
) -> None:
    target = tmp_path / "target"
    target.mkdir()

    def install(bases: Sequence[Path]) -> None:
        logging.getLogger("devpro.test").warning("left alone: x")
        if ending is not None:
            raise ending

    if expected is None:
        preflight([(target, [])], install=install)
    else:
        with pytest.raises(expected):
            preflight([(target, [])], install=install)

    records = logged.records()
    assert len(records) == 1
    assert records[0]["message"] == "left alone: x"
    assert records[0]["level"] == "debug"
    assert records[0]["source"] == "devpro.test"
