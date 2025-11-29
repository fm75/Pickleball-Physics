# Data Classes - Ball and Physical Constants
from dataclasses import dataclass



@dataclass
class Ball:
    name: str
    A: float      # cross-sectional area (ft^2)
    m: float      # mass (slug)
    C_d: float    # drag coefficient (dimensionless)
    COR: float = 0.66  # coefficient of restitution (default value)
    C_L: float = 0.0   # lift coefficient (dimensionless) typical may be 0.1 to 0.5


@dataclass
class PhysicalConstants:
    g: float      # gravitational acceleration (ft/s^2)
    rho: float    # air density (slug/ft^3)