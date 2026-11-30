import dataclasses
import math


@dataclasses.dataclass
class Body:
    initial_velocity: float
    position: float
    mass: float
    gravity: float 