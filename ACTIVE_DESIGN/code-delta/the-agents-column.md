# [The agents column](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md)

**CODE:** `devpro/profiler/address.py` gains `post_agent_state(root, body)`: it reads the address
file under `root` and raises `FileNotFoundError` where it does not stand; it raises an `OSError`
naming the URL where the URL is not of the loopback form; and it posts `body` once to
`SNAPSHOT_PATH` through `post_json`. `devpro/profiler/report.py`'s `report` calls it in place of its
own read, check and post, naming each failure at `ERROR` as now. This refactor keeps the claude
bridge's behavior as the leaf states it.

**TEST:** none. No existing test reaches `report.py`'s post. The a0lite bridge's calls through
`post_agent_state` are shown by `test_a0lite_entry.py`'s tests 1 and 2 (a0lite entry): a posted
state and a missing address file.

