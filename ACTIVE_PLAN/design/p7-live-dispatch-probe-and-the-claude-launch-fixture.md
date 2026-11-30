# P7 Live-dispatch probe and the claude launch fixture

Lifetime: persistent — the committed deliverable is the fixture and its test in `tests/profiler/`;
the probe's dispatches and observations are scratch under `.devpro-temp/`.

Scope: `tests/profiler/claude-launch-fixture.json` and `tests/profiler/test_claude_dispatch_note.py`
(new); a live background dispatch made from the taking session; scratch under `.devpro-temp/`.

Facts it acts on:

- Precondition: P6b landed and `just agents` re-run after it, so the installed
  `.claude/skills/devpro/hooks/hooks.json` runs `"${CLAUDE_PLUGIN_ROOT}/tools/devpro.sh" profiler
  capture claude` and `.devpro-temp/.profiler-claude/` holds the taking session's records. Before
  that the hook names a wrapper the install does not write, and the probe has no record to read.
- The design's claude mechanism is conditional on the observed hook surface: the launch
  `PostToolUse` of a background `Agent` call carrying the brief and the child's `agentId`. The
  capture's existing dependence on `agentId` is `devpro/profiler/capture.py:327`:
  `child_id = response.get("agentId") if is_parent else None`; the claude hook runs the capture
  through the installation's wrapper (`devpro/profiler/capture.py:4`).
- The probe: dispatch one background subagent whose brief opens with the header line the
  plan-status-form entry defines (`devpro-dispatch: P7`), then read the claude store's records for
  that launch. The claude note write is not implemented yet — the probe observes the record, never
  the note.

The probe's report, either way the observation goes, records: the field names the launch record
carries, and whether the brief's text and the child's identifier are present among them. Where the
observation contradicts the design's account — no brief in the launch payload, or no `agentId` —
that recorded finding is the report's content and P8 does not run against a surface the probe
contradicted.

Tests: the committed fixture pins the observed launch shape; the test fails when the capture's
claude path reads that shape wrongly — the defect P8's write would otherwise commit against an
assumed shape.

Done-line: `just test profiler` passes (exit 0), with
`tests/profiler/test_claude_dispatch_note.py` — the fixture-pinned shape test — among the run; the
fixture `tests/profiler/claude-launch-fixture.json` is in the closing commit.

