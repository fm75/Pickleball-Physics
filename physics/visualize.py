# physics/visualize.py
import numpy as np
import matplotlib.pyplot as plt


def plot_trajectories(trajectories, labels=None, show_events=True, show_court=True, figsize=(20, 5)):
    """
    Plot multiple trajectories with various views.
    
    Parameters:
    - trajectories: list of Trajectory objects
    - labels: list of labels for each trajectory (optional, will auto-generate if None)
    - show_events: whether to show apogee and impact markers
    - show_court: whether to show court markings
    - figsize: figure size tuple
    
    Coordinate system:
    - x: along the court (baseline to baseline, 0 to 44 ft)
    - y: across the court (sideline to sideline, 0 to 20 ft)
    - z: height
    """
    n_trajectories = len(trajectories)
    
    if labels is None:
        labels = [f"Trajectory {i+1}" for i in range(n_trajectories)]
    
    fig, axs = plt.subplots(1, 4, figsize=figsize)
    
    colors = plt.cm.tab10(np.linspace(0, 1, n_trajectories))
    
    for idx, (traj, label, color) in enumerate(zip(trajectories, labels, colors)):
        # Get combined time and states
        t = traj.t_combined
        states = traj.states_combined
        x, y, z = states[0], states[1], states[2]
        vx, vy, vz = states[3], states[4], states[5]
        speed = np.sqrt(vx**2 + vy**2 + vz**2)
        
        # Plot x vs t
        axs[0].plot(t, x, label=label, color=color)
        axs[0].set_xlabel('Time (s)')
        axs[0].set_ylabel('x (ft)')
        axs[0].set_title('x vs t')
        axs[0].grid(True)
        
        # Plot y vs t
        axs[1].plot(t, y, color=color)
        axs[1].set_xlabel('Time (s)')
        axs[1].set_ylabel('y (ft)')
        axs[1].set_title('y vs t')
        axs[1].grid(True)
        
        # Plot z vs x (trajectory view - side view along length of court)
        axs[2].plot(x, z, color=color)
        axs[2].set_xlabel('x (ft)')
        axs[2].set_ylabel('z (ft)')
        axs[2].set_title('z vs x (Trajectory)')
        axs[2].grid(True)
        
        # Plot speed vs t
        axs[3].plot(t, speed, color=color)
        axs[3].set_xlabel('Time (s)')
        axs[3].set_ylabel('Speed (ft/s)')
        axs[3].set_title('Speed vs t')
        axs[3].grid(True)
        
        # Add event markers if requested
        if show_events:
            apogees = traj.get_apogees()
            impacts = traj.get_impacts()

            for apogee in apogees:
                t_apogee = apogee['time']
                pos_apogee = apogee['position']
                vel_apogee = apogee['velocity']
                speed_apogee = np.linalg.norm(vel_apogee)

                axs[0].scatter(t_apogee, pos_apogee[0], color=color, marker='^', s=100, zorder=5, 
                               label='Apogee' if idx == 0 and apogee == apogees[0] else '')

                # axs[0].scatter(t_apogee, pos_apogee[0], color=color, marker='^', s=100, zorder=5)
                axs[1].scatter(t_apogee, pos_apogee[1], color=color, marker='^', s=100, zorder=5)
                axs[2].scatter(pos_apogee[0], pos_apogee[2], color=color, marker='^', s=100, zorder=5)
                axs[3].scatter(t_apogee, speed_apogee, color=color, marker='^', s=100, zorder=5)
            
            for impact in impacts:
                t_impact = impact['time']
                pos_impact = impact['position']
                vel_impact = impact['velocity']
                speed_impact = np.linalg.norm(vel_impact)

                axs[0].scatter(t_impact, pos_impact[0], color=color, marker='o', s=100, zorder=5,
                               label='Impact' if idx == 0 and impact == impacts[0] else '')           

                # axs[0].scatter(t_impact, pos_impact[0], color=color, marker='o', s=100, zorder=5)
                axs[1].scatter(t_impact, pos_impact[1], color=color, marker='o', s=100, zorder=5)
                axs[2].scatter(pos_impact[0], pos_impact[2], color=color, marker='o', s=100, zorder=5)
                axs[3].scatter(t_impact, speed_impact, color=color, marker='o', s=100, zorder=5)
    
    # Add court markings if requested
    if show_court:
        # Court dimensions
        net_x = 22  # net position along length
        nvz_near = 15  # NVZ near side
        nvz_far = 29   # NVZ far side
        baseline_near = 0
        baseline_far = 44
        sideline_right = 0
        sideline_left = 20
        centerline_y = 10  # centerline across width
        net_height = 3  # ft
        
        # x vs t: show baselines, net, and NVZ as horizontal lines
        axs[0].axhline(y=baseline_near, color='black', linestyle='-', linewidth=2, alpha=0.7)
        axs[0].axhline(y=baseline_far, color='black', linestyle='-', linewidth=2, alpha=0.7)
        axs[0].axhline(y=net_x, color='red', linestyle='-', linewidth=2, alpha=0.7)
        axs[0].axhline(y=nvz_near, color='orange', linestyle='--', linewidth=1.5, alpha=0.6)
        axs[0].axhline(y=nvz_far, color='orange', linestyle='--', linewidth=1.5, alpha=0.6)
        
        # y vs t: show sidelines and centerline as horizontal lines
        axs[1].axhline(y=sideline_left, color='gray', linestyle='--', linewidth=1, alpha=0.5)
        axs[1].axhline(y=sideline_right, color='gray', linestyle='--', linewidth=1, alpha=0.5)
        axs[1].axhline(y=centerline_y, color='blue', linestyle=':', linewidth=1, alpha=0.5)
        
        # z vs x: show baselines, net (with height), NVZ, and ground
        line_mark = [-0.1, 0.0]
        axs[2].axhline(y=0, color='brown', linestyle='-', linewidth=2, alpha=0.7)  # ground
        # axs[2].plot([baseline_near, baseline_near], [0, 0.1], color='black', linestyle='-', linewidth=3, alpha=0.7)
        # axs[2].plot([baseline_far,  baseline_far],  [0, 0.1], color='black', linestyle='-', linewidth=3, alpha=0.7)
        # axs[2].plot([nvz_near, nvz_near], [0, 0.1], color='orange', linestyle='-', linewidth=3, alpha=0.7)
        # axs[2].plot([nvz_far,  nvz_far],  [0, 0.1], color='orange', linestyle='-', linewidth=3, alpha=0.7)
        axs[2].plot([baseline_near, baseline_near], line_mark, color='black', linestyle='-', linewidth=3, alpha=0.7)
        axs[2].plot([baseline_far,  baseline_far],  line_mark, color='black', linestyle='-', linewidth=3, alpha=0.7)
        axs[2].plot([nvz_near, nvz_near], line_mark, color='orange', linestyle='-', linewidth=3, alpha=0.7)
        axs[2].plot([nvz_far,  nvz_far],  line_mark, color='orange', linestyle='-', linewidth=3, alpha=0.7)
        axs[2].plot([net_x, net_x], [0, net_height], color='red', linestyle='-', linewidth=3, alpha=0.7)
    
    # Add legend to first plot
    axs[0].legend()
    
    plt.tight_layout()
    plt.show()


