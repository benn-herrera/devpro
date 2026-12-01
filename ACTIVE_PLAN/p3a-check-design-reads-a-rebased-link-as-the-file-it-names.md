# P3a check-design reads a rebased link as the file it names

Lifetime: shipped. Rating: expert.

Applies [check-design](../ACTIVE_DESIGN.md#check-design): its fifth pair, the link reading in
*The delta claims*. With it, the check counts P3's two linked pairs (the SPEC agents column's first
pair and Shipped files' pair) as landed. After this package lands, the deltas-applied run reports
`landed: 12`.

Scope:

- `devpro/dicing/linkrewrite.py`: gains `rebase_links(lines, source, destination)`, moved from
  `devpro/kanban/board.py:614-628` `_rebased`, unchanged in behavior. Its docstring also states
  that both directories may be absolute (Facts, *The path form*). `linkrewrite.py` imports
  `fence_flags` from `.textfile`; it imports `scan` from `.linkscan` already (:12).
- `devpro/kanban/board.py`:
  - `_rebased` is deleted, and its callers at :269 and :320 call `rebase_links`.
  - The import at :22 (`from ..dicing.linkrewrite import never_rebased, rel`) adds `rebase_links`.
    `never_rebased` and `rel` stay; :560 and :690 still use them.
  - `scan` is dropped from :23 (`from ..dicing.linkscan import link_targets, scan`), and
    `fence_flags` from :25 (`from ..dicing.textfile import fence_flags, is_blank, read_text, replace_lines`).
    `grep -n "scan(\|fence_flags(" devpro/kanban/board.py` returns :628 alone, the moved body.
    The review placed these imports at :24 and :26; the file holds them at :23 and :25.
- `devpro/doccheck/plancheck.py`:
  - `_pair_state` (:215-233);
  - the plain branch of `_design_report` (:284-298, its match at :290);
  - a helper beside `_normalized` (:195) that puts a text's links in the canonical form below.
- `PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md`.
- `PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md`, carried by
  the plan. Its first sentence's "with each run of whitespace read as one space and every other
  character exact" becomes "with each run of whitespace read as one space, each relative link read
  as the file it names, and every other character exact".
- The new data cases under `tests/dicing/data/`.

Facts:

- **The defect.** `_pair_state` matches `_normalized(pair.becomes) in _normalized(target)`
  (`plancheck.py:222-225`), with whitespace the only thing normalized. A design writes a becomes'
  relative links from its own directory, and the applier rebases them to the target leaf. So an
  applied linked pair reads `drifted`.
- **Observed after P3:** `just dev-check-design-deltas-applied` reported
  `pairs: 36, landed: 9, pending: 25, drifted: 2, conflicting: 0, problems: 2`.
  `just dev-check-design` reports `from not found` at `ACTIVE_DESIGN.md:129` and `:193`, the
  agents-column and Shipped files pairs, as the design stands with this package's pair in it. That
  is the same defect in plain mode.
- **The leaf's link form.** The Shipped files leaf holds
  `[Rendering](../../../PROJECT_DOCS/SPEC/rendering.md#rendering)`
  (`grep -n "without the plugin" PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md` returns :213),
  and the becomes writes `PROJECT_DOCS/SPEC/rendering.md#rendering`. The two name one file by
  different strings, so a lexical rebase of the becomes to the leaf would still miss.
- **The match.** Both sides take one canonical form before they are compared: each relative link
  target is read as the file it names.
  - A passage's links (from and becomes alike) resolve from the directory of `pair.path`, the
    design file the pair stands in.
  - The target's links resolve from the directory of `pair.target`.

  `rebase_links` does the resolution. Per line it runs `devpro.dicing.linkscan.scan` with a
  callback that leaves a `never_rebased` target (`devpro.dicing.linkrewrite.never_rebased`) as
  written, and makes any other `rel(destination, posixpath.normpath(posixpath.join(source, path)))`,
  its fragment kept. Lines inside fenced code (`devpro.dicing.textfile.fence_flags`) and code spans
  stay unchanged. Each side is passed with its own source and one shared destination, so both come
  out in the same form:
  - the passage: `rebase_links(passage_lines, source=<pair.path's directory>, destination="")`;
  - the target: `rebase_links(target_lines, source=<pair.target's directory>, destination="")`.

  Then whitespace is normalized and the substring match runs as now, in both modes. A rebase of
  only one side would miss a passage link written `./other.md`, and a target in the design's own
  directory.
  - Under this form, the leaf's `../../../PROJECT_DOCS/SPEC/rendering.md` from
    `<root>/PROJECT_DOCS/SPEC/deployed-surfaces/` and the becomes' `PROJECT_DOCS/SPEC/rendering.md`
    from `<root>/` both read `<root>/PROJECT_DOCS/SPEC/rendering.md`.
  - No from passage in the design carries a link today: the five passage links are all in becomes
    passages. `awk '/^\*\*As it stands:\*\*/{m="from"} /^\*\*Becomes:\*\*/{m="becomes"} /^```/{f=!f; next} f && /\]\(/ {print NR": "m}' ACTIVE_DESIGN.md`
    prints five lines, every one `becomes`. The rule still covers a from.
- **The path form.** `Pair.path` and `Pair.target` are absolute: the check's output names
  `/Users/…/ACTIVE_DESIGN.md` and `/Users/…/check-design.md`. P3a passes absolute directories,
  `posixpath.dirname` of each, as `source`, and `""` as `destination`.
  - `rel("", "/a/b.md")` splits `""` to no segments and the absolute path to `["", "a", "b.md"]`,
    so it returns `"/a/b.md"` (`python3 -c 'from devpro.dicing.linkrewrite import rel; print(rel("", "/a/b.md"))'`
    prints `/a/b.md`). The canonical form is the absolute, normalized path the link names.
  - `posixpath.normpath(posixpath.join("/a/x", "../b.md"))` is `"/a/b.md"`.

  No project root is needed, and none is passed. The moved docstring states that both directories
  may be root-relative, as the board passes them, or absolute, as the check does.
- **The incumbent.** `kanban/board.py` `_rebased` is the one rebase-by-resolution in the package
  (`git grep -n "never_rebased(" -- devpro` returns it beside the dicer's `Linker` methods, whose
  rebase runs against a dice's `Tree`). `doccheck/` cannot import `kanban/`, which imports it
  (ARCHITECTURE, Repo Layout, the package's module dependencies), so the function moves to
  `dicing/`, which both import.
- **Reference search:**
  - `git grep -n "_rebased\b\|_rebased(" -- devpro tests` returns `devpro/kanban/board.py:269,320,614`
    for this function. Its other hits are `devpro/dicing/split.py:57` `_rebased`, a different
    function of the same name (heading levels), with its callers `dicedoc.py:37,346`,
    `reassemble.py:11,69` and `tests/dicing/test_reassemble.py:6,53`, which are untouched.
  - `git grep -n "_pair_state\|_normalized" -- devpro tests` returns `devpro/doccheck/plancheck.py`
    alone (:195, :215, :222-224, :290, :299).

Tests pinning it:

- The check-design data cases under `tests/dicing/data/check-design-*`, through
  `tests/dicing/test_dicer.py`. None carries a link in a passage, so they stand.
- `tests/dicing/test_board.py`, for the board's moves, whose rebase this package relocates
  unchanged.

Tests added:

- A data case `check-design-deltas-landed-rebased`, `check-design --deltas-applied design.md`:
  - `design.md` at the case's root, one entry targeting `sub/dir/leaf.md`, whose becomes carries
    `[Other](other.md#x)`;
  - `sub/dir/leaf.md` holding that becomes applied with the link rebased to a form that is not the
    shortest, `[Other](../../sub/../other.md#x)`, which names the same file. A string-level rebase
    of the becomes (`../../other.md#x`) would still miss it;
  - `other.md`;
  - expected exit 0, the pair `landed`.

  The defect it fails on: HEAD reads the pair `drifted` and exits 1. Run the case before the edit
  to show it.
- A data case `check-design-landed-rebased-plain`, the same tree under plain `check-design`, expected
  exit 0. The defect: HEAD reports `from not found`.

Done-line: `just test devpro` (about 120s; runs `tests/dicing/`); `just test kanban` (about 58s;
runs `tests/dicing/test_board.py`); `just lint` (2.3s); `just dev-check-design` (exit 0, under 1s);
`just dev-check-design-deltas-applied` (`landed: 12, drifted: 0`, under 1s); `just check-links`
(under 1s).
