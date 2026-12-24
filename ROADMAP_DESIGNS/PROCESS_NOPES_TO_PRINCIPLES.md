# Principle candidates

Clusters of narrow rules ("piles of nopes") that might be fenced by one principle. *A list to
consider, not a burn-down list.* Each candidate is a hypothesis for the profiler to settle by
before/after comparison. None of them is a claim that the principle will hold.

Line numbers are against the 0.18.0 rendered claude target. "Coder definitions" means the text
shared by the coder seats; `generalist-coder.md` is cited.

## How a fence is built so it has a chance of holding

These are general prompting practice. They have not been measured on the 125B tier.

1. **The principle is a test applied to something visible at the moment of action.** That can be
   the diff, the sentence being written, the status row or the acting message. A principle that asks
   the model to judge its own intent ("only where needed") is where the lawyering happens, because
   the model grades its own case. A test on an artifact is harder to argue with.
2. **Demote the rules; don't delete them.** Put the principle at the head. Recast two or three of
   the existing rules as marked tells ("e.g.", "tells:"), plus one near-miss that the principle does
   *not* cover. Retiring the remaining rules is a separate, later step, taken only where the
   profiler shows the principle carrying them. Doing it in two steps means the battle scars stay in
   place until there is evidence they can go.
3. **Keep the loophole-closers explicit.** A list of what does *not* count, written because a
   model argued that it did, is a true guard. It stays under the principle.
4. **Give the suppressed impulse a sanctioned outlet.** A rule that only says no invites argument.
   A rule that says "put it here instead" needs less. The coder's **Seen and not acted on** and
   **Contract gaps** slots already do this.
5. **Expect less adherence where the principle cuts against a strong default**, such as
   helpfulness, finishing the task, or doing more. Keep more tells there.
6. **The house already has this shape.**
   - "Put machine guarantees on machines" (generalist-coder.md:32): a principle, tells by kind, the
     action, and the outlet (a Blocker naming the tool).
   - The escalation **PRINCIPLE** (AGENTS.md:16–29) and the coder *Testing* paragraph are built
     the same way.
   - Whether those sections hold better than the piles do is the evidence base for everything
     below. Check the profiler and burndown data on them before converting anything.

## PC1. Durable text states the present

The strongest candidate. One principle written about six times, each narrowed to a single case
(sweep sign: "restates a principle already written elsewhere").

- **Rules in the cluster:**
  - AGENTS.md:93–96: a problem recorded for later states the fact. Line counts, layout, how it
    was found and the fix in mind all rot.
  - AGENTS.md:114–118: comments and docstrings cite no decision, review ID or document.
  - SKILL.md:88–89: a design's intent carries "no history or rationale".
  - SKILL.md:151–154: a plan or design carries "never decision history".
  - SKILL.md:233–236: a status note states the condition, "never the commit expected to set it".
  - SKILL.md:326–331: decision history stays out of briefs, plan sections and table cells.
  - prompt-engineer.md:134–136: no explanation of why a rule exists (see K1 in CONSIDER.md).
- **Draft:**
  > **Text a later reader acts on states what is true now and what to do.** How it got that way
  > (who decided, when, which options lost, how it was found, what you expect to happen next) is
  > history, and it lives where it is dated: the commit, the report, the review document. The test,
  > sentence by sentence: would it still be true, and still matter, to a reader who never saw this
  > session? Tells: a comment citing the review that prompted it; a status note naming the commit
  > that will land it; a recorded problem carrying the line count you saw. Not history: a quotation
  > that states the requirement, or a principle that still steers an open choice.
- **True guards to keep:**
  - The quotation near-miss (SKILL.md:329–330): a quote stating the requirement is direction, and
    one recording who authorized it is history.
  - The forecast tell. "What you expect to happen next" is not obviously history, so it needs
    naming.
- **Adherence note:**
  - The test is local: one sentence, checked against a reader the model can imagine.
  - Weak spot: the model can call its own rationale "a principle that still steers". K1's one-way
    rule would close that.
- **Signal:** burndown and periodic-review findings of this class, before and after. Part of the
  test (dates, hashes, review IDs, "previously") is greppable. That part could be a check.

## PC2. Reach no further than what you own

- **Rules in the cluster:**
  - AGENTS.md:51–55: no git command that rewrites the working tree.
  - SKILL.md:336–342: serial builds; commit only your own paths.
  - generalist-coder.md:49–50: *Minimal*.
  - generalist-coder.md:129–137: declare scope, stop on conflict, additive over invasive, no
    global-state commands, read a gate against your own scope, scope expansion, no scope creep.
  - generalist-coder.md:141–147: *What NOT to Do*.
- **Draft:**
  > **Change only what your task owns, by any route; everything else is reported.** An edit, a
  > command, a commit and an install are all changes, and other agents may be working in this tree
  > right now, invisibly to you. What you find outside your declared files (a bug, a failing gate,
  > a stale document, an improvement) goes under **Seen and not acted on**. If the task cannot
  > finish without it, you stop and report. Tells: `git stash`, which reaches every file; a
  > dependency install; a docstring added to a function you did not change.
- **True guards to keep:**
  - The enumerated git commands. A model does not read `restore` or `checkout` as "changing other
    agents' files".
  - "Never read [a gate failure outside scope] as evidence that your own change must grow". This
    closes the commonest argument for crossing the line.
  - Committing only your own paths. Committing the whole index is the default habit.
- **Adherence note:**
  - This cuts against helpfulness (fence rule 5), so keep the most tells here.
  - The outlet already exists. Naming it inside the principle is the main change.
  - The main session declares no files, so the session version of the rule is the git and index
    half only.
