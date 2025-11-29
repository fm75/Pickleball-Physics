from dataclasses import dataclass
import numpy as np


@dataclass
class TrajectorySegment:
    sol: object           # scipy solution object
    t0: float            # absolute start time of this segment (seconds)
    t_plot: np.ndarray   # absolute times (solver times + t0)
    states: np.ndarray   # state vectors at t_plot times [x, y, z, vx, vy, vz]
    apogee_time: float   # absolute time of apogee (from event detection)
    impact_time: float   # absolute time of impact (from event detection)
    
    def get_apogee(self):
        """Get apogee event data."""
        # Evaluate solution at apogee time (relative to segment start)
        t_rel = self.apogee_time - self.t0
        state = self.sol.sol(t_rel)
        return {
            'time': self.apogee_time,
            'position': state[0:3],
            'velocity': state[3:6]
        }
    
    def get_impact(self):
        """Get impact event data."""
        # Evaluate solution at impact time (relative to segment start)
        t_rel = self.impact_time - self.t0
        state = self.sol.sol(t_rel)
        return {
            'time': self.impact_time,
            'position': state[0:3],
            'velocity': state[3:6]
        }


@dataclass
class Trajectory:
    segments: list  # list of TrajectorySegment objects
    
    @property
    def t_combined(self):
        """Concatenate times from all segments."""
        return np.concatenate([seg.t_plot for seg in self.segments])
    
    @property
    def states_combined(self):
        """Concatenate states from all segments."""
        return np.concatenate([seg.states for seg in self.segments], axis=1)
    
    def get_apogees(self):
        """Get all apogee events from all segments."""
        return [seg.get_apogee() for seg in self.segments]
    
    def get_impacts(self):
        """Get all impact events from all segments."""
        return [seg.get_impact() for seg in self.segments]