# 3-D version

from mpl_toolkits.mplot3d import Axes3D

def plot_trajectories_3d(trajectories, labels=None, show_events=True, show_court=True, figsize=(12, 10)):
    """
    Plot multiple trajectories in 3D.
    
    Parameters:
    - trajectories: list of Trajectory objects
    - labels: list of labels for each trajectory (optional, will auto-generate if None)
    - show_events: whether to show apogee and impact markers
    - show_court: whether to show court markings
    - figsize: figure size tuple
    
    Coordinate system:
    - x: along the court (baseline to baseline, 0 to 44 ft)
    - y: across the court (sideline to sideline, 0 to 20 ft)
    - z: height
    """
    n_trajectories = len(trajectories)
    
    if labels is None:
        labels = [f"Trajectory {i+1}" for i in range(n_trajectories)]
    
    fig = plt.figure(figsize=figsize)
    ax = fig.add_subplot(111, projection='3d')
    ax.set_box_aspect([44, 20, 10])
    
    colors = plt.cm.tab10(np.linspace(0, 1, n_trajectories))
    
    for idx, (traj, label, color) in enumerate(zip(trajectories, labels, colors)):
        # Get combined time and states
        states = traj.states_combined
        x, y, z = states[0], states[1], states[2]
        
        # Plot trajectory
        ax.plot(x, y, z, label=label, color=color, linewidth=2)
        
        # Add event markers if requested
        if show_events:
            apogees = traj.get_apogees()
            impacts = traj.get_impacts()
            
            for apogee in apogees:
                pos = apogee['position']
                ax.scatter(pos[0], pos[1], pos[2], color=color, marker='^', s=150, 
                          edgecolors='black', linewidth=1, zorder=5,
                          label='Apogee' if idx == 0 and apogee == apogees[0] else '')
            
            for impact in impacts:
                pos = impact['position']
                ax.scatter(pos[0], pos[1], pos[2], color=color, marker='o', s=150,
                          edgecolors='black', linewidth=1, zorder=5,
                          label='Impact' if idx == 0 and impact == impacts[0] else '')
    
    # Add court markings if requested
    if show_court:
        # Court dimensions
        net_x = 22
        nvz_near = 15
        nvz_far = 29
        baseline_near = 0
        baseline_far = 44
        sideline_right = 0
        sideline_left = 20
        centerline_y = 10
        net_height = 3
        
        # Draw court outline on ground (z=0)
        court_x = [baseline_near, baseline_far, baseline_far, baseline_near, baseline_near]
        court_y = [sideline_right, sideline_right, sideline_left, sideline_left, sideline_right]
        court_z = [0, 0, 0, 0, 0]
        ax.plot(court_x, court_y, court_z, 'k-', linewidth=2, alpha=0.7)
        
        # Draw net
        net_y_coords = [sideline_right, sideline_left]
        net_x_coords = [net_x, net_x]
        # Net posts
        ax.plot([net_x, net_x], [sideline_right, sideline_right], [0, net_height], 'r-', linewidth=3, alpha=0.7)
        ax.plot([net_x, net_x], [sideline_left, sideline_left], [0, net_height], 'r-', linewidth=3, alpha=0.7)
        # Net top
        ax.plot([net_x, net_x], net_y_coords, [net_height, net_height], 'r-', linewidth=3, alpha=0.7)
        
        # Draw NVZ lines
        ax.plot([nvz_near, nvz_near], [sideline_right, sideline_left], [0, 0], 
                color='orange', linestyle='--', linewidth=2, alpha=0.6)
        ax.plot([nvz_far, nvz_far], [sideline_right, sideline_left], [0, 0], 
                color='orange', linestyle='--', linewidth=2, alpha=0.6)
        
        # Draw centerline
        ax.plot([baseline_near, baseline_far], [centerline_y, centerline_y], [0, 0], 
                'b:', linewidth=1.5, alpha=0.6)
    
    # Labels and formatting
    ax.set_xlabel('x (ft) - Length')
    ax.set_ylabel('y (ft) - Width')
    ax.set_zlabel('z (ft) - Height')
    ax.set_title('3D Trajectory View')
    ax.legend()
    
    # Set viewing angle for better perspective
    ax.view_init(elev=20, azim=225)
    
    plt.tight_layout()
    plt.show()



