# P1 Plain check-design passes a landed pair

Lifetime: shipped. Rating: expert.

Applies [check-design](../ACTIVE_DESIGN.md#check-design): all four pairs. After this package lands,
the deltas-applied run reports `landed: 4`.

Scope:

- `devpro/doccheck/plancheck.py`: `_design_report`'s plain branch and `check_design`'s docstring.
- `PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md`.
- `PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md`.
- A new data case under `tests/dicing/data/`.

Facts:

- The plain branch is `devpro/doccheck/plancheck.py:284-298` (`sed -n 284,298p`). It reports
  `_from_breach(pair)` wherever `_normalized(pair.source) not in _normalized(target)`. A pair passes
  when its from matches; when its from does not match, it now passes where its becomes matches. A
  removal (its from contains its becomes) needs no special case in plain mode: it passes while its
  from matches, and once the from is gone it passes where its becomes matches, which an empty
  becomes always does. The breach kind and its wording, `from not found`, are unchanged.
- The CONVENTIONS sentence this changes, quoted from the leaf:
  "`check-design` without the flag requires each pair's from-text still to match its target, so it
  reads a design before its application and never after; the applied state is `--deltas-applied`'s
  to report." The plan carries the CONVENTIONS edit. It becomes: "`check-design` without the flag
  requires each pair's from-text to match its target or, where it does not, its becomes-text: a
  landed pair passes, so it reads a design before and while its plan applies it; whether every pair
  has landed is `--deltas-applied`'s to report."
- The data cases run through `tests/dicing/test_dicer.py` (`_cases()` at :46 lists every directory
  under `tests/dicing/data/`). `for d in tests/dicing/data/check-design-*; do cat $d/args; done`
  shows plain mode in `check-design-becomes-without-block`, `-conforming-diced`,
  `-deltas-conforming`, `-deltas-reader-and-from`, `-deltas-target-unreadable`,
  `-multi-link-empty-title` and `-not-a-delta`. `-missing` is plain mode too, on a design that is
  not there, so it is unaffected. `-deltas-landed`, `-deltas-no-pairs` and `-deltas-states` run
  `--deltas-applied` and are unaffected.

Tests pinning it: those plain-mode cases. A case whose expected `exit` or stderr changes because a
non-matching from's becomes is present in its target is in scope to update, stating why.

Test added: a data case `check-design-landed-plain`, plain mode. It holds one pair already applied
to its target and one removal pair whose from is gone. Expected: exit 0, no stderr. The defect it
fails on: plain mode reports a landed pair as `from not found` and exits 1. That is HEAD's behavior,
shown by running the case before the edit.

Done-line: `just test devpro` (about 120s); `just lint` (2.3s);
`just dev-check-design-deltas-applied` (`landed: 4`, under 1s); `just check-links` (under 1s).

