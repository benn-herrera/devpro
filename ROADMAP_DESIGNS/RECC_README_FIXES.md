# Recommended README fixes

The README is user-facing, not agent-facing, and is not part of the project document set. These
items are lower priority than findings in the agent-facing process. They are kept here so they are
not lost.

Snapshot of devpro 0.18.0. Line numbers are for that snapshot; the quotes are the stable anchor.

Fixed against 0.18.1 (commit 59532a06): C7, C10, R3, R4. C7's README text now states what the
fan-out detector reads (`prompt-engineer`, records up to the first dispatch), which is not the
skill's post-plan review; C10 states "the install runs there, but nothing it writes is tested
there"; R3's pins are dropped; R4's figure carries "As of November 2026". The four sections below
are their record.

## Contradictions

**C7. "Post-plan review" means something different here than in the skill**
- README.md:181–183: a session is marked unreviewed when it "dispatched agents which ran without
  dispatching the post-plan review first".
- In the development skill (SKILL.md:390–391), the post-plan review is the plan's closing package,
  after the work.
- "First" suggests a review before dispatch. Either the README means a different review (for
  example, the pre-dispatch prompt-engineer review), or the flag means something other than what
  it says.

**C10. Windows: unsupported, yet not refused**
- README.md:46: "Native Windows is unsupported; no install refuses it."
- As written, it reads as self-contradicting. If the intended meaning is "nothing stops you, but it
  isn't supported," the sentence does not say so.

## Rot

**R3.** README.md:143–145. "kbase 0.11.1 or later", "pandoc 3.12": another project's version pins.
The same sentence already defers to kbase's own requirements.

**R4.** README.md:41–42. "in a little over a month … in just over 16K lines of runtime code": a
dated figure for another project, stated without a date. It goes false as that project grows. The
evidence is good; the figure needs an "as of", or should be dropped in favor of pointing at the
history.

## Archived history

Status: decided — the user took the recommendation (H1 and H3 removed in commit ea3b0e61; H2 and
H4 stay). H1's general rule — no install edits a line it did not write — survives in the README;
H3's rename print, never-merged sentence and the user's merge/delete choice survive, and the
collision case now reads "the install leaves it", which is what the installer reports. A
release-notes home still does not exist; revisit if one is introduced.

**H1.** README.md:99–102. The docdicer tools package's include line "an earlier release wrote …
retired with the absorbed dicing verbs".

**H2.** README.md:222–226. "A project installed by 0.17.x upgrades in one run …", including the
dicing snippets' "retired home".

**H3.** README.md:233–238. The profiler stores' former names `claude-profiler/` and
`opencode-profiler/`, and the rename.

**H4.** README.md:240–244. The Mage `~/Mage/Skills/kbase/` directory "an install from before the
kbase component wrote".

**Open question for H1–H4:** are migration instructions for existing installs archived history to
remove, or content that belongs somewhere else, such as release notes or the install's own output?
H2 and H4 serve existing installs, not new readers.