def plot_trajectories_on_colored_court(trajectories, labels=None, show_events=True, 
                                       nvz_color='lightblue', court_color='green', 
                                       ob_color='gray', line_color='black', 
                                       elev=15, azim=210, figsize=(12, 10)):
    """
    Plot multiple trajectories in 3D with colored court zones.
    
    Parameters:
    - trajectories: list of Trajectory objects
    - labels: list of labels for each trajectory (optional, will auto-generate if None)
    - show_events: whether to show apogee and impact markers
    - nvz_color: color for non-volley zones (default 'lightblue')
    - court_color: color for main court (default 'green')
    - ob_color: color for out of bounds (default 'gray')
    - elev: elevation angle for 3D view (default 15)
    - azim: azimuth angle for 3D view (default 210)
    - figsize: figure size tuple
    """
    n_trajectories = len(trajectories)
    
    if labels is None:
        labels = [f"Trajectory {i+1}" for i in range(n_trajectories)]
    
    fig = plt.figure(figsize=figsize)
    ax = fig.add_subplot(111, projection='3d')
    ax.set_box_aspect([44, 20, 10])
    
    colors = plt.cm.tab10(np.linspace(0, 1, n_trajectories))
    
    # Court dimensions
    net_x = 22
    nvz_near = 15
    nvz_far = 29
    baseline_near = 0
    baseline_far = 44
    sideline_right = 0
    sideline_left = 20
    centerline_y = 10
    net_height = 3
    
    # Draw colored court zones first (so trajectories appear on top)
    z_surface = 0.01  # Slightly above ground to avoid z-fighting
    
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    
    # OB area as large rectangle
    ob_extend = 10
    verts_ob = [list(zip(
        [baseline_near - ob_extend, baseline_far + ob_extend, baseline_far + ob_extend, baseline_near - ob_extend],
        [sideline_right - ob_extend, sideline_right - ob_extend, sideline_left + ob_extend, sideline_left + ob_extend],
        [0, 0, 0, 0]
    ))]
    ax.add_collection3d(Poly3DCollection(verts_ob, facecolors=ob_color, alpha=0.3, edgecolors=None))
    
    # Main court (non-NVZ areas)
    # Near side court
    verts_court_near = [list(zip(
        [baseline_near, nvz_near, nvz_near, baseline_near],
        [sideline_right, sideline_right, sideline_left, sideline_left],
        [z_surface, z_surface, z_surface, z_surface]
    ))]
    ax.add_collection3d(Poly3DCollection(verts_court_near, facecolors=court_color, alpha=0.5, edgecolors=None))
    
    # Far side court
    verts_court_far = [list(zip(
        [nvz_far, baseline_far, baseline_far, nvz_far],
        [sideline_right, sideline_right, sideline_left, sideline_left],
        [z_surface, z_surface, z_surface, z_surface]
    ))]
    ax.add_collection3d(Poly3DCollection(verts_court_far, facecolors=court_color, alpha=0.5, edgecolors=None))
    
    # NVZ zones
    verts_nvz = [list(zip(
        [nvz_near, nvz_far, nvz_far, nvz_near],
        [sideline_right, sideline_right, sideline_left, sideline_left],
        [z_surface, z_surface, z_surface, z_surface]
    ))]
    ax.add_collection3d(Poly3DCollection(verts_nvz, facecolors=nvz_color, alpha=0.5, edgecolors=None))
    
    # Draw court lines (black for visibility)
    line_width = 4
    
    # Court outline
    court_x = [baseline_near, baseline_far, baseline_far, baseline_near, baseline_near]
    court_y = [sideline_right, sideline_right, sideline_left, sideline_left, sideline_right]
    court_z = [z_surface, z_surface, z_surface, z_surface, z_surface]
    ax.plot(court_x, court_y, court_z, line_color, linewidth=line_width, alpha=1.0)
    
    # Net
    ax.plot([net_x, net_x], [-1, -1], [0, net_height], 'r-', linewidth=4, alpha=0.9)
    ax.plot([net_x, net_x], [21, 21], [0, net_height], 'r-', linewidth=4, alpha=0.9)
    ax.plot([net_x, net_x], [-1, 21], [net_height, net_height], 'r-', linewidth=4, alpha=0.9)
    
    # NVZ lines
    ax.plot([nvz_near, nvz_near], [sideline_right, sideline_left], [z_surface, z_surface], 
            line_color, linewidth=line_width, alpha=1.0)
    ax.plot([nvz_far, nvz_far], [sideline_right, sideline_left], [z_surface, z_surface], 
            line_color, linewidth=line_width, alpha=1.0)
    
    # Centerline
    ax.plot([baseline_near, nvz_near], [centerline_y, centerline_y], [z_surface, z_surface], 
            line_color, linewidth=line_width, alpha=1.0)
    ax.plot([baseline_far, nvz_far], [centerline_y, centerline_y], [z_surface, z_surface], 
            line_color, linewidth=line_width, alpha=1.0)
    
    # Plot trajectories
    for idx, (traj, label, color) in enumerate(zip(trajectories, labels, colors)):
        states = traj.states_combined
        x, y, z = states[0], states[1], states[2]
        
        ax.plot(x, y, z, label=label, color=color, linewidth=2)
        
        if show_events:
            apogees = traj.get_apogees()
            impacts = traj.get_impacts()
            
            for apogee in apogees:
                pos = apogee['position']
                ax.scatter(pos[0], pos[1], pos[2], color=color, marker='^', s=150, 
                          edgecolors='black', linewidth=1, zorder=5,
                          label='Apogee' if idx == 0 and apogee == apogees[0] else '')
            
            for impact in impacts:
                pos = impact['position']
                ax.scatter(pos[0], pos[1], pos[2], color=color, marker='o', s=150,
                          edgecolors='black', linewidth=1, zorder=5,
                          label='Impact' if idx == 0 and impact == impacts[0] else '')
    
    # Labels and formatting
    ax.set_xlabel('x (ft) - Length')
    ax.set_ylabel('y (ft) - Width')
    ax.set_zlabel('z (ft) - Height')
    ax.set_title('3D Trajectory View with Court')
    ax.legend()
    ax.view_init(elev=elev, azim=azim)
    
    plt.tight_layout()
    plt.show()


