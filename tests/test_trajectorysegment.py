import pytest
import numpy as np
from physics.trajectoryinfo import TrajectorySegment

class MockSol:
    """Mock scipy solution object for testing."""
    def sol(self, t):
        """Return a predictable state vector."""
        return np.array([10.0, 20.0, 30.0, 5.0, 5.0, 0.0])

def test_trajectory_segment_get_apogee():
    """Test that get_apogee returns correct event data."""
    # Create mock solution object
    mock_sol = MockSol()
    
    # Set up segment parameters
    t0 = 1.0
    apogee_time = 2.5
    impact_time = 4.0
    t_plot = np.array([1.0, 1.5, 2.0, 2.5, 3.0])
    states = np.random.rand(6, 5)  # dummy states
    
    # Create segment
    segment = TrajectorySegment(
        sol=mock_sol,
        t0=t0,
        t_plot=t_plot,
        states=states,
        apogee_time=apogee_time,
        impact_time=impact_time
    )
    
    # Get apogee
    apogee = segment.get_apogee()
    
    # Assert correct structure and values
    assert apogee['time'] == 2.5
    np.testing.assert_array_equal(apogee['position'], np.array([10.0, 20.0, 30.0]))
    np.testing.assert_array_equal(apogee['velocity'], np.array([5.0, 5.0, 0.0]))