# physics/display.py
import numpy as np
from physics.utilities import fps_to_mph
from physics.initialconditions import axis_rate_from_omega


def print_trajectory(trajectory, initial_conditions=None, wind=None):
    """
    Print a summary of trajectory information.
    
    Parameters:
    - trajectory: Trajectory object
    - initial_conditions: InitialConditions object (optional, for context)
    - wind: Wind object (optional, for context)
    """
    print("=== Trajectory Summary ===")
    
    # Print initial conditions if provided
    if initial_conditions is not None:
        print(f"\nInitial Conditions:")
        pos = initial_conditions.position
        vel = initial_conditions.velocity
        omega = initial_conditions.omega
        speed = np.linalg.norm(vel)
        axis, rpm = axis_rate_from_omega(omega)
        
        print(f"  Position: [{pos[0]:.2f}, {pos[1]:.2f}, {pos[2]:.2f}] ft")
        print(f"  Velocity: [{vel[0]:.2f}, {vel[1]:.2f}, {vel[2]:.2f}] ft/s")
        print(f"  Speed: {speed:.2f} ft/s ({fps_to_mph(speed):.2f} mph)")
        print(f"  Spin axis: [{axis[0]:.2f}, {axis[1]:.2f}, {axis[2]:.2f}]")
        print(f"  Spin rate: {rpm:.0f} rpm")
    
    if wind is not None:
        wind_vec = wind.vector
        wind_speed = np.linalg.norm(wind_vec)
        print(f"  Wind: [{wind_vec[0]:.2f}, {wind_vec[1]:.2f}, {wind_vec[2]:.2f}] ft/s")
        print(f"  Wind speed: {wind_speed:.2f} ft/s ({fps_to_mph(wind_speed):.2f} mph)")
    
    # Get apogees and impacts
    apogees = trajectory.get_apogees()
    impacts = trajectory.get_impacts()
    
    # Print events for each segment
    for i, (apogee, impact) in enumerate(zip(apogees, impacts), 1):
        print(f"\n--- Segment {i} ---")
        
        print(f"\nApogee {i}:")
        print(f"  Time: {apogee['time']:.3f} s")
        print(f"  Position: [{apogee['position'][0]:.2f}, {apogee['position'][1]:.2f}, {apogee['position'][2]:.2f}] ft")
        vel = apogee['velocity']
        speed = np.linalg.norm(vel)
        print(f"  Velocity: [{vel[0]:.2f}, {vel[1]:.2f}, {vel[2]:.2f}] ft/s")
        print(f"  Speed: {speed:.2f} ft/s ({fps_to_mph(speed):.2f} mph)")
        
        print(f"\nImpact {i}:")
        print(f"  Time: {impact['time']:.3f} s")
        print(f"  Position: [{impact['position'][0]:.2f}, {impact['position'][1]:.2f}, {impact['position'][2]:.2f}] ft")
        vel = impact['velocity']
        speed = np.linalg.norm(vel)
        print(f"  Velocity: [{vel[0]:.2f}, {vel[1]:.2f}, {vel[2]:.2f}] ft/s")
        print(f"  Speed: {speed:.2f} ft/s ({fps_to_mph(speed):.2f} mph)")
    
    print()