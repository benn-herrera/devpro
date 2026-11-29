# Concision review: .claude/skills/devpro/skills/development/SKILL.md

File: 521 lines (wc -l). Cap: 500. Line numbers are the rendered file's.

## C1: stray blank lines inside the Plans list (5 lines)
- Location: ## Plans, lines 181, 186, 192, 196, 200
- Current text: five empty lines between bullets of one list
- Proposed text: delete all five
- Lines saved: 5
- Information check: whitespace only. The other sections' lists have no blank lines between bullets.

## C2: the "main session drafts only when asked" clause appears three times (~4 lines)
- Location: ## Plans 137-138; ## Post-plan review 422-424; ## Periodic review 483-484
- Current text:
  - Plans: "The main session drafts a plan itself only when the user asks the session itself to, and a request for the plan is not that ask."
  - Post-plan: "The main session drafts the items itself only when the user asks the session itself to, and a request for the plan is not that ask."
  - Periodic: "that drafting is the devpro:architect definition's to write — the main session drafts it only when the user asks the session itself to, and a request for the plan is not that ask — and the drafted items take the"
- Proposed text:
  - Plans: "The main session drafts a plan, or a burndown section's items, itself only when the user asks the session itself to, and a request for the plan is not that ask."
  - Post-plan: delete the sentence.
  - Periodic: "that drafting is the devpro:architect definition's to write (*Plans*), and the drafted items take the"
- Lines saved: ~4
- Information check: the review's plan is a plan, so the Plans sentence covers it. Burndown items are named there explicitly so that site stays covered. Design drafting is not added, because L86 is a weaker rule.

## C3: the step-down default lives in a separate paragraph pointed to from the table (~4 lines)
- Location: ## Terms, line 44 and lines 50-53
- Current text: row "| step-down model | the pair the sentence after this table names; — where none follows | the model a mechanical dispatch runs on |" and the paragraph "Where CONVENTIONS.md binds no step-down model, it is `stem-mechanical=sonnet, comm-mechanical=haiku` — both ... line names." followed by a blank line
- Proposed text: row "| step-down model | `stem-mechanical=sonnet, comm-mechanical=haiku`: a dispatch runs on the side its agent's `category=` line names | the model a mechanical dispatch runs on |". Delete lines 50-53.
- Lines saved: 4
- Information check: the default value and the side-selection rule both move into the cell. "Both disciplines' mechanical members" adds nothing to the value itself. If the source renders this sentence only for some families, the cell takes the same condition and renders "—" when it is absent.

## C4: the Status table's single writer is stated three times in Dispatch (~2-3 lines)
- Location: ## Dispatch 321-327 and 332-335
- Current text: "The writer is the dispatching session, whose row it is. No dispatched agent edits a plan's Status table — not on a package's dispatch, not in a revision, not in a review; the dispatching session writes every row." ... and "- Every brief carries the reminder: the plan's Status table belongs to the dispatching session exclusively — the agent never edits it, whatever its dispatch does to the tree. *Purpose:* the next row ... one seat's claim."
- Proposed text: in the first bullet, delete the two sentences "The writer is ... writes every row." so it ends "...never inferred. *Purpose:* the board is read mid-run ... after the fact." Replace the brief-reminder bullet with: "- The dispatching session writes every row of a plan's Status table; no dispatched agent edits it, not on a package's dispatch, a revision or a review, whatever its dispatch does to the tree, and every brief says so. *Purpose:* the next row the dispatching session writes would silently revert an agent's edit, so the board's every cell must be one seat's claim."
- Lines saved: ~3
- Information check: the writer, the prohibition with its three cases, the brief obligation and both purposes all survive. The bullet order is unchanged.

## C5: Plans says it twice that a plan carries no decision history (~2 lines)
- Location: ## Plans 155-158 against ## Dispatch 348-353
- Current text (Plans): "A plan or design carries outcomes, their consequences and the principles still steering open choices, never decision history."
- Current text (Dispatch): "...out of briefs, plan dispatch sections and table cells."
- Proposed text: delete the Plans sentence, keeping "One active plan: ... status." and its Purpose. In Dispatch, write "...out of briefs, plans, designs and table cells."
- Lines saved: ~2
- Information check: Dispatch keeps the fuller statement of the rule (outcome, consequence, steering principle, the quotation test). The wider list of where history is excluded keeps the plan-wide and design-wide reach the Plans sentence had.

## C6: the periodic review's findings rule is split over two bullets (~2 lines)
- Location: ## Periodic review 506-512
- Current text: "- Its members' findings are its post-plan review, written to the review document, and are fixed in its burndown items, outside any release's hardening. *Purpose:* cleanup has a home that is not a release." and "- The findings take one ID per defect as they are written to the review document: one entry per defect, naming every seat that reported it. The burndown section's items cite that ID and group the findings by root cause, several findings to one item. *Purpose:* ..."
- Proposed text: "- Its members' findings are its post-plan review, written to the review document with one ID and one entry per defect, naming every seat that reported it, and fixed in its burndown items, outside any release's hardening; the items cite those IDs, grouped by root cause. *Purpose:* cleanup has a home that is not a release; a defect every seat can see is still one defect, and one cause is fixed once."
- Lines saved: ~2
- Information check: "several findings to one item" is what grouping by root cause already means. Both purposes are kept.

