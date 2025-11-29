# Physical Utility Functions
import numpy as np


def fps_to_mph(s: float) -> float:
    """Convert speed from feet/sec to mph."""
    return s * 3600 / 5280


def mph_to_fps(mph):
  """ Convert speed from mph to fps. """
  # The conversion factor is (5280 feet / 1 mile) / (3600 seconds / 1 hour)
  return mph * 5280 / 3600


def calculate_speed(v: np.array) -> float:
    """Calculate speed magnitude from velocity vector."""
    return np.linalg.norm(v)


def area_from_radius(r, units='ft'):
    """
    Calculate cross-sectional area from radius.
    
    Parameters:
    - r: radius
    - units: 'ft' (feet), 'in' (inches), 'cm', or 'm' (meters)
    
    Returns:
    - area in square feet
    """
    if units == 'in':
        r_ft = r / 12
    elif units == 'cm':
        r_ft = r / 30.48
    elif units == 'm':
        r_ft = r / 0.3048
    else:  # assume feet
        r_ft = r
    
    return np.pi * r_ft**2


def mass_in_slugs(m_grams):
    """Convert mass from grams to slugs."""
    return m_grams / 14593.9



    return axis, rate_rpm