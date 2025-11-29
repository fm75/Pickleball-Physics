# Physical Event Functions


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