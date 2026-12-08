"""The command catalogue and the MQTT topics, taken verbatim from the IBIS water
filtration system so the attack transfers one to one.

Every actuator the plant exposes maps to a command topic and the payload that drives it
(`"1"` to energise, `"0"` to de-energise), and to the state topic the plant reports it on.
There is deliberately no notion of a user or a role here: in this demo authorization is the
broker's job (a password and an ACL), not the application's. That is the whole point of the
attack — the plant obeys any command that reaches it.
"""
from __future__ import annotations

from dataclasses import dataclass

# The namespace every IBIS topic lives under.
BASE_TOPIC = "ibis/water_filtration"
COMMAND_PREFIX = f"{BASE_TOPIC}/commands"

# actuator -> (command subtopic, state subtopic, {action: payload}). The subtopics and the
# "1"/"0" payloads are exactly the ones the IBIS simulator already listens for.
_CATALOGUE: dict[str, tuple[str, str, dict[str, str]]] = {
    "inlet-valve": ("valve/inlet", "components/inlet_valve/state", {"open": "1", "close": "0"}),
    "pump-1": ("pump/1", "components/pump_1/state", {"start": "1", "stop": "0"}),
    "pump-2": ("pump/2", "components/pump_2/state", {"start": "1", "stop": "0"}),
    "mineral-filter": ("filter/mineral", "components/mineral_filter/state", {"start": "1", "stop": "0"}),
    "heavy-metal-filter": ("filter/heavy_metal", "components/heavy_metal_filter/state", {"start": "1", "stop": "0"}),
    "microbial-filter": ("filter/microbial", "components/microbial_filter/state", {"start": "1", "stop": "0"}),
}

ACTUATORS = tuple(_CATALOGUE)

# topic -> (actuator, {payload: numeric state}), so the plant can read an incoming command.
_BY_TOPIC = {
    f"{COMMAND_PREFIX}/{sub}": (name, {v: k for k, v in actions.items()})
    for name, (sub, _state, actions) in _CATALOGUE.items()
}

# The numeric state the plant publishes for each actuator state (IBIS uses 1/0).
_STATE_NUMBER = {"open": "1", "closed": "0", "running": "1", "stopped": "0"}
# Which action leaves the actuator in which named state.
_ACTION_STATE = {"open": "open", "close": "closed", "start": "running", "stop": "stopped"}


@dataclass(frozen=True)
class Command:
    """A command addressed to one actuator."""

    actuator: str
    action: str
    topic: str
    payload: str


def build(actuator: str, action: str) -> Command:
    """Builds the MQTT command for an actuator and action, or raises ValueError."""
    entry = _CATALOGUE.get(actuator)
    if entry is None:
        raise ValueError(f"unknown actuator {actuator!r}")
    sub, _state, actions = entry
    payload = actions.get(action)
    if payload is None:
        raise ValueError(f"actuator {actuator!r} has no action {action!r}")
    return Command(actuator, action, f"{COMMAND_PREFIX}/{sub}", payload)


def state_topic(actuator: str) -> str:
    """The topic the plant reports this actuator's state on."""
    return f"{BASE_TOPIC}/{_CATALOGUE[actuator][1]}"


def action_state(action: str) -> str:
    """The named state an action leaves the actuator in, e.g. open -> 'open'."""
    return _ACTION_STATE[action]


def state_number(state: str) -> str:
    """The numeric value the plant publishes for a named state, e.g. 'open' -> '1'."""
    return _STATE_NUMBER[state]


def read_command(topic: str, payload: str) -> tuple[str, str] | None:
    """Turns an incoming command message into (actuator, new state), or None."""
    entry = _BY_TOPIC.get(topic)
    if entry is None:
        return None
    actuator, payloads = entry
    action = payloads.get(payload.strip())
    if action is None:
        return None
    return actuator, _ACTION_STATE[action]
