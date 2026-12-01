"""The development skill's `references/new-project.md` body."""

from devpro import clauses

from .skill import CHECKPOINT_GATE_TERM

NEW_PROJECT_BODY = f"""Take a project from nothing to working under this skill. Work through the steps in order: each
one's answer feeds the next.

1. **What it produces.** Establish with the user what the project's output is — a CLI, library,
   service, app, document set, paper, analysis.
2. **Whether it needs code.** Where it does, settle its language and platform: draw out the user's
   constraints — target platform, ecosystem, deployment, performance, their own familiarity — and
   the `{clauses.ref(name="architect")}` agent may propose from them. This skill recommends no language. *Purpose:* the
   choice follows the project's constraints, not a habit.
3. **What it is built from.** Propose a breakdown of the project into pieces — the standard ones,
   the few new ones, and the new effect where there is one — and have the user correct it.
   *Purpose:* the project documents start from what the project is most like.
4. **The project documents**, drafted from 1–3 as `references/project-documents.md` describes:
   THESIS.md by you with the user, from 3's breakdown; SPEC.md and ARCHITECTURE.md by
   `{clauses.ref(name="tech-writer")}` with the user; CONVENTIONS.md by you, from the choices made in 2. Where the project has code, `{clauses.ref(name="architect")}` produces its project skeleton, held
   to SPEC.md; ARCHITECTURE.md is drafted from that project skeleton's invariants, module skeleton
   and structural acceptance criteria. A behavioral acceptance criterion in the project skeleton (an
   outcome, not a mechanism) that SPEC.md does not already state is a SPEC.md gap raised with the
   user, not ARCHITECTURE.md content.
   `{clauses.ref(name="prompt-engineer")}` reviews
   each of the four drafts before the user accepts it, and authors and reviews their changes from
   then on; the user remains their owner. A project
   with no code may omit ARCHITECTURE.md, at the owner's choice. *Purpose:* each document is drafted
   by the agent whose discipline it needs.

   Dicing them is the `{clauses.optional_ref(name="docdicer")}` skill's.

5. **A runner**, if one is needed: `just` by default; `make` only where the project has targets that
   must rebuild only when their inputs are newer than their outputs. A project on an ecosystem's
   native task surface (npm scripts, cargo) still gets a justfile whose recipes call into it.
   Record the choice in CONVENTIONS.md, then settle the runner targets the {CHECKPOINT_GATE_TERM}
   will name. *Purpose:* the {CHECKPOINT_GATE_TERM} takes the form every done-line takes: runner
   targets.
6. Go to `references/project-setup.md` to bind the terms.

A project with no code has runner targets too: its done-lines and its {CHECKPOINT_GATE_TERM} may
name a link check, a delta check or a document build."""
