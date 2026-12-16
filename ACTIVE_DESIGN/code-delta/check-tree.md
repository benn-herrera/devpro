# [check-tree](../../PROJECT_DOCS/SPEC/dicing-and-checks/check-tree.md)

Refactor, in `devpro/dicing/treecheck.py`. The leaf's problem table, messages and summary stay true.

- **Each document's real path is computed once.** `check_tree` builds one map from each document under
  the root to its real path at its top, and every `os.path.realpath` of a document — `f`, `entry` and
  `own_head` — reads that map, in the parent-and-link loop and the orphan loop alike. `real`, the
  inverse map from real path to document, is built from it. The real paths of directories —
  `directory`, the parent's directory, `root` — are not documents and stay as they are.
- **The reachability walk is a named function.** The breadth-first walk (`seen`, `queue`) takes
  `links`, the entry point and `real`, and returns the real paths reachable from the entry point;
  `check_tree` calls it and reports every document not in the result.

The parent-and-link loop stays a validator, one check per row of the leaf's problem table. Problems
are reported in today's order: every parent-and-link problem in file order, then every reachability
problem in file order. `check_tree`'s signature, its `(documents checked, problems)` result,
`check_trees`, and the parent test — a parent whose directory is the root or below it; the
`startswith(root_real)` test refuses the head of the directory above the root — are unchanged.

