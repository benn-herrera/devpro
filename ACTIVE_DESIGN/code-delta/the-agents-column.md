# [The agents column](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md)

**CODE:** `devpro/profiler/address.py` gains `post_agent_state(root, body)`: it reads the address
file under `root` and raises `FileNotFoundError` where it does not stand; it raises an `OSError`
naming the URL where the URL is not of the loopback form; and it posts `body` once to
`SNAPSHOT_PATH` through `post_json`. `devpro/profiler/report.py`'s `report` calls it in place of its
own read, check and post, naming each failure at `ERROR` as now. This refactor keeps the claude
bridge's behavior as the leaf states it.

**TEST:** New, unit, in `tests/profiler/test_profiler.py`:
`test_post_agent_state_raises_file_not_found_without_an_address_file`. It shows the leaf's
missing-address case at the one call the a0lite bridge keys its silence on: the bridge names a
refused address or post and says nothing where the address file does not stand, and it tells them
apart only by the class `post_agent_state` raises.

Setup: a `tmp_path` root holding no address file; nothing is faked. Oracle: `post_agent_state(root,
{})` raises `FileNotFoundError`, not a wider `OSError`, and its message names
`address.address_file(root)`. It fails on a missing file raised as a plain `OSError`, which the
bridge would then name to the user.

The bridge's own silence on that error is not shown: the entry imports a0lite's `core` and
`extensions`, which load only inside an a0lite process, and resolves its relative import only in a
plugin's layout, so showing it needs an a0lite run with no dashboard, a setup the regular suite's
a0lite runs no longer have. The `except FileNotFoundError` that holds it is a reviewed line, not a
tested one. A posted state is shown by `test_a0lite_entry.py`'s test 1 (a0lite entry). No existing
test reaches `report.py`'s post.
