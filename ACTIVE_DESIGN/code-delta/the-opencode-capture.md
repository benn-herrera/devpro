# [The opencode capture](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md)

A fix: `devpro/harnesses/resources/opencode/profiler.ts` writes a `resume` record into a resumed
child's store and a `plan_target` field on its records, and carries the `isClose` comment with no
function under it, where the leaf, as this design's ARCHITECTURE delta leaves it, records a
follow-up as its own call and has nothing read a target
or a close off the records. Deleted: `resumed`, `RESUME` and `recordFinished`'s resume branch, the
`plan_target` record field, and the `isClose` comment. Tests: the `resume`, `ended` and
`discovered` staging in `tests/profiler/capture-scenario.ts` and the cases asserting them in
`tests/profiler/opencode-capture.test.ts`; `tests/profiler/test_stamp.py`'s `RESUME` literal case;
the fixtures under `tests/fixtures/profiler-records/` regenerated without `plan_target`, through
`just regenerate-profiler-fixtures`.

