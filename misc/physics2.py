def plot_position_vs_time(t_plot, states, title):
    """Plot x, y, z position components vs time."""
    pos, vel = get_pos_vel(states)
    
    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    labels = ['x', 'y', 'z']
    fig.suptitle(title, fontsize=14)

    for i, (ax, label) in enumerate(zip(axes, labels)):
        ax.plot(t_plot, pos[i], 'o-', markersize=3)
        ax.axvline(t_plot[-1], color='r', linestyle='--', alpha=0.5, label=f'Impact: t={t_plot[-1]:.3f}s')
        ax.set_xlabel('Time (s)')
        ax.set_ylabel(f'{label} position (ft)')
        ax.set_title(f'{label} vs t')
        ax.grid(True)
        ax.legend()
    
    # plt.tight_layout()
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.show()
sba = area_from_radius(2.874/2, units='in')
lba = area_from_radius(2.972/2, units='in')

sbm = mass_in_slugs(22.1)
vulcan_pro = mass_in_slugs(25.91)
lbm = mass_in_slugs(26.5)
sba, lba, "sq ft", sbm, lbm, "slugs"
plot_position_vs_time(t_plot, states, f"Trajectory of a {ball.name} With a Coefficient of Drag {ball.C_d}")