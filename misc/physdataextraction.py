# Utility Functions to Extract Data From Trajectories


def get_pos_vel(states):
    """
    Extract position and velocity from states array.
    
    Returns:
    - pos: position array, shape (n_dim, n_points)
    - vel: velocity array, shape (n_dim, n_points)
    """
    n_dim = states.shape[0] // 2
    pos = states[:n_dim, :]
    vel = states[n_dim:, :]
    return pos, vel


def get_impact_info(sol):
    """
    Extract impact information from solution.
    
    Returns:
    - impact_time: time when ball hits ground (s)
    - impact_pos: position at impact (ft)
    - impact_vel: velocity at impact (ft/s)
    """
    impact_time = sol.t[-1]
    final_state = sol.y[:, -1]
    n_dim = len(final_state) // 2
    impact_pos = final_state[:n_dim]
    impact_vel = final_state[n_dim:]
    
    return impact_time, impact_pos, impact_vel


def get_apogee_info(sol):
    """
    Extract apogee information from solution.
    
    Returns:
    - apogee_time: time when ball reaches maximum height (s)
    - apogee_pos: position at apogee (ft)
    - apogee_vel: velocity at apogee (ft/s)
    """
    if len(sol.t_events[0]) == 0:
        return None, None, None
    
    apogee_time = sol.t_events[0][0]
    apogee_state = sol.y_events[0][0]
    n_dim = len(apogee_state) // 2
    apogee_pos = apogee_state[:n_dim]
    apogee_vel = apogee_state[n_dim:]
    
    return apogee_time, apogee_pos, apogee_vel