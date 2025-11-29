""" Trajectories - Solutions to Equations of Motion """

import numpy as np
from scipy.integrate import solve_ivp

from physics.trajectoryinfo import TrajectorySegment, Trajectory
from physics.ball import Ball
from physics.physicalconstants import PhysicalConstants
from physics.initialconditions import InitialConditions, Wind


def hit_ground(t, state):
    """
    Event: ball hits ground (z = 0)
    
    Attributes:
    - terminal: stops simulation when event occurs
    - direction: -1 means trigger only when decreasing (z going negative)
    """
    return state[2]  # z position

hit_ground.terminal = True
hit_ground.direction = -1


def apogee(t, state):
    """
    Event: ball reaches maximum height (vz = 0)
    
    Attributes:
    - terminal: False means don't stop simulation
    - direction: -1 means trigger only when vz goes from positive to negative
    """
    n_dim = len(state) // 2
    return state[-1]  # vz (last velocity component)

apogee.terminal = False
apogee.direction = -1


def solve_trajectory(initial_conditions, ball, constants, wind, 
                     t_max=10, max_step=0.01, n_points=100, events=None, t0=0):
    """
    Solve trajectory with drag and Magnus force in 3D.
    
    Parameters:
    - initial_conditions: InitialConditions object
    - ball: Ball object with physical properties
    - constants: PhysicalConstants object with environmental conditions
    - wind: Wind object
    - t_max: maximum simulation time (s)
    - max_step: maximum time step for solver
    - n_points: number of points for output arrays
    - events: list of event functions (defaults to [apogee, hit_ground])
    - t0: start time for this segment (seconds)
    
    Returns:
    - TrajectorySegment object
    """
    if events is None:
        events = [apogee, hit_ground]
    
    pos0 = initial_conditions.position
    vel0 = initial_conditions.velocity
    omega0 = initial_conditions.omega
    wind_vec = wind.vector
    
    k = 0.5 * ball.C_d * constants.rho * ball.A / ball.m
    k_L = 0.5 * ball.C_L * constants.rho * ball.A / ball.m
    
    def derivatives(t, state):
        n_dim = len(state) // 2
        pos = state[:n_dim]
        vel = state[n_dim:]
        
        # Relative velocity (ball velocity relative to air)
        vel_rel = vel - wind_vec
        v_rel = np.linalg.norm(vel_rel)
        
        # Gravity acts only in z direction (downward)
        gravity = np.zeros(n_dim)
        gravity[-1] = -constants.g
        
        # Drag acts opposite to relative velocity
        drag_acc = -k * v_rel * vel_rel
        
        # Magnus force (perpendicular to velocity and spin)
        magnus_acc = k_L * np.cross(omega0, vel_rel)
        
        acc = gravity + drag_acc + magnus_acc
        return np.concatenate([vel, acc])
    
    initial_state = np.concatenate([pos0, vel0])
    
    sol = solve_ivp(derivatives, [0, t_max], initial_state,
                    events=events, dense_output=True, max_step=max_step)
    
    # Extract event times
    apogee_time = None
    impact_time = None
    
    for i, event in enumerate(events):
        if hasattr(event, '__name__'):
            if event.__name__ == 'apogee' and len(sol.t_events[i]) > 0:
                apogee_time = t0 + sol.t_events[i][0]
            elif event.__name__ == 'hit_ground' and len(sol.t_events[i]) > 0:
                impact_time = t0 + sol.t_events[i][0]
    
    # Create output arrays with absolute times
    t_plot = np.linspace(0, sol.t[-1], n_points)
    states = sol.sol(t_plot)
    t_plot_abs = t_plot + t0
    
    return TrajectorySegment(
        sol=sol,
        t0=t0,
        t_plot=t_plot_abs,
        states=states,
        apogee_time=apogee_time,
        impact_time=impact_time
    )


def solve_trajectory_with_bounce(initial_conditions, ball, constants, wind,
                                t_max=10, max_step=0.01, n_points=100):
    """
    Solve trajectory with one bounce.
    
    Parameters:
    - initial_conditions: InitialConditions object
    - ball: Ball object
    - constants: PhysicalConstants object
    - wind: Wind object
    - t_max, max_step, n_points: solver parameters
    
    Returns:
    - Trajectory object containing two segments
    """
    # First trajectory segment - to first bounce
    segment1 = solve_trajectory(initial_conditions, ball, constants, wind,
                                t_max, max_step, n_points, 
                                events=[apogee, hit_ground], t0=0)
    
    # Get bounce state
    bounce_time = segment1.impact_time
    bounce_state = segment1.sol.y[:, -1]
    n_dim = len(bounce_state) // 2
    pos_bounce = bounce_state[:n_dim]
    vel_bounce = bounce_state[n_dim:].copy()
    
    # Reverse and reduce vertical velocity
    vel_bounce[-1] = -ball.COR * vel_bounce[-1]
    
    # Create initial conditions for second segment
    ic_bounce = InitialConditions(
        position=pos_bounce,
        velocity=vel_bounce,
        omega=initial_conditions.omega  # Keep same spin for now
    )
    
    # Second trajectory segment - after bounce
    t_max2 = t_max - (bounce_time - segment1.t0)
    segment2 = solve_trajectory(ic_bounce, ball, constants, wind,
                               t_max2, max_step, n_points,
                               events=[apogee, hit_ground], t0=bounce_time)
    
    return Trajectory(segments=[segment1, segment2])