# plotly version
# Add to physics/visualize.py

import plotly.graph_objects as go
import numpy as np

def plot_trajectories_3d_interactive(trajectories, labels=None, show_events=True,
                                    nvz_color='lightblue', court_color='green',
                                    ob_color='lightgray', line_color='black',
                                    camera_x=1.5, camera_y=-1.5, camera_z=0.5,
                                    center_x=22, center_y=10, center_z=0):

    """
    Plot multiple trajectories in interactive 3D using Plotly.
    
    Parameters:
    - trajectories: list of Trajectory objects
    - labels: list of labels for each trajectory (optional, will auto-generate if None)
    - show_events: whether to show apogee and impact markers
    - nvz_color: color for non-volley zones (default 'lightblue')
    - court_color: color for main court (default 'green')
    - ob_color: color for out of bounds (default 'lightgray')
    - line_color: color for court lines (default 'black')
    """
    n_trajectories = len(trajectories)
    
    if labels is None:
        labels = [f"Trajectory {i+1}" for i in range(n_trajectories)]
    
    # Court dimensions
    net_x = 22
    nvz_near = 15
    nvz_far = 29
    baseline_near = 0
    baseline_far = 44
    sideline_right = 0
    sideline_left = 20
    centerline_y = 10
    net_height = 3
    
    fig = go.Figure()
    
    # Draw court surfaces
    z_surface = 0.01
    
    # OB area
    ob_extend = 10
    fig.add_trace(go.Mesh3d(
        x=[baseline_near - ob_extend, baseline_far + ob_extend, baseline_far + ob_extend, baseline_near - ob_extend],
        y=[sideline_right - ob_extend, sideline_right - ob_extend, sideline_left + ob_extend, sideline_left + ob_extend],
        z=[0, 0, 0, 0],
        i=[0, 0], j=[1, 2], k=[2, 3],
        color=ob_color,
        opacity=0.3,
        showlegend=False,
        hoverinfo='skip'
    ))
    
    # Near court (non-NVZ)
    fig.add_trace(go.Mesh3d(
        x=[baseline_near, nvz_near, nvz_near, baseline_near],
        y=[sideline_right, sideline_right, sideline_left, sideline_left],
        z=[z_surface, z_surface, z_surface, z_surface],
        i=[0, 0], j=[1, 2], k=[2, 3],
        color=court_color,
        opacity=0.5,
        showlegend=False,
        hoverinfo='skip'
    ))
    
    # Far court (non-NVZ)
    fig.add_trace(go.Mesh3d(
        x=[nvz_far, baseline_far, baseline_far, nvz_far],
        y=[sideline_right, sideline_right, sideline_left, sideline_left],
        z=[z_surface, z_surface, z_surface, z_surface],
        i=[0, 0], j=[1, 2], k=[2, 3],
        color=court_color,
        opacity=0.5,
        showlegend=False,
        hoverinfo='skip'
    ))
    
    # NVZ zones
    fig.add_trace(go.Mesh3d(
        x=[nvz_near, nvz_far, nvz_far, nvz_near],
        y=[sideline_right, sideline_right, sideline_left, sideline_left],
        z=[z_surface, z_surface, z_surface, z_surface],
        i=[0, 0], j=[1, 2], k=[2, 3],
        color=nvz_color,
        opacity=0.5,
        showlegend=False,
        hoverinfo='skip'
    ))
    
    # Court lines
    # Court outline
    fig.add_trace(go.Scatter3d(
        x=[baseline_near, baseline_far, baseline_far, baseline_near, baseline_near],
        y=[sideline_right, sideline_right, sideline_left, sideline_left, sideline_right],
        z=[z_surface, z_surface, z_surface, z_surface, z_surface],
        mode='lines',
        line=dict(color=line_color, width=6),
        showlegend=False,
        hoverinfo='skip'
    ))
    
    # Net posts and top
    fig.add_trace(go.Scatter3d(
        x=[net_x, net_x], y=[-1, -1], z=[0, net_height],
        mode='lines', line=dict(color='red', width=6),
        showlegend=False, hoverinfo='skip'
    ))
    fig.add_trace(go.Scatter3d(
        x=[net_x, net_x], y=[21, 21], z=[0, net_height],
        mode='lines', line=dict(color='red', width=6),
        showlegend=False, hoverinfo='skip'
    ))
    fig.add_trace(go.Scatter3d(
        x=[net_x, net_x], y=[-1, 21], z=[net_height, net_height],
        mode='lines', line=dict(color='red', width=6),
        showlegend=False, hoverinfo='skip'
    ))
    
    # NVZ lines
    fig.add_trace(go.Scatter3d(
        x=[nvz_near, nvz_near], y=[sideline_right, sideline_left], z=[z_surface, z_surface],
        mode='lines', line=dict(color=line_color, width=6),
        showlegend=False, hoverinfo='skip'
    ))
    fig.add_trace(go.Scatter3d(
        x=[nvz_far, nvz_far], y=[sideline_right, sideline_left], z=[z_surface, z_surface],
        mode='lines', line=dict(color=line_color, width=6),
        showlegend=False, hoverinfo='skip'
    ))
    
    # Centerlines
    fig.add_trace(go.Scatter3d(
        x=[baseline_near, nvz_near], y=[centerline_y, centerline_y], z=[z_surface, z_surface],
        mode='lines', line=dict(color=line_color, width=6),
        showlegend=False, hoverinfo='skip'
    ))
    fig.add_trace(go.Scatter3d(
        x=[nvz_far, baseline_far], y=[centerline_y, centerline_y], z=[z_surface, z_surface],
        mode='lines', line=dict(color=line_color, width=6),
        showlegend=False, hoverinfo='skip'
    ))
    
    # Plot trajectories
    colors_list = ['blue', 'orange', 'green', 'red', 'purple', 'brown', 'pink', 'gray', 'olive', 'cyan']
    
    for idx, (traj, label) in enumerate(zip(trajectories, labels)):
        color = colors_list[idx % len(colors_list)]
        states = traj.states_combined
        x, y, z = states[0], states[1], states[2]
        
        # Trajectory line
        fig.add_trace(go.Scatter3d(
            x=x, y=y, z=z,
            mode='lines',
            line=dict(color=color, width=4),
            name=label
        ))
        
        if show_events:
            apogees = traj.get_apogees()
            impacts = traj.get_impacts()
            
            # Apogees
            apogee_x = [a['position'][0] for a in apogees]
            apogee_y = [a['position'][1] for a in apogees]
            apogee_z = [a['position'][2] for a in apogees]
            
            fig.add_trace(go.Scatter3d(
                x=apogee_x, y=apogee_y, z=apogee_z,
                mode='markers',
                marker=dict(size=8, color=color, symbol='diamond', line=dict(color='black', width=1)),
                name=f'{label} - Apogee' if idx == 0 else None,
                showlegend=(idx == 0),
                hovertemplate='Apogee<br>x: %{x:.2f} ft<br>y: %{y:.2f} ft<br>z: %{z:.2f} ft'
            ))
            
            # Impacts
            impact_x = [i['position'][0] for i in impacts]
            impact_y = [i['position'][1] for i in impacts]
            impact_z = [i['position'][2] for i in impacts]
            
            fig.add_trace(go.Scatter3d(
                x=impact_x, y=impact_y, z=impact_z,
                mode='markers',
                marker=dict(size=8, color=color, symbol='circle', line=dict(color='black', width=1)),
                name=f'{label} - Impact' if idx == 0 else None,
                showlegend=(idx == 0),
                hovertemplate='Impact<br>x: %{x:.2f} ft<br>y: %{y:.2f} ft<br>z: %{z:.2f} ft'
            ))
    
    # Layout
    fig.update_layout(
        scene=dict(
            xaxis=dict(title='x (ft) - Length', range=[baseline_near - ob_extend, baseline_far + ob_extend]),
            yaxis=dict(title='y (ft) - Width', range=[sideline_right - ob_extend, sideline_left + ob_extend]),
            zaxis=dict(title='z (ft) - Height', range=[0, 15]),
            aspectmode='manual',
            aspectratio=dict(x=44, y=20, z=10),
            camera=dict(
                eye=dict(x=camera_x, y=camera_y, z=camera_z),
                center=dict(x=center_x, y=center_y, z=center_z),
                up=dict(x=0, y=0, z=1)
            )
        ),
        title='Interactive 3D Trajectory View',
        showlegend=True,
        hovermode='closest'
    )
    
    fig.show()


