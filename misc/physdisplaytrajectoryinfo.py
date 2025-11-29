from dataclasses import dataclass


import numpy as np

from physutilities import axis_rate_from_omega, fps_to_mph
from phystrajectories import solve_trajectory_with_bounce
from physdataextraction import get_apogee_info, get_impact_info
def display_impact_info(impact_time, impact_pos, impact_vel):
    """Display impact information in a readable format."""
    print(f"Impact time: {impact_time:.3f} s")
    print(f"Position: [{', '.join(f'{p:.3f}' for p in impact_pos)}] ft")
    print(f"Velocity: [{', '.join(f'{v:.3f}' for v in impact_vel)}] ft/s")



@dataclass
class TrajectoryData:
    # Initial conditions
    x0: float
    y0: float
    z0: float
    vx0: float
    vy0: float
    vz0: float
    speed0: float
    omega_x: float
    omega_y: float
    omega_z: float
    axis_x: float
    axis_y: float
    axis_z: float
    rpm: float
    wind_x: float
    wind_y: float
    wind_z: float
    wind_speed: float
    
    # First apogee
    apogee1_time: float
    apogee1_x: float
    apogee1_y: float
    apogee1_z: float
    apogee1_vx: float
    apogee1_vy: float
    apogee1_vz: float
    apogee1_speed: float
    
    # First impact
    impact1_time: float
    impact1_x: float
    impact1_y: float
    impact1_z: float
    impact1_vx: float
    impact1_vy: float
    impact1_vz: float
    impact1_speed: float
    impact1_speed_retention: float
    
    # Second apogee
    apogee2_time: float
    apogee2_x: float
    apogee2_y: float
    apogee2_z: float
    apogee2_vx: float
    apogee2_vy: float
    apogee2_vz: float
    apogee2_speed: float
    
    # Second impact
    impact2_time: float
    impact2_x: float
    impact2_y: float
    impact2_z: float
    impact2_vx: float
    impact2_vy: float
    impact2_vz: float
    impact2_speed: float
    impact2_speed_retention: float


def create_trajectory_data(pos0, vel0, omega, wind,
                          apogee1_time, apogee1_pos, apogee1_vel,
                          impact1_time, impact1_pos, impact1_vel,
                          apogee2_time, apogee2_pos, apogee2_vel,
                          impact2_time, impact2_pos, impact2_vel):
    """Create a TrajectoryData instance from numpy arrays and scalars."""
    
    # Compute derived values
    speed0 = np.linalg.norm(vel0)
    wind_speed = np.linalg.norm(wind)
    axis, rpm = axis_rate_from_omega(omega)
    
    apogee1_speed = np.linalg.norm(apogee1_vel)
    impact1_speed = np.linalg.norm(impact1_vel)
    apogee2_speed = np.linalg.norm(apogee2_vel)
    impact2_speed = np.linalg.norm(impact2_vel)
    
    return TrajectoryData(
        # Initial conditions
        x0=pos0[0], y0=pos0[1], z0=pos0[2],
        vx0=vel0[0], vy0=vel0[1], vz0=vel0[2],
        speed0=speed0,
        omega_x=omega[0], omega_y=omega[1], omega_z=omega[2],
        axis_x=axis[0], axis_y=axis[1], axis_z=axis[2],
        rpm=rpm,
        wind_x=wind[0], wind_y=wind[1], wind_z=wind[2],
        wind_speed=wind_speed,
        
        # First apogee
        apogee1_time=apogee1_time,
        apogee1_x=apogee1_pos[0], apogee1_y=apogee1_pos[1], apogee1_z=apogee1_pos[2],
        apogee1_vx=apogee1_vel[0], apogee1_vy=apogee1_vel[1], apogee1_vz=apogee1_vel[2],
        apogee1_speed=apogee1_speed,
        
        # First impact
        impact1_time=impact1_time,
        impact1_x=impact1_pos[0], impact1_y=impact1_pos[1], impact1_z=impact1_pos[2],
        impact1_vx=impact1_vel[0], impact1_vy=impact1_vel[1], impact1_vz=impact1_vel[2],
        impact1_speed=impact1_speed,
        impact1_speed_retention=impact1_speed/speed0,
        
        # Second apogee
        apogee2_time=apogee2_time,
        apogee2_x=apogee2_pos[0], apogee2_y=apogee2_pos[1], apogee2_z=apogee2_pos[2],
        apogee2_vx=apogee2_vel[0], apogee2_vy=apogee2_vel[1], apogee2_vz=apogee2_vel[2],
        apogee2_speed=apogee2_speed,
        
        # Second impact
        impact2_time=impact2_time,
        impact2_x=impact2_pos[0], impact2_y=impact2_pos[1], impact2_z=impact2_pos[2],
        impact2_vx=impact2_vel[0], impact2_vy=impact2_vel[1], impact2_vz=impact2_vel[2],
        impact2_speed=impact2_speed,
        impact2_speed_retention=impact2_speed/speed0
    )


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


