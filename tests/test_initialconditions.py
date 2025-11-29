import pytest
import numpy as np
from physics.initialconditions import Wind, InitialConditions


def test_wind_from_polar_downwind():
    """Test creating downwind (0°) at 15 mph."""
    wind = Wind.from_polar(15, 0)
    
    expected_fps = 15 * 1.46667
    np.testing.assert_allclose(wind.vector[0], -expected_fps, rtol=1e-5)
    np.testing.assert_allclose(wind.vector[1], 0, atol=1e-10)
    np.testing.assert_allclose(wind.vector[2], 0, atol=1e-10)


def test_wind_to_polar():
    """Test converting cartesian wind back to polar."""
    # Create a known cartesian wind
    wind = Wind.from_cartesian(-22.0, 0, 0)
    
    speed_mph, direction_deg, z = wind.to_polar()
    
    assert speed_mph == pytest.approx(15.0, rel=1e-5)
    assert direction_deg == pytest.approx(0.0, abs=1e-5)
    assert z == 0


def test_wind_round_trip():
    """Test polar → cartesian → polar conversion."""
    original_speed = 10.0
    original_direction = 45.0
    original_z = 2.0
    
    wind = Wind.from_polar(original_speed, original_direction, original_z)
    speed_mph, direction_deg, z = wind.to_polar()
    
    assert speed_mph == pytest.approx(original_speed, rel=1e-5)
    assert direction_deg == pytest.approx(original_direction, abs=1e-5)
    assert z == pytest.approx(original_z, rel=1e-5)


def test_initial_conditions_creation():
    """Test creating InitialConditions object."""
    pos = np.array([1.0, 2.0, 3.0])
    vel = np.array([10.0, 20.0, 5.0])
    omega = np.array([0.0, 0.0, 100.0])
    
    ic = InitialConditions(position=pos, velocity=vel, omega=omega)
    
    np.testing.assert_array_equal(ic.position, pos)
    np.testing.assert_array_equal(ic.velocity, vel)
    np.testing.assert_array_equal(ic.omega, omega)