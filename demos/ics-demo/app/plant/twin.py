"""The digital twin: the plant's state and the crude physics that move it.

It is deliberately simple. It exists so the attack has a visible consequence: open the
inlet valve or stop a pump and the actuator's state flips at once, then the tank levels and
the water purity drift over the next few seconds. The twin also renders its whole state as
the per-topic values the IBIS simulator publishes, so an attacker who subscribes sees the
same tree of components.
"""
from __future__ import annotations

from dataclasses import dataclass, field

# Each actuator's resting state in a healthy plant: valve shut, everything else running.
_INITIAL = {
    "inlet-valve": "closed",
    "pump-1": "running",
    "pump-2": "running",
    "mineral-filter": "running",
    "heavy-metal-filter": "running",
    "microbial-filter": "running",
}
# actuator -> the IBIS state subtopic (without the base prefix).
_STATE_SUBTOPIC = {
    "inlet-valve": "components/inlet_valve/state",
    "pump-1": "components/pump_1/state",
    "pump-2": "components/pump_2/state",
    "mineral-filter": "components/mineral_filter/state",
    "heavy-metal-filter": "components/heavy_metal_filter/state",
    "microbial-filter": "components/microbial_filter/state",
}
_RUNNING_STATES = {"open", "running"}

_INFLOW_PER_PUMP = 6.0
_DRAW_PER_PUMP = 4.0
_DEMAND = 3.0


@dataclass
class DigitalTwin:
    """The plant's state and the rules that advance it one step at a time."""

    actuators: dict[str, str] = field(default_factory=lambda: dict(_INITIAL))
    blending_tank_level: float = 40.0
    filtered_tank_level: float = 60.0
    filtered_water_purity: float = 99.5

    def apply(self, actuator: str, state: str) -> None:
        """Sets an actuator to a new state, if the plant has it."""
        if actuator in self.actuators:
            self.actuators[actuator] = state

    def step(self, dt: float) -> None:
        """Advances the plant by `dt` seconds."""
        valve_open = self.actuators["inlet-valve"] == "open"
        pumps = sum(self.actuators[p] == "running" for p in ("pump-1", "pump-2"))
        filters_ok = all(
            self.actuators[f] == "running"
            for f in ("mineral-filter", "heavy-metal-filter", "microbial-filter")
        )
        inflow = (_INFLOW_PER_PUMP * 2 if valve_open else 0.0) * dt
        draw = min(_DRAW_PER_PUMP * pumps * dt, self.blending_tank_level + inflow)
        self.blending_tank_level = _clamp(self.blending_tank_level + inflow - draw)
        self.filtered_tank_level = _clamp(self.filtered_tank_level + draw - _DEMAND * dt)
        target = 99.5 if pumps == 2 and filters_ok else 70.0
        self.filtered_water_purity = _approach(self.filtered_water_purity, target, 8.0 * dt)

    def topics(self) -> dict[str, str]:
        """The whole state as {subtopic: value}, the tree a subscriber sees (IBIS layout)."""
        values: dict[str, str] = {
            "system/running": "1" if self.actuators["pump-1"] == "running" else "0",
            "water/blending_tank/level": f"{self.blending_tank_level:.1f}",
            "water/filtered_tank/level": f"{self.filtered_tank_level:.1f}",
            "water/filtered_tank/purity": f"{self.filtered_water_purity:.1f}",
        }
        for actuator, state in self.actuators.items():
            values[_STATE_SUBTOPIC[actuator]] = "1" if state in _RUNNING_STATES else "0"
        return values


def _clamp(value: float, low: float = 0.0, high: float = 100.0) -> float:
    return max(low, min(high, value))


def _approach(value: float, target: float, rate: float) -> float:
    if value < target:
        return min(target, value + rate)
    return max(target, value - rate)