def summarize_trajectories(pos0, vel0, omega, winds, ball, constants, t_max, max_step, n_points):


    trajectory_data_list = []
    
    for wind in winds:
        traj_data = process_single_trajectory(pos0, vel0, omega, wind, ball, constants, t_max, max_step, n_points)
        trajectory_data_list.append(traj_data)
    
    return trajectory_data_list


def print_trajectory(data):
    """Print a summary of trajectory information from a TrajectoryData instance."""
    
    print("=== Trajectory Summary ===")
    print(f"\nInitial Conditions:")
    print(f"  Spin axis, rpm: [{data.axis_x:.2f}, {data.axis_y:.2f}, {data.axis_z:.2f}], {data.rpm:.0f} rpm")
    print(f"  Wind: [{data.wind_x:.2f}, {data.wind_y:.2f}, {data.wind_z:.2f}] ft/s")
    print(f"  WS: {data.wind_speed:.2f} ft/s ({fps_to_mph(data.wind_speed):.2f} mph)\n")
    print(f"  Position: [{data.x0:.2f}, {data.y0:.2f}, {data.z0:.2f}] ft")
    print(f"  Velocity: [{data.vx0:.2f}, {data.vy0:.2f}, {data.vz0:.2f}] ft/s")
    print(f"  Speed: {data.speed0:.2f} ft/s ({fps_to_mph(data.speed0):.2f} mph)")
    
    print(f"\nFirst Apogee:")
    print(f"  Time: {data.apogee1_time:.3f} s")
    print(f"  Position: [{data.apogee1_x:.2f}, {data.apogee1_y:.2f}, {data.apogee1_z:.2f}] ft")
    print(f"  Velocity: [{data.apogee1_vx:.2f}, {data.apogee1_vy:.2f}, {data.apogee1_vz:.2f}] ft/s")
    print(f"  Speed: {data.apogee1_speed:.2f} ft/s ({fps_to_mph(data.apogee1_speed):.2f} mph)")
    
    print(f"\nFirst Impact (Bounce):")
    print(f"  Time: {data.impact1_time:.3f} s")
    print(f"  Position: [{data.impact1_x:.2f}, {data.impact1_y:.2f}, {data.impact1_z:.2f}] ft")
    print(f"  Velocity: [{data.impact1_vx:.2f}, {data.impact1_vy:.2f}, {data.impact1_vz:.2f}] ft/s")
    print(f"  Speed: {data.impact1_speed:.2f} ft/s ({fps_to_mph(data.impact1_speed):.2f} mph)")
    print(f"  Speed retention: {data.impact1_speed_retention:.1%}")
    
    print(f"\nSecond Apogee:")
    print(f"  Time: {data.apogee2_time:.3f} s")
    print(f"  Position: [{data.apogee2_x:.2f}, {data.apogee2_y:.2f}, {data.apogee2_z:.2f}] ft")
    print(f"  Velocity: [{data.apogee2_vx:.2f}, {data.apogee2_vy:.2f}, {data.apogee2_vz:.2f}] ft/s")
    print(f"  Speed: {data.apogee2_speed:.2f} ft/s ({fps_to_mph(data.apogee2_speed):.2f} mph)")
    
    print(f"\nFinal Impact:")
    print(f"  Time: {data.impact2_time:.3f} s")
    print(f"  Position: [{data.impact2_x:.2f}, {data.impact2_y:.2f}, {data.impact2_z:.2f}] ft")
    print(f"  Velocity: [{data.impact2_vx:.2f}, {data.impact2_vy:.2f}, {data.impact2_vz:.2f}] ft/s")
    print(f"  Speed: {data.impact2_speed:.2f} ft/s ({fps_to_mph(data.impact2_speed):.2f} mph)")
    print(f"  Speed retention: {data.impact2_speed_retention:.1%}\n")