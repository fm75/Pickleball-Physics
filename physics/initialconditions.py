from dataclasses import dataclass
import numpy as np


@dataclass
class InitialConditions:
    """Initial position, velocity, and spin for a trajectory."""
    position: np.ndarray  # [x, y, z] in feet
    velocity: np.ndarray  # [vx, vy, vz] in fps
    omega: np.ndarray     # [ωx, ωy, ωz] angular velocity in rad/s


@dataclass
class Wind:
    """Wind velocity vector in fps."""
    vector: np.ndarray  # [x, y, z] in fps
    
    @classmethod
    def from_polar(cls, speed_mph, direction_deg, z_fps=0):
        """
        Create wind from polar coordinates relative to court.
        
        Args:
            speed_mph: Wind speed in mph
            direction_deg: Direction in degrees (0° = downwind along baseline/serving direction,
                          180° = upwind, 90°/270° = crosswinds)
            z_fps: Vertical wind component in fps (default 0)
        
        Returns:
            Wind object with cartesian vector in fps
        """
        speed_fps = speed_mph * 1.46667  # Convert mph to fps
        
        # Convert to radians
        theta = np.radians(direction_deg)
        
        # Convert to cartesian (x is along baseline, y is along sideline)
        x = -speed_fps * np.cos(theta)  # Negative because 0° is downwind (negative x)
        y = speed_fps * np.sin(theta)
        
        return cls(vector=np.array([x, y, z_fps]))
    
    @classmethod
    def from_cartesian(cls, x_fps, y_fps, z_fps=0):
        """Create wind from cartesian coordinates in fps."""
        return cls(vector=np.array([x_fps, y_fps, z_fps]))
    
    def to_polar(self):
        """
        Convert wind to polar coordinates.
        
        Returns:
            tuple: (speed_mph, direction_deg, z_fps)
        """
        x, y, z = self.vector
        speed_fps = np.sqrt(x**2 + y**2)
        speed_mph = speed_fps / 1.46667
        
        # Calculate direction
        direction_rad = np.arctan2(y, -x)  # Negative x because 0° is negative x direction
        direction_deg = np.degrees(direction_rad) % 360
        
        return (speed_mph, direction_deg, z)


def omega_from_axis_rate(axis, rate_rpm):
    """
    Create angular velocity vector from axis and spin rate.
    
    Parameters:
    - axis: np.array - unit vector for spin axis (will be normalized)
    - rate_rpm: float - spin rate in revolutions per minute
    
    Returns:
    - omega: angular velocity vector in rad/s
    """
    axis_normalized = axis / np.linalg.norm(axis)
    rate_rad_per_sec = rate_rpm * 2 * np.pi / 60
    return axis_normalized * rate_rad_per_sec


def axis_rate_from_omega(omega):
    """
    Extract spin axis and rate from angular velocity vector.
    
    Parameters:
    - omega: np.array - angular velocity vector in rad/s
    
    Returns:
    - axis: np.array - normalized spin axis vector
    - rate_rpm: float - spin rate in revolutions per minute
    """
    rate_rad_per_sec = np.linalg.norm(omega)
    rate_rpm = rate_rad_per_sec * 60 / (2 * np.pi)
    axis = omega / rate_rad_per_sec if rate_rad_per_sec > 0 else np.array([0, 0, 0])
    return axis, rate_rpm

