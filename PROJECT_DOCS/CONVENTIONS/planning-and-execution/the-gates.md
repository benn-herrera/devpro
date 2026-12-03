# The gates

```
checkpoint gate: `just test`, then `just lint`, then `just sweep-python` (A checkpoint includes the sweep)
step-down application: the dispatch's `model` parameter
periodic review interval: 8
```

The landing rule, a process discipline no target checks: a plan is landed only when the gates have
been run over its last landing commit, not over each package's own. The observation it names is the
gates' own output from that commit, the log each run leaves under `.devpro-temp/<job>-<target>.log`;
no tracked file records the run.

The periodic review waits for the trigger the `development` skill's *Periodic review* states: the
periodic review interval's count of plans landed, and the user's judgment that the project holds a
coherent set of functionality. This leaf carries the why, not a second statement: a full project
review makes sense only when the project holds a coherent set of functionality — no incomplete
work split across multiple plans, no undone pieces dangling from a landed plan — because the
review's purpose is high-level signal, and a project mid-flight distracts it with undone work
that is not signal. The count below says when the review is *due*; this says when its result is
worth anything.

`just test-changed` is a target a package's done-line may name; it runs the same full run as
`just test`.

`check-wheel` compares the wheel's package data with `git ls-files --cached --others --exclude-standard`
(`devtools/scripts/check-wheel.sh:48`, the `in_tree` assignment), so a package-data deletion cannot pass
`check-wheel` before it is staged — a tree whose package-data change is unstaged fails it, with the
deletion on the index still expected and absent from the wheel.
