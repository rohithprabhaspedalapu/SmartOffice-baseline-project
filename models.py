from typing import TypedDict

class Observation(TypedDict):
    temperature: float
    humidity: float
    occupancy: int
    light_level: float
    energy_usage: float

class Action(TypedDict):
    set_temperature: float
    set_lighting: float
    toggle_appliance: bool
