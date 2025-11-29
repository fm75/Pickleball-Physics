# Trajectory Visualization Functions


from sys import path
path.append('.')
import numpy as np
import matplotlib.pyplot as plt
from phystrajectories import solve_trajectory_with_bounce, process_single_trajectory
import physdataextraction as pde

def compare_winds_original(pos0, vel0, omega0, ball, constants, wind_list, t_max=10, max_step=0.01, n_points=100):
    """Compare trajectories of one ball under multiple wind conditions with bounce."""
    
    n_winds = len(wind_list)
    
    # Solve for all wind conditions with bounce
    solutions = []
    for wind in wind_list:
        sol_list, t_plot, states = solve_trajectory_with_bounce(pos0, vel0, omega0, ball, constants, wind,
                                    t_max, max_step, n_points)
        solutions.append((sol_list, t_plot, states))
    
    fig, axes = plt.subplots(n_winds, 4, figsize=(20, 4*n_winds))
    
    # Handle single row case (axes won't be 2D)
    if n_winds == 1:
        axes = axes.reshape(1, -1)
    
    fig.suptitle(f'Wind Comparison for {ball.name}', fontsize=16)
    
    for i, (wind, (sol_list, t_plot, states)) in enumerate(zip(wind_list, solutions)):
        pos, vel = pde.get_pos_vel(states)
        speed = np.linalg.norm(vel, axis=0)
        
        wind_str = f"[{wind[0]:.1f}, {wind[1]:.1f}, {wind[2]:.1f}]"
        
        # x vs t
        axes[i, 0].plot(t_plot, pos[0], 'o-', markersize=3)
        axes[i, 0].axvline(t_plot[-1], color='r', linestyle='--', alpha=0.5)
        axes[i, 0].axhline(0, color='black', linewidth=2)
        axes[i, 0].axhline(44, color='black', linewidth=2)
        axes[i, 0].set_ylabel('x position (ft)')
        axes[i, 0].set_title(f'Wind {wind_str}: x vs t')
        axes[i, 0].grid(True)
        if i == n_winds - 1:
            axes[i, 0].set_xlabel('Time (s)')
        
        # y vs t
        axes[i, 1].plot(t_plot, pos[1], 'o-', markersize=3)
        axes[i, 1].axvline(t_plot[-1], color='r', linestyle='--', alpha=0.5)
        axes[i, 1].axhline(0, color='black', linewidth=2)
        axes[i, 1].axhline(20, color='black', linewidth=2)
        axes[i, 1].set_ylabel('y position (ft)')
        axes[i, 1].set_title(f'Wind {wind_str}: y vs t')
        axes[i, 1].grid(True)
        if i == n_winds - 1:
            axes[i, 1].set_xlabel('Time (s)')
        
        # z vs x
        axes[i, 2].plot(pos[0], pos[2], 'o-', markersize=3)
        axes[i, 2].axvline(0, color='black', linewidth=2)
        axes[i, 2].axvline(44, color='black', linewidth=2)
        axes[i, 2].plot([22, 22], [0, 3], color='red', linewidth=2)
        axes[i, 2].set_xlabel('x position (ft)')
        axes[i, 2].set_ylabel('z position (ft)')
        axes[i, 2].set_title(f'Wind {wind_str}: z vs x')
        axes[i, 2].grid(True)
        
        # speed vs t
        axes[i, 3].plot(t_plot, speed, 'o-', markersize=3, color='purple')
        axes[i, 3].axvline(t_plot[-1], color='r', linestyle='--', alpha=0.5)
        axes[i, 3].set_ylabel('Speed (ft/s)')
        axes[i, 3].set_title(f'Wind {wind_str}: Speed vs t')
        axes[i, 3].grid(True)
        if i == n_winds - 1:
            axes[i, 3].set_xlabel('Time (s)')
    
    plt.tight_layout(rect=[0, 0, 1, 0.97])
    plt.show()
