# physics/batch.py
import numpy as np
from physics.integration import solve_trajectory_with_bounce
from physics.trajectoryinfo import Trajectory


def compare_winds(initial_conditions, ball, constants, winds, 
                  t_max=10, max_step=0.01, n_points=100):
    """
    Generate trajectories for multiple wind conditions.
    
    Parameters:
    - initial_conditions: InitialConditions object
    - ball: Ball object
    - constants: PhysicalConstants object
    - winds: list of Wind objects
    - t_max, max_step, n_points: solver parameters
    
    Returns:
    - list of Trajectory objects, one for each wind condition
    """
    trajectories = []
    
    for wind in winds:
        trajectory = solve_trajectory_with_bounce(
            initial_conditions, ball, constants, wind,
            t_max, max_step, n_points
        )
        trajectories.append(trajectory)
    
    return trajectories