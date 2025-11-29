# Trajectories - Solutions to Equations of Motion
from sys import path
path.append('.')

import numpy as np
from scipy.integrate import solve_ivp

from physdataextraction import get_apogee_info, get_impact_info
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


def solve_trajectory(pos0, vel0, omega0, ball, constants, wind=np.array([0., 0., 0.]), 
                     t_max=10, max_step=0.01, n_points=100, events=None):
    """
    Solve trajectory with drag and Magnus force in 3D.
    
    Parameters:
    - pos0: np.array([x0, y0, z0]) - initial position (ft)
    - vel0: np.array([vx0, vy0, vz0]) - initial velocity (ft/s)
    - omega0: np.array([wx, wy, wz]) - angular velocity (rad/s)
    - ball: Ball object with physical properties
    - constants: PhysicalConstants object with environmental conditions
    - wind: np.array([wx, wy, wz]) - wind velocity (ft/s), default [0, 0, 0]
    - t_max: maximum simulation time (s)
    - max_step: maximum time step for solver
    - n_points: number of points for output arrays
    - events: list of event functions (defaults to [hit_ground])
    
    Returns:
    - sol: solution object from solve_ivp
    - t_plot: array of time points
    - states: array of [x, y, z, vx, vy, vz] at each time point
    """
    if events is None:
        events = [hit_ground]
    
    k = 0.5 * ball.C_d * constants.rho * ball.A / ball.m
    k_L = 0.5 * ball.C_L * constants.rho * ball.A / ball.m
    
    def derivatives(t, state):
        n_dim = len(state) // 2
        pos = state[:n_dim]
        vel = state[n_dim:]
        
        # Relative velocity (ball velocity relative to air)
        vel_rel = vel - wind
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
    
    t_plot = np.linspace(0, sol.t[-1], n_points)
    states = sol.sol(t_plot)
    
    return sol, t_plot, states


def solve_trajectory_with_bounce(pos0, vel0, omega0, ball, constants, wind=np.array([0., 0., 0.]),
                                t_max=10, max_step=0.01, n_points=100):
    """
    Solve trajectory with one bounce.
    
    Parameters:
    - pos0: initial position
    - vel0: initial velocity
    - omega0: initial angular velocity (rad/s)
    - ball: Ball object
    - constants: PhysicalConstants object
    - wind: wind velocity vector (ft/s)
    - t_max, max_step, n_points: solver parameters
    
    Returns:
    - sol_list: list of [sol1, sol2] solution objects
    - t_plot: combined time array
    - states: combined states array
    """
    # First trajectory - to first bounce
    sol1, t_plot1, states1 = solve_trajectory(pos0, vel0, omega0, ball, constants, wind,
                                               t_max, max_step, n_points, 
                                               events=[apogee, hit_ground])
    
    # Get bounce state
    bounce_time = sol1.t[-1]
    bounce_state = sol1.y[:, -1]
    n_dim = len(bounce_state) // 2
    pos_bounce = bounce_state[:n_dim]
    vel_bounce = bounce_state[n_dim:].copy()
    
    # Reverse and reduce vertical velocity
    vel_bounce[-1] = -ball.COR * vel_bounce[-1]
    
    # For now, keep omega0 the same after bounce (we'll improve this later)
    
    # Second trajectory - after bounce
    t_max2 = t_max - bounce_time
    sol2, t_plot2, states2 = solve_trajectory(pos_bounce, vel_bounce, omega0, ball, constants, wind,
                                               t_max2, max_step, n_points,
                                               events=[apogee, hit_ground])
    
    # Combine trajectories
    t_plot_combined = np.concatenate([t_plot1, t_plot2 + bounce_time])
    states_combined = np.concatenate([states1, states2], axis=1)
    
    return [sol1, sol2], t_plot_combined, states_combined
def process_single_trajectory(pos0, vel0, omega, wind, ball, constants, t_max, max_step, n_points):
    """Process a single trajectory and return TrajectoryData."""
    [sol1, sol2], t_plot_combined, states_combined = solve_trajectory_with_bounce(
        pos0, vel0, omega, ball, constants, wind, t_max, max_step, n_points)

    # Extract trajectory information
    apogee_time_1, apogee_pos_1, apogee_vel_1 = get_apogee_info(sol1)
    impact1_time,  impact1_pos,  impact1_vel  = get_impact_info(sol1)
    apogee_time_2, apogee_pos_2, apogee_vel_2 = get_apogee_info(sol2)
    impact2_time,  impact2_pos,  impact2_vel  = get_impact_info(sol2)
    
    # Adjust times for second trajectory segment
    apogee_time_2 += impact1_time
    impact2_time  += impact1_time

    # Create and return trajectory data structure
    return create_trajectory_data(
        pos0, vel0, omega, wind,
        apogee_time_1, apogee_pos_1, apogee_vel_1,
        impact1_time, impact1_pos, impact1_vel,
        apogee_time_2, apogee_pos_2, apogee_vel_2,
        impact2_time, impact2_pos, impact2_vel
    )