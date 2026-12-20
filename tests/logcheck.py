"""Reconciling a run's log records with the records a test states it expects."""

import json
from collections.abc import Collection, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path

RECONCILED_LEVELS = frozenset({"warning", "error", "fatal"})

Record = Mapping[str, object]


@dataclass(frozen=True)
class Expectation:
    """One record of `level` whose message is any one of `messages`, each exact."""

    level: str
    messages: frozenset[str]

    def meets(self, record: Record) -> bool:
        return record["level"] == self.level and record["message"] in self.messages


def reconcile(records: Sequence[Record], expectations: Sequence[Expectation]) -> tuple[list[Record], list[Expectation]]:
    """Return the `warning`-and-above records no expectation consumes, and the expectations no record meets.

    Each expectation consumes one record of its level and message, regardless of order, and a record
    satisfies one expectation at most. The pairing is a maximum matching, so an expectation holding
    several messages never takes the record another expectation alone could use.
    """
    pool = [record for record in records if record["level"] in RECONCILED_LEVELS]
    candidates = [[index for index, record in enumerate(pool) if expected.meets(record)] for expected in expectations]
    owner: dict[int, int] = {}

    def claim(expectation: int, visited: set[int]) -> bool:
        for index in candidates[expectation]:
            if index not in visited:
                visited.add(index)
                if index not in owner or claim(owner[index], visited):
                    owner[index] = expectation
                    return True
        return False

    unmet = [expected for position, expected in enumerate(expectations) if not claim(position, set())]
    unconsumed = [record for index, record in enumerate(pool) if index not in owner]
    return unconsumed, unmet


class Logged:
    """A test's `DEVPRO_LOG` file, and the `warning`, `error` and `fatal` records the test expects in it."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self.expectations: list[Expectation] = []

    def expect(self, level: str, message: str | Collection[str]) -> None:
        """Expect one record of `level` whose message is `message`, or any one of a collection of messages."""
        messages = frozenset({message}) if isinstance(message, str) else frozenset(message)
        self.expectations.append(Expectation(level, messages))

    def records(self) -> list[dict[str, object]]:
        """The file's records, parsed, in order; none where the file is absent."""
        if not self.path.exists():
            return []
        return [json.loads(line) for line in self.path.read_text(encoding="utf-8").splitlines()]


def expect_one(logged: Logged, level: str, *values: str) -> str:
    """Find the one `level` record whose message contains each of `values`, expect it, and return its
    message."""
    messages = [
        str(record["message"])
        for record in logged.records()
        if record["level"] == level and all(value in str(record["message"]) for value in values)
    ]
    assert len(messages) == 1, f"one {level} record naming {values}, found {messages}"
    logged.expect(level, messages[0])
    return messages[0]