- **Signal:** **Behavior deltas** and work beyond scope found in acceptance audits
  (SKILL.md:352–356).

## PC3. Acting on the user's words

This was K3 in CONSIDER.md and is moved here. It interacts with MB14's provisional rewording of
AGENTS.md:150–153.

- **Rules in the cluster** (AGENTS.md:137–161):
  - quote before acting;
  - a question makes the turn read-only;
  - an authorized change carries its bookkeeping;
  - working documents need no quote;
  - state the quote in the acting message;
  - a one-off instruction is not a standing rule;
  - plan approval covers the plan's packages.
- **Draft:**
  > **The user's words are the only permission for changing the product, and they permit exactly
  > the act they name.** Your own working surface (plan, handoff, status file) needs none, so long
  > as it stays true to what was approved. The test: can you quote the words, and do they name
  > *this* act?
- **True guards to keep:**
  - The not-authorization list (L143–144).
  - "A 'yes' authorizes what the question it answers proposed, nothing adjacent".
  - Stating the quote in the acting message. It makes the test visible (fence rule 1), and it is
    probably the main reason the cluster holds at all.
- **Adherence note:**
  - Most of the cluster is already guards. The gain is mainly to put the principle sentence first
    and fold in the bookkeeping, working-surface and one-off rules.
  - Expect a small change in token count and behavior. That makes this a low-risk first
    experiment.
- **Signal:** edits or dispatches in profiler traces that no quoted authorization precedes.

## PC4. Where a tool gives the answer, the answer is the tool's

- **Rules in the cluster:**
  - AGENTS.md:57–65 and generalist-coder.md:86: use runner targets, never the naked toolchain.
    This is one rule in two homes.
  - generalist-coder.md:90: "the target is the memory".
  - SKILL.md:56–60: grep for a binding; "never substitute a plausible value".
  - SKILL.md:443–448: the plan count is "a machine's answer rather than a number remembered".
  - SKILL.md:313–317: the dispatch identifier is "never inferred".
  - SKILL.md:264–267: each fact carries the command and its answer.
  - SKILL.md:104–107, 238–242, 255–256: run `check-design`, `check-plan` and `check-roadmap`.
  - generalist-coder.md:45: never pipe a recipe, because the exit status is the verdict.
- **Draft:**
  > **Where a runner target, check or command can give a value, a count or a verdict, take it from
  > the run.** Never recall it, infer it or judge it. Where the tool is missing, report the gap;
  > never fill it with a plausible value. Tells: running the test binary instead of the target; a
  > binding assumed instead of grepped; a pass read from a piped tail.
- **True guards to keep:** the *triggers*, such as "after each edit to a plan, run `check-plan`".
  The principle says whose answer counts. It does not tell the model when a tool exists or when
  to ask it.
- **Adherence note:**
  - This matches the draft → check → revise loop the tooling is built for, and the model's own
    pull toward confirmation, so it should hold well.
  - The gain is less in behavior than in removing the per-site restatements and their *Purpose*
    lines.
- **Signal:** naked toolchain invocations, and values used that no tool produced, in traces.

## PC5. The status table says what is true when it is read

- **Rules in the cluster:**
  - SKILL.md:188–190: set `dispatchable` in the turn the plan is offered.
  - SKILL.md:214–218: set the state in the turn its last condition holds; a waiting package
    carries no note.
  - SKILL.md:227–232: a row goes in the same commit as its work; a correction goes in the commit
    right after.
  - SKILL.md:233–236: no forecast notes. This is PC1's tell.
  - SKILL.md:289–290: a correcting commit is not a second closing commit.
  - SKILL.md:313–317: the session writes the dispatch note at return.
- **Draft:**
  > **A row states the package's place as it is at the moment the row is read, and you set it in the
  > turn that place changes.** A row says nothing about the past or the future.
- **True guards to keep:**
  - Who writes the row: the dispatching session, never the child.
  - The correction-commit exception, which closes a one-commit-close argument.
- **Adherence note:**
  - `check-plan` carries the form. The timing rules are what the principle would replace.
  - The timing rules look like the output of observed failures. Tier 3 may need them as written,
    and that is a candidate for an overlay.
  - Lower confidence than PC1–PC4.

## PC6. Stop-and-report triggers *(probably not a conversion)*

- **The triggers, scattered across the coder definitions:**
  - an unvetted network API;
  - retiring a mechanism before its replacement works;
  - a machine guarantee with no tool behind it;
  - a commercial or copyleft dependency;
  - scope expansion;
  - halves that share a call graph;
  - a directive that collides with an invariant.
- **The shared thread:** proceeding would commit something that nobody gave you the authority to
  commit.
- **Assessment:**
  - Each trigger is a specific guard that a principle would not reliably catch.
  - They also sit beside AGENTS.md's principle against halting escalation, so a broader stop
    principle risks more halting.
  - The gain is consolidation into one list, under one sentence, rather than replacement.
  - K4 (CONSIDER.md), disproportionate effort as a stop, would join this list.

## Not candidates: environment hazards

These stay as rules. A principle cannot catch them, because the model cannot see the hazard from
where it sits. Several are rot candidates in their own right.

- the edit and write tools only, no `sed -i` (AGENTS.md:119–124);
  - 2026-12, devpro 0.22.0: the agents file no longer carries this rule.
- U+2028 (AGENTS.md:125–126, MB7);
- shell aliases (AGENTS.md:127–130);
- closed stdin and timeouts (generalist-coder.md:40);
- the commit attribution line, which is exact text.