def compare_winds(pos0, vel0, omega, ball, constants, winds, t_max=10, max_step=0.01, n_points=100, show_events=True):
    """Compare trajectories under different wind conditions."""
    n_winds = len(winds)
    fig, axs = plt.subplots(n_winds, 4, figsize=(20, 5*n_winds))
    if n_winds == 1:
        axs = axs.reshape(1, -1)
    
    fig.suptitle('Wind Comparison for Pickleball', fontsize=16)
    
    salient_features = []
    
    # Solve for each wind condition
    for i, wind in enumerate(winds):
        sol = solve_trajectory_with_bounce(pos0, vel0, omega, ball, constants, wind, t_max, max_step, n_points)
        salient_features.append(process_single_trajectory(pos0, vel0, omega, wind, ball, constants, t_max, max_step, n_points))
    
    # Plot each trajectory
    for i, (wind, sol) in enumerate(zip(winds, [solve_trajectory_with_bounce(pos0, vel0, omega, ball, constants, wind, t_max, max_step, n_points) for wind in winds])):
        t = sol.t
        x, y, z = sol.y[0], sol.y[1], sol.y[2]
        vx, vy, vz = sol.y[3], sol.y[4], sol.y[5]
        speed = np.sqrt(vx**2 + vy**2 + vz**2)
        
        wind_label = f"Wind [{wind[0]:.2f}, {wind[1]:.2f}, {wind[2]:.2f}]"
        
        # x vs t
        axs[i, 0].plot(t, x)
        axs[i, 0].set_xlabel('Time (s)')
        axs[i, 0].set_ylabel('x (ft)')
        axs[i, 0].set_title(f'{wind_label}: x vs t')
        axs[i, 0].grid(True)
        
        # y vs t
        axs[i, 1].plot(t, y)
        axs[i, 1].set_xlabel('Time (s)')
        axs[i, 1].set_ylabel('y (ft)')
        axs[i, 1].set_title(f'{wind_label}: y vs t')
        axs[i, 1].grid(True)
        
        # Add event markers if requested
        if show_events:
            traj = salient_features[i]
            
            # First apogee
            axs[i, 0].scatter(traj.first_apogee.time, traj.first_apogee.position[0], 
                            color='green', s=100, marker='^', zorder=5, label='Apogee')
            axs[i, 1].scatter(traj.first_apogee.time, traj.first_apogee.position[1], 
                            color='green', s=100, marker='^', zorder=5)
            
            # First impact
            axs[i, 0].scatter(traj.first_impact.time, traj.first_impact.position[0], 
                            color='red', s=100, marker='o', zorder=5, label='Impact')
            axs[i, 1].scatter(traj.first_impact.time, traj.first_impact.position[1], 
                            color='red', s=100, marker='o', zorder=5)
            
            # Second apogee
            axs[i, 0].scatter(traj.second_apogee.time, traj.second_apogee.position[0], 
                            color='green', s=100, marker='^', zorder=5)
            axs[i, 1].scatter(traj.second_apogee.time, traj.second_apogee.position[1], 
                            color='green', s=100, marker='^', zorder=5)
            
            # Second impact
            axs[i, 0].scatter(traj.final_impact.time, traj.final_impact.position[0], 
                            color='red', s=100, marker='o', zorder=5)
            axs[i, 1].scatter(traj.final_impact.time, traj.final_impact.position[1], 
                            color='red', s=100, marker='o', zorder=5)
            
            axs[i, 0].legend()
        
        # z vs y (trajectory view)
        axs[i, 2].plot(y, z)
        axs[i, 2].set_xlabel('y (ft)')
        axs[i, 2].set_ylabel('z (ft)')
        axs[i, 2].set_title(f'{wind_label}: z vs y')
        axs[i, 2].grid(True)
        axs[i, 2].axhline(y=0, color='brown', linestyle='--', linewidth=1)
        
        # Speed vs t
        axs[i, 3].plot(t, speed)
        axs[i, 3].set_xlabel('Time (s)')
        axs[i, 3].set_ylabel('Speed (ft/s)')
        axs[i, 3].set_title(f'{wind_label}: Speed vs t')
        axs[i, 3].grid(True)
    
    plt.tight_layout()
    plt.show()