## C7: the post-plan placeholder bullet restates the item shape (~2 lines)
- Location: ## Post-plan review 441-445
- Current text: "...once the post-plan review lands.\" The drafted items are packages under the section, each with its own heading and row; that placeholder body is removed, and the section's opening carries a sentence naming the review document it was drafted from."
- Proposed text: "- Until the review lands, the drafting ticket's body holds only: \"Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.\" Drafting the items removes that body, and the section's opening names the review document they were drafted from."
- Lines saved: 2
- Information check: lines 419-421 already state "packages under the section ... each with its own ID, status-table row". A package's heading comes from Plan status line 216.

## C8: the docdicer pointer and the diced-document target are repeated at every check (~2 lines)
- Location: ## Design 106-107; ## Plans 183; ## Plan status 247-248; ## Roadmap tickets 264-265
- Current text: "(on its `entry-point.md` where it is diced; the `devpro:docdicer` skill)" twice, "(the `devpro:docdicer` skill)" and "(the\n`devpro:docdicer` skill)"
- Proposed text: add one Fixed-terms row "| dicing verbs | `dice`, `undice`, `check-design`, `check-plan`, `check-roadmap` | the `devpro:docdicer` skill's verbs; run on a diced document, a check runs on its `entry-point.md` |" and delete the four parentheticals.
- Lines saved: ~2 net (one row added, about three wrapped lines saved)
- Information check: the skill and the entry-point target both survive once, at the level every check site reads. Line 115's `check-design --deltas-applied` is covered as well.

## C9: narrowly wrapped bullets (~3 lines)
- Location: ## Plan status 236-245; ## Dispatchability 294-298
- Current text: bullets wrapped at about 80 columns, where the rest of the file wraps at 100
- Proposed text: the same words, rewrapped to 100 columns
- Lines saved: ~3
- Information check: whitespace only. If the narrow wrap comes from the source constant, fix it there.

## C10: the periodic trigger states its conjunction three times (~2 lines)
- Location: ## Periodic review 457-462
- Current text: "...a coherent set of functionality — where a project carries incomplete work split across plans, the interval's being met is not enough. Other plans may be made active until both hold.\n  It looks past single changes, at what has accumulated across them."
- Proposed text: "...a coherent set of functionality. Other plans may be made active until both hold."
- Lines saved: ~2
- Information check: "two conditions are met together" already says the interval alone is not enough. "It looks past single changes" repeats the Purpose's "drift that no single change caused ... accumulated", and line 477 ("work accumulated across several landed plans").

## C11: the Terms section opens with throat-clearing (2 lines)
- Location: ## Terms 23-24
- Current text: "The rules use these terms." plus the blank line after it
- Proposed text: delete
- Lines saved: 2
- Information check: the heading says the same thing.

## C12: the concurrent-dispatches cap is defined in both Terms and Dispatch (~1-2 lines)
- Location: ## Terms 48; ## Dispatch 315-320
- Current text (Terms): "the agents that may run at once, each instance of the same agent counted separately; a dispatch that would exceed it waits for a go naming the count"
- Current text (Dispatch): "A dispatch that would raise the count of concurrent dispatches past the cap — 4, or the number CONVENTIONS.md binds it to — waits for a go naming the count. The cap counts every agent running at once, whatever its model, each instance of the same agent separately, and it governs within an approved plan..."
- Proposed text: Terms cell "the agents that may run at once". Dispatch: "A dispatch that would raise the count past the concurrent dispatches cap waits for a go naming the count. The cap counts every agent running at once, whatever its model, each instance of the same agent separately, and it governs within an approved plan..."
- Lines saved: ~1-2
- Information check: the Terms table already carries the default and the binding. Dispatch keeps the full rule, including the parts Terms lacked ("whatever its model", "within an approved plan").

## C13: the periodic drafted items restate Dispatchability (~1 line)
- Location: ## Periodic review 485-486
- Current text: "and the drafted items take the `devpro:prompt-engineer` usability review and the revision any plan's packages take to become dispatchable."
- Proposed text: "and the drafted items become dispatchable as any plan's packages do (*Dispatchability*)."
- Lines saved: ~1
- Information check: Dispatchability line 292 names the same review-then-revision condition.

## C14: the plan-count target carries a padded description (~1 line)
- Location: ## Periodic review 466-468
- Current text: "the `plan-count` runner target — the target the consuming project provides in its own runner, a Makefile project naming it there — prints:"
- Proposed text: "the `plan-count` runner target, which the consuming project provides in its own runner, prints:"
- Lines saved: ~1
- Information check: the Makefile aside is one instance of "its own runner".

## C15: the run-order note restates the general note rule (~1 line)
- Location: ## Plan status 225-227 against 242-245
- Current text: "Run order neither makes a package dispatchable nor withholds the state, and a waiting package carries no note for the wait — the wait is a fact of run order, not a condition that makes the row what it is."
- Proposed text: "Run order neither makes a package dispatchable nor withholds the state, and a wait for run order is not a note's condition."
- Lines saved: ~1
- Information check: lines 242-245 ("A note states the condition that makes a row what it is") already carry the reason.

## C16: Design restates the periodic-review exception that Periodic review owns (~1 line)
- Location: ## Design 83-84 against ## Periodic review 477-480
- Current text (Design): "going straight to the plan is a skip (*Skipping a step*), but a periodic review's plan is no skip: it has no design before it."
- Proposed text (Design): "going straight to the plan is a skip (*Skipping a step*) except for a review over accumulated work (*Periodic review*)." In Periodic line 479, after "so it goes straight to a plan", add ", which is no skip".
- Lines saved: ~1
- Information check: one site now states the exception and its reason. The user-directed accumulated review that line 477 covers now reads as no skip too, which the Design wording left implicit.

## C17 (borderline): tool semantics restated at the delta-application check (~2 lines)
- Location: ## Design 115-119
- Current text: "which confirms each pair's `**Becomes:**` block occurs in its target with each run of whitespace read as one space, and its `**As it stands:**` block is gone where the `**Becomes:**` text does not contain it; the application is done when that run reports every pair landed."
- Proposed text: "and the application is done when that run reports every pair landed."
- Lines saved: ~2
- Information check: the agent acts only on "done when every pair is reported landed", and the matching semantics are the tool's. Drop this edit if the whitespace tolerance is meant to license reflowing during application.

## C18: the verification Purpose restates its own rule (~1 line, tokens)
- Location: ## Dispatch 341-343
- Current text: "*Purpose:* verification cost that exceeds the edit's risk is waste, and an hour of suites behind thirty seconds of edits is the failure mode this rule exists to stop — the numbers make the aggregation visible before it happens, which \"don't over-verify\" never does."
- Proposed text: "*Purpose:* verification cost that exceeds the edit's risk is waste; an hour of suites behind thirty seconds of edits is the failure this stops, and the numbers show it before it happens, which \"don't over-verify\" never does."
- Lines saved: ~1
- Information check: the reason (models are time-blind) stays in the rule at line 340. Only the wording is tightened.

## C19: the Retire bold lead and its next sentence say the same thing (0 lines, ~30 tokens)
- Location: ## Plans 159 (one unwrapped physical line)
- Current text: "**Retire a mechanism only after its replacement has done the job.** When a job moves from an existing mechanism to a new one, the new one must demonstrably do that job while the old one is still in place, and only then is the old one removed. A pure removal..."
- Proposed text: "**Retire a mechanism only after its replacement has done the job while the old one is still in place.** A pure removal..." Also wrap the line to 100 columns like the rest of the file.
- Lines saved: 0 (it adds about 2 once wrapped, so count it against the total)
- Information check: "demonstrably" is carried by the done-line run that the same bullet requires.

## Totals
- Current: 521 lines (wc -l)
- Estimated savings: about 38 lines without C17, about 40 with it, minus about 2 if C19 also wraps line 159. Expected result: about 482-485 lines, under the 500 cap.

## Substantive issues (not concision, listed separately)
- S1: Contradiction with this repo's AGENTS.md. Dispatch lines 354-357 have a brief "set a reasonable, polite default" where an API publishes no guidelines. AGENTS.md says a network-code dispatch without usage guidelines "is a blocking event: a dispatcher does not send it".
- S2: Periodic line 468 says `plan-count` prints "the commits landed since the last periodic review". The interval counts landed plans, so this reads as every commit. It should say "the plans landed".
- S3: Periodic line 473: "Its members" introduces a list of one (the full review of the project documents). Either a member is missing or the wording is plural by mistake.
- S4: Dispatchability lines 292-298: the item before "One commit closes it" ends with "." inside a "dispatchable only when:" list. The last item is not phrased as a condition and ends the list in a different register.
- S5: Dispatch lines 322-323: "dispatch note", "the capture's record" and "the identifier" are defined nowhere in this file (Clarity).
- S6: The Plans Purpose at lines 138-140 says the architect is "the seat that also reviews and revises it". Lines 201 and 292 give the review to `devpro:prompt-engineer`, so the architect revises and does not review.
- S7: The Terms row at line 44 renders a render-time condition to the reader ("; — where none follows"). C3 removes it. If it stays, it is a reference to text that may be absent.
- S8: Design line 86 sends only a design "the session dispatches an agent to draw up" to the architect. Plans line 135 makes the plan's first draft always the architect's. If the asymmetry is intended, nothing states it.
