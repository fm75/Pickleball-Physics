from dataclasses import dataclass


@dataclass
class PhysicalConstants:
    g: float      # gravitational acceleration (ft/s^2)
    rho: float    # air density (slug/ft^3)


def rho_from_conditions(temperature_F=59, pressure_psi=14.7):
    """
    Calculate air density from temperature and pressure.
    
    Parameters:
    - temperature_F: temperature in Fahrenheit
    - pressure_psi: atmospheric pressure in psi (default 14.7 = sea level)
    
    Returns:
    - rho: air density in slug/ft^3
    """
    T_rankine = temperature_F + 459.67
    rho = (pressure_psi / 14.7) * (518.67 / T_rankine) * 0.00237
    return rho



