# P3 Agent names read without the plugin's namespace

Lifetime: shipped. Rating: expert.

Applies [The agents column](../ACTIVE_DESIGN.md#the-agents-column) (SPEC),
[Shipped files](../ACTIVE_DESIGN.md#shipped-files) (SPEC) and
[The agents column](../ACTIVE_DESIGN.md#the-agents-column-1) (ARCHITECTURE). It applies Shipped
files' one pair and the first pair of each agents-column entry, the dispatch card's name; P5
applies the rest of those two entries. After this package lands, the deltas-applied run reports
`landed: 11`.

Scope:

- `devpro/profiler/read.py`: `AGENT_PREFIX`, `rendered_name`, `bare_agent_name`'s docstring.
- `devpro/profiler/pages.py`: `AGENT_PREFIX_LINE`, the index script's strip at :1249.
- `devpro/profiler/view.html`: `shownName` at :89.
- `devpro/kanban/server.py`: `_card`.
- `devpro/kanban/board.py`: the `DispatchNote` names that the package dots' titles show.
- Their tests.
- The three leaves the pairs name.

Facts:

- `devpro/profiler/read.py:464` reads `AGENT_PREFIX = "devpro-"`, and `rendered_name` (:467-470)
  strips that alone. Claude records carry `devpro:<name>`.
  `grep -h -o '"agent_type": *"[^"]*"' .devpro-temp/.profiler-claude/*.jsonl | sort | uniq -c | sort -rn | head -5`
  returned `762 "agent_type":"devpro:architect"` first. The same grep for `"name":"[^"]*"` over
  the records with `"tool":"Agent"` returned `11 "name":"devpro:architect"` first. The strip covers both namespaces the reference prefix gives, `<plugin>-` and
  `<plugin>:` (`Harness.reference_prefix`, ARCHITECTURE Rendering, Placeholders), with the plugin
  name from `components.NAME` as today.
- The JS strips read one filled line, `AGENT_PREFIX_LINE` (`pages.py:303-307`). It is filled into
  `view.html:88` and the index script `pages.py:1167`, and the strips are `.replace(AGENT_PREFIX, '')`
  at `view.html:89` and `pages.py:1249`. One filled line must still carry every spelling, for
  example as a pattern both strips use.
- The board: `kanban/server.py:271-276` `_card` sends `asdict(dispatch)`, and
  `devpro/kanban/assets/board.js:333,355,372` shows `dispatch.name`. The card and the dots' titles take `read.rendered_name(name, "Agent")`
  server-side, so the client keeps no prefix of its own.
- Reference search: `git grep -n "AGENT_PREFIX\|rendered_name\|shownName" -- devpro tests` returns
  `devpro/profiler/pages.py:25,38,303,307,726,807,1004,1007,1037,1167,1249`,
  `devpro/profiler/read.py:464,467,470,475,479,485`, `devpro/profiler/view.html:86-89` and its
  `shownName` call sites, `tests/dashboard/test_server.py:1515`, and
  `tests/profiler/test_page_data.py:12-14,212-251,351-367`.

Tests pinning it:

- `tests/profiler/test_tree.py:422` `test_a_rendered_call_label_drops_the_set_prefix`, which gains
  a `devpro:` parameter.
- `tests/profiler/test_page_data.py:210-260` and `:351-370`. The prefix line's form changes.
- `tests/dashboard/test_server.py:1486` `test_a_rendered_agent_name_drops_the_set_prefix`.
- `:1515`, which asserts the index script's JS text verbatim. It is a checksum test; loosen it to
  the rendered behavior.

Test added: a board-payload test with a `devpro:`-named claude dispatch, asserting the card's name
and the dot's title read bare. The defect it fails on: the board shows the recorded name with its
namespace.

Done-line: `just test profiler` (about 16s); `just test kanban` (about 58s); `just lint` (2.3s);
`just dev-check-design-deltas-applied` (`landed: 11`, under 1s); `just check-links` (under 1s).

