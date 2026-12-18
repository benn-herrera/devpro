import pytest

from devpro.context import build_render
from devpro.definition import Definition
from devpro.errors import InputError
from devpro.render import agent_fields
from devpro.vocabulary import Kind, Tool


def test_restricted_tools_rendering_empty_is_refused() -> None:
    defn = Definition(
        name="probe",
        body="Probe body.",
        kind=Kind.AGENT,
        description="Probe agent.",
        tools=(Tool.LSP,),
        category="stem-expert",
    )
    ctx = build_render(harness="mage", components="", family="claude")
    with pytest.raises(InputError, match=r"'probe'.*'mage'"):
        agent_fields(defn, ctx)
