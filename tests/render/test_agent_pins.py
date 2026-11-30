"""The settings file's agent pins applied at the seat: the model line, the overlay, the step-down model,
the reachability check and the refusals."""

import pytest

from devpro.context import AgentPin, PinsSupply, Render, build_render
from devpro.definition import Definition
from devpro.definitions import discover
from devpro.errors import InputError
from devpro.families.claude import FAMILY as CLAUDE_FAMILY
from devpro.family import Family, Overlay
from devpro.harnesses.claude import HARNESS as CLAUDE
from devpro.render import agent_fields, filled_body
from devpro.vocabulary import ALL, Anchor, Kind
from tests.conftest import PLAIN

from .conftest import _OVERLAY, _STEP_DOWN_BODY, _TUNED

_SUPPLIER = "devpro settings file '/home/me/.config/devpro/devpro.toml', table '[claude.agent-pins]'"


def _pins(*pins: AgentPin) -> PinsSupply:
    return PinsSupply(pins=pins, supplier=_SUPPLIER)


def _agent(name: str) -> Definition:
    [found] = [defn for _, entries in discover() for defn in entries if defn.name == name]
    return found


def _probe(*, category: str, body: str) -> Definition:
    return Definition(name="probe", kind=Kind.AGENT, description="a probe", tools=ALL, category=category, body=body)


def _seated_render(family: Family, pin: AgentPin | None) -> Render:
    """A claude render of `family` whose pins, where `pin` is given, hold it for the probe agent."""
    return Render(
        harness=CLAUDE,
        plugin=PLAIN,
        family=family,
        category_map=dict(family.categories),
        agent_pins={} if pin is None else {"probe": pin},
    )


def test_a_primary_pin_is_the_pinned_agents_model_line_and_no_other_agents() -> None:
    """Fails on a render that ignores the seat's pins."""
    ctx = build_render(
        harness="claude",
        components="",
        family="claude",
        pins=_pins(AgentPin(glob="python-*", primary="haiku", step_down=None)),
    )
    assert agent_fields(_agent("python-coder"), ctx).model == "haiku"
    go_coder = _agent("go-coder")
    assert go_coder.category is not None
    assert agent_fields(go_coder, ctx).model == ctx.model(go_coder.category)


def test_the_last_entry_matching_an_agent_replaces_earlier_ones_whole() -> None:
    """Fails on a first-match read (`opus`) and on a per-slot merge (the first entry's `haiku` step-down)."""
    later = AgentPin(glob="*-coder", primary="sonnet", step_down=None)
    ctx = build_render(
        harness="claude",
        components="",
        family="claude",
        pins=_pins(AgentPin(glob="python-coder", primary="opus", step_down="haiku"), later),
    )
    assert ctx.agent_pins["python-coder"] == later
    assert agent_fields(_agent("python-coder"), ctx).model == "sonnet"


def test_a_family_overlay_reaches_the_pinned_member() -> None:
    """Fails on an overlay still keyed to the category-mapped member: stem-architect maps to `big`, whose
    overlay is the family-wide text, while the pin's `mid` has its own."""
    probe = _probe(category="stem-architect", body=_OVERLAY)
    assert filled_body(probe, _seated_render(_TUNED, None)) == "family-wide"
    pinned = _seated_render(_TUNED, AgentPin(glob="probe", primary="mid", step_down=None))
    assert filled_body(probe, pinned) == "for mid"


def test_a_step_down_pin_fills_the_step_down_model_and_leaves_the_primary_the_category_members() -> None:
    """Fails on a seat still reading the discipline's mechanical member."""
    probe = _probe(category="stem-architect", body=_STEP_DOWN_BODY)
    ctx = _seated_render(CLAUDE_FAMILY, AgentPin(glob="probe", primary=None, step_down="opus"))
    assert filled_body(probe, ctx) == "before\n\nDefault: `opus`, unless bound.\n\nafter"
    assert agent_fields(probe, ctx).model == ctx.model("stem-architect")


def test_an_inherit_pin_renders_the_harness_inherit_text() -> None:
    """Fails on a render that writes `inherit` as a model instead of the harness's inherit text: opencode
    renders `inherit` as no model at all, and a step-down pinned to `inherit` has nothing to step down to,
    so its paragraph drops."""
    ctx = build_render(
        harness="opencode",
        components="",
        family="claude",
        pins=_pins(AgentPin(glob="python-coder", primary="inherit", step_down=None)),
    )
    assert agent_fields(_agent("python-coder"), ctx).model == ""
    probe = _probe(category="stem-expert", body=_STEP_DOWN_BODY)
    stepped = _seated_render(CLAUDE_FAMILY, AgentPin(glob="probe", primary=None, step_down="inherit"))
    assert filled_body(probe, stepped) == "before\n\nafter"


def test_a_pin_on_an_agent_the_render_does_not_ship_leaves_it_untouched(monkeypatch: pytest.MonkeyPatch) -> None:
    """Fails on the read's pins applied wholesale: the agent's out-of-shape pin is neither carried nor
    refused by a render that does not ship it."""
    monkeypatch.setattr("devpro.components.COMPONENTS", {"kbase": frozenset({"kbase", "python-coder"})})
    pins = _pins(AgentPin(glob="python-coder", primary="gpt-4", step_down=None))
    ctx = build_render(harness="claude", components="", family="claude", pins=pins)
    assert ctx.agent_pins == {}
    with pytest.raises(InputError, match="model 'gpt-4' at agent 'python-coder'"):
        build_render(harness="claude", components="kbase", family="claude", pins=pins)


def test_a_pin_matching_no_agent_is_refused_naming_the_glob() -> None:
    """Fails on a render that accepts it, and on a refusal that does not name the likeliest cause."""
    with pytest.raises(InputError) as caught:
        build_render(
            harness="claude",
            components="",
            family="claude",
            pins=_pins(AgentPin(glob="nobody-*", primary="opus", step_down=None)),
        )
    assert f"{_SUPPLIER}: 'nobody-*' names no agent" in str(caught.value)
    assert "without the plugin's namespace" in str(caught.value)


@pytest.mark.parametrize(
    ("pin", "slot"),
    [
        (AgentPin(glob="*-coder", primary="gpt-4", step_down=None), "primary"),
        (AgentPin(glob="*-coder", primary=None, step_down="gpt-4"), "step-down"),
    ],
    ids=["primary", "step-down"],
)
def test_a_pinned_value_outside_the_shape_is_refused_naming_the_entry_the_agent_the_slot_and_the_value(
    pin: AgentPin, slot: str
) -> None:
    """Fails on a render that accepts it, and on a refusal that does not name the slot."""
    with pytest.raises(InputError) as caught:
        build_render(harness="claude", components="", family="claude", pins=_pins(pin))
    message = str(caught.value)
    assert "model 'gpt-4' at agent '" in message
    assert f"slot '{slot}'" in message
    assert f"pinned by {_SUPPLIER}, entry '*-coder'" in message


def test_the_reachability_check_accepts_a_member_only_a_pin_reaches() -> None:
    """Fails on the check still refusing it: no category maps to `solo`."""
    solo = Family(
        "solo",
        dict(CLAUDE_FAMILY.categories),
        overlays={Anchor.ASK_VS_STIPULATE: Overlay(text=None, members={"solo": "for solo"})},
    )
    with pytest.raises(InputError, match="overrides member"):
        _seated_render(solo, None)
    ctx = _seated_render(solo, AgentPin(glob="probe", primary="solo", step_down=None))
    assert filled_body(_probe(category="stem-expert", body=_OVERLAY), ctx) == "for solo"
