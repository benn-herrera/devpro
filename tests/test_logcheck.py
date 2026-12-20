"""The reconciliation of a run's log records with a test's stated expectations."""

import pytest

from tests.logcheck import Expectation, reconcile


def _record(level: str, message: str) -> dict[str, object]:
    return {"level": level, "message": message}


def _expect(level: str, *messages: str) -> Expectation:
    return Expectation(level, frozenset(messages))


@pytest.mark.parametrize(
    ("records", "expectations", "unconsumed", "unmet"),
    [
        pytest.param([_record("warning", "a")], [], [_record("warning", "a")], [], id="unexpected-warning"),
        pytest.param([], [_expect("error", "a")], [], [_expect("error", "a")], id="expectation-without-record"),
        pytest.param(
            [_record("warning", "a")],
            [_expect("error", "a")],
            [_record("warning", "a")],
            [_expect("error", "a")],
            id="same-message-other-level",
        ),
        pytest.param([_record("error", "a")], [_expect("error", "a", "b")], [], [], id="either-message-first"),
        pytest.param([_record("error", "b")], [_expect("error", "a", "b")], [], [], id="either-message-second"),
        pytest.param(
            [_record("warning", "a"), _record("warning", "a")],
            [_expect("warning", "a")],
            [_record("warning", "a")],
            [],
            id="one-record-per-expectation",
        ),
        pytest.param([_record("info", "a"), _record("debug", "b")], [], [], [], id="info-and-debug-ignored"),
        pytest.param(
            [_record("warning", "b"), _record("fatal", "a")],
            [_expect("fatal", "a"), _expect("warning", "b")],
            [],
            [],
            id="order-ignored",
        ),
        pytest.param(
            [_record("warning", "a"), _record("warning", "b")],
            [_expect("warning", "a", "b"), _expect("warning", "a")],
            [],
            [],
            id="maximum-matching",
        ),
    ],
)
def test_reconcile(
    records: list[dict[str, object]],
    expectations: list[Expectation],
    unconsumed: list[dict[str, object]],
    unmet: list[Expectation],
) -> None:
    assert reconcile(records, expectations) == (unconsumed, unmet)