def compare_spins(pos0, vel0, ball, constants, omega_list, wind=np.array([0., 0., 0.]),
                  t_max=10, max_step=0.01, n_points=100):
    """Compare trajectories of one ball under multiple spin conditions."""
    
    n_spins = len(omega_list)
    
    # Solve for all spin conditions
    solutions = []
    for omega in omega_list:
        sol, t_plot, states = traj.solve_trajectory(pos0, vel0, omega, ball, constants, wind,
                                    t_max, max_step, n_points, events=[apogee, hit_ground])
        solutions.append((sol, t_plot, states))
    
    fig, axes = plt.subplots(n_spins, 4, figsize=(20, 4*n_spins))
    
    # Handle single row case (axes won't be 2D)
    if n_spins == 1:
        axes = axes.reshape(1, -1)
    
    fig.suptitle(f'Spin Comparison for {ball.name}', fontsize=16)
    
    for i, (omega, (sol, t_plot, states)) in enumerate(zip(omega_list, solutions)):
        pos, vel = pde.get_pos_vel(states)
        speed = np.linalg.norm(vel, axis=0)
        
        omega_str = f"[{omega[0]:.1f}, {omega[1]:.1f}, {omega[2]:.1f}]"
        
        # x vs t
        axes[i, 0].plot(t_plot, pos[0], 'o-', markersize=3)
        axes[i, 0].axvline(t_plot[-1], color='r', linestyle='--', alpha=0.5)
        axes[i, 0].axhline(0, color='black', linewidth=2)
        axes[i, 0].axhline(44, color='black', linewidth=2)
        axes[i, 0].set_ylabel('x position (ft)')
        axes[i, 0].set_title(f'Spin {omega_str}: x vs t')
        axes[i, 0].grid(True)
        if i == n_spins - 1:
            axes[i, 0].set_xlabel('Time (s)')
        
        # y vs t
        axes[i, 1].plot(t_plot, pos[1], 'o-', markersize=3)
        axes[i, 1].axvline(t_plot[-1], color='r', linestyle='--', alpha=0.5)
        axes[i, 1].axhline(0, color='black', linewidth=2)
        axes[i, 1].axhline(20, color='black', linewidth=2)
        axes[i, 1].set_ylabel('y position (ft)')
        axes[i, 1].set_title(f'Spin {omega_str}: y vs t')
        axes[i, 1].grid(True)
        if i == n_spins - 1:
            axes[i, 1].set_xlabel('Time (s)')
        
        # z vs x
        axes[i, 2].plot(pos[0], pos[2], 'o-', markersize=3)
        axes[i, 2].axvline(0, color='black', linewidth=2)
        axes[i, 2].axvline(44, color='black', linewidth=2)
        axes[i, 2].plot([22, 22], [0, 3], color='red', linewidth=2)
        axes[i, 2].set_xlabel('x position (ft)')
        axes[i, 2].set_ylabel('z position (ft)')
        axes[i, 2].set_title(f'Spin {omega_str}: z vs x')
        axes[i, 2].grid(True)
        
        # speed vs t
        axes[i, 3].plot(t_plot, speed, 'o-', markersize=3, color='purple')
        axes[i, 3].axvline(t_plot[-1], color='r', linestyle='--', alpha=0.5)
        axes[i, 3].set_ylabel('Speed (ft/s)')
        axes[i, 3].set_title(f'Spin {omega_str}: Speed vs t')
        axes[i, 3].grid(True)
        if i == n_spins - 1:
            axes[i, 3].set_xlabel('Time (s)')
    
    plt.tight_layout(rect=[0, 0, 1, 0.97])
    plt.show()    


def plot_position_vs_time(t_plot, states, title):
    """Plot x vs t, y vs t, z vs x, and speed vs time."""
    pos, vel = pde.get_pos_vel(states)
    speed = np.linalg.norm(vel, axis=0)
    
    fig, axes = plt.subplots(1, 4, figsize=(20, 4))
    fig.suptitle(title, fontsize=14)

    # x vs t
    axes[0].plot(t_plot, pos[0], 'o-', markersize=3)
    axes[0].axvline(t_plot[-1], color='r', linestyle='--', alpha=0.5, label=f'Impact: t={t_plot[-1]:.3f}s')
    axes[0].axhline(0, color='black', linewidth=2)
    axes[0].axhline(44, color='black', linewidth=2)
    axes[0].set_xlabel('Time (s)')
    axes[0].set_ylabel('x position (ft)')
    axes[0].set_title('x vs t')
    axes[0].grid(True)
    axes[0].legend()
    
    # y vs t
    axes[1].plot(t_plot, pos[1], 'o-', markersize=3)
    axes[1].axvline(t_plot[-1], color='r', linestyle='--', alpha=0.5, label=f'Impact: t={t_plot[-1]:.3f}s')
    axes[1].axhline(0, color='black', linewidth=2)
    axes[1].axhline(20, color='black', linewidth=2)
    axes[1].set_xlabel('Time (s)')
    axes[1].set_ylabel('y position (ft)')
    axes[1].set_title('y vs t')
    axes[1].grid(True)
    axes[1].legend()
    
    # z vs x
    axes[2].plot(pos[0], pos[2], 'o-', markersize=3)
    axes[2].axvline(0, color='black', linewidth=2)
    axes[2].axvline(44, color='black', linewidth=2)
    axes[2].plot([22, 22], [0, 3], color='red', linewidth=2)
    axes[2].set_xlabel('x position (ft)')
    axes[2].set_ylabel('z position (ft)')
    axes[2].set_title('z vs x')
    axes[2].grid(True)
    
    # Speed vs t
    axes[3].plot(t_plot, speed, 'o-', markersize=3, color='purple')
    axes[3].axvline(t_plot[-1], color='r', linestyle='--', alpha=0.5, label=f'Impact: t={t_plot[-1]:.3f}s')
    axes[3].set_xlabel('Time (s)')
    axes[3].set_ylabel('Speed (ft/s)')
    axes[3].set_title('Speed vs t')
    axes[3].grid(True)
    axes[3].legend()
    
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.show()