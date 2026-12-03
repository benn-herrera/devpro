"""development: the skill that carries one development process for the main session — design,
planning, dispatch, acceptance, checkpoints and post-plan review — and the references that start a
project on it, bind its terms, adopt it into a project with process of its own, keep its project
documents and run a release.

`skill.py` holds the `SKILL.md` body and the terms; each other module holds one supporting file's body.
"""

from devpro.definition import Definition, SkillFile
from devpro.vocabulary import Kind

from .adopting import ADOPTING_BODY
from .design import DESIGN_BODY
from .intermittent_drives import INTERMITTENT_DRIVES_BODY
from .new_project import NEW_PROJECT_BODY
from .periodic_review import PERIODIC_REVIEW_BODY
from .post_plan_review import POST_PLAN_REVIEW_BODY
from .project_documents import PROJECT_DOCUMENTS_BODY
from .project_setup import PROJECT_SETUP_BODY
from .release import RELEASE_BODY
from .skill import SKILL_BODY

DEFINITIONS = (
    Definition(
        name="development",
        kind=Kind.SKILL,
        description=(
            "Production-grade development process for agentic work under human ownership: starting, "
            "designing, planning, executing, delivering."
        ),
        body=SKILL_BODY,
        files=(
            SkillFile(path="references/new-project.md", body=NEW_PROJECT_BODY),
            SkillFile(path="references/project-documents.md", body=PROJECT_DOCUMENTS_BODY),
            SkillFile(path="references/project-setup.md", body=PROJECT_SETUP_BODY),
            SkillFile(path="references/adopting.md", body=ADOPTING_BODY),
            SkillFile(path="references/release.md", body=RELEASE_BODY),
            SkillFile(path="references/design.md", body=DESIGN_BODY),
            SkillFile(path="references/intermittent-drives.md", body=INTERMITTENT_DRIVES_BODY),
            SkillFile(path="references/periodic-review.md", body=PERIODIC_REVIEW_BODY),
            SkillFile(path="references/post-plan-review.md", body=POST_PLAN_REVIEW_BODY),
        ),
    ),
)
