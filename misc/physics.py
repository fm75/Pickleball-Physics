#!/usr/bin/env python
# coding: utf-8

# # Let Claude help with some classical physics
# 

# In[ ]:


# Euler Method:

import numpy as np
import matplotlib.pyplot as plt

# Parameters
g = 32.2  # ft/s^2
k = 0.0045  # 1/ft

# Initial conditions
x0, y0 = 0, 16  # feet
vx0, vy0 = 0, 0  # ft/s

# Time parameters
dt = 0.01  # time step (seconds)
t_max = 10  # maximum time (seconds)

# Arrays to store results
t = np.arange(0, t_max, dt)
x = np.zeros_like(t)
y = np.zeros_like(t)
vx = np.zeros_like(t)
vy = np.zeros_like(t)

# Set initial conditions
x[0], y[0] = x0, y0
vx[0], vy[0] = vx0, vy0

# Euler integration
for i in range(len(t) - 1):
    v = np.sqrt(vx[i]**2 + vy[i]**2)
    ax = -k * v * vx[i]
    ay = -g - k * v * vy[i]

    vx[i+1] = vx[i] + ax * dt
    vy[i+1] = vy[i] + ay * dt
    x[i+1] = x[i] + vx[i] * dt
    y[i+1] = y[i] + vy[i] * dt

    # Stop if ball hits ground
    if y[i+1] < 0:
        t = t[:i+2]
        x = x[:i+2]
        y = y[:i+2]
        break

# plt.plot(x, y)

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(x[::10], y[::10], 'o')
plt.xlabel('Distance (ft)')
plt.ylabel('Height (ft)')
plt.title('Baseball Trajectory')
plt.grid(True)

plt.subplot(1, 2, 2)
plt.plot(t[::10], y[::10], 'o')
plt.xlabel('Time (s)')
plt.ylabel('Height (ft)')
plt.title('Height vs Time')
plt.grid(True)

plt.tight_layout()
plt.show()


# I want to model the flight of a baseball. Initially I can restrict the problem to two dimensions. What are the equations of motion for a ball in flight including using a coefficient for wind resistance?
# If possible, can the math be rendering in Markdown with LaTex?
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Great question! Modeling baseball flight is a classic physics problem that gets interesting when you add air resistance.
# 
# For a 2D model, you'll have position coordinates $(x, y)$ and velocity components $(v_x, v_y)$. The forces acting on the ball are:
# - Gravity (downward)
# - Air resistance (opposing the velocity)
# 
# For air resistance, we typically use a drag force proportional to velocity squared:
# 
# $$F_{\text{drag}} = -\frac{1}{2} C_d \rho A v^2$$
# 
# where $C_d$ is the drag coefficient, $\rho$ is air density, $A$ is the cross-sectional area, and $v$ is the speed.
# 
# This gives us the equations of motion:
# 
# $$m \frac{dv_x}{dt} = -\frac{1}{2} C_d \rho A v \cdot v_x$$
# 
# $$m \frac{dv_y}{dt} = -mg - \frac{1}{2} C_d \rho A v \cdot v_y$$
# 
# where $v = \sqrt{v_x^2 + v_y^2}$ is the speed.
# 
# These are often simplified by defining a drag coefficient $k = \frac{1}{2} C_d \rho A / m$.
# 
# Does this match what you were looking for? Would you like to discuss how to solve these equations numerically, or would you prefer to explore the physics behind them first?

# #### Notes about LaTeX
# 
# The model needed to be restarted so that I could set:
# 
# > USE_KATEX to 1
# 
# in the environment.
# 
# Copy the math from the reply into a Note (markdown) cell.
# 
# Mostly this involved the following transform
# > $x$ -> \\(x\\)
# 
# Manually transforming into LaTeX compatible with markdown was time consuming.

# For a 2D model, you'll have position coordinates \((x, y)\) and velocity components \((v_x, v_y)\). The forces acting on the ball are:
# 
# Gravity (downward)
# - Air resistance (opposing the velocity)
# - For air resistance, we typically use a drag force proportional to velocity squared:
# 
# $$F_{\text{drag}} = -\frac{1}{2} C_d \rho A v^2$$
# 
# where \(C_d\) is the drag coefficient, \(rho\) is air density, \(A\) is the cross-sectional area, and \(v\) is the speed.
# 
# This gives us the equations of motion:
# 
# $$m \frac{dv_x}{dt} = -\frac{1}{2} C_d \rho A v \cdot v_x$$
# 
# $$m \frac{dv_y}{dt} = -mg - \frac{1}{2} C_d \rho A v \cdot v_y$$
# 
# where \(v = \sqrt{v_x^2 + v_y^2}\) is the speed.
# 
# These are often simplified by defining a drag coefficient \(k = \frac{1}{2} C_d \rho A / m\).

# What is a good estimate of the coefficient of drag for a baseball? For distances, let's use feet. For air density, let's use standard temperature and pressure. Please create a table with the values for C_d, rho, A and m.
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Here are typical values for a baseball in flight:
# 
# | Parameter | Value | Units |
# |-----------|-------|-------|
# | $C_d$ | 0.3 - 0.5 | dimensionless |
# | $\rho$ | 0.00237 | slug/ft³ |
# | $A$ | 0.0297 | ft² |
# | $m$ | 0.00313 | slug |
# 
# Some notes:
# - The drag coefficient $C_d$ for a baseball varies with speed (due to the transition between laminar and turbulent flow). A value around 0.4 is reasonable for typical pitch speeds.
# - Air density at standard conditions (59°F, sea level) is about 0.00237 slug/ft³
# - Baseball diameter is about 2.9 inches, giving $A = \pi r^2 \approx 0.0297$ ft²
# - Baseball mass is about 5.125 ounces = 0.00313 slug
# 
# This gives a simplified drag parameter $k = \frac{1}{2} C_d \rho A / m \approx 0.0045$ ft⁻¹ (using $C_d = 0.4$).
# 
# Would you like to use these values to set up a numerical solution, or would you like to discuss any of these parameters further?

# #### The AI assisant did a great job of building a table and providing notes.
# I made one attempt to keep both the table and the LaTeX, unsuccessfully.

# Here are typical values for a baseball in flight:
# 
# Parameter	Value	Units
# 
# \(C_d\)	0.3 - 0.5	dimensionless
# 
# \(\rho\)	0.00237	slug/ft³
# 
# \(A\)	0.0297	ft²
# 
# \(m\)	0.00313	slug
# 
# Some notes:
# 
# The drag coefficient \(C_d\) for a baseball varies with speed (due to the transition between laminar and turbulent flow). A value around 0.4 is reasonable for typical pitch speeds.
# Air density at standard conditions (59°F, sea level) is about 0.00237 slug/ft³
# Baseball diameter is about 2.9 inches, giving \(A = \pi r^2 \approx 0.0297\) ft²
# Baseball mass is about 5.125 ounces = 0.00313 slug
# This gives a simplified drag parameter \(k = \frac{1}{2} C_d \rho A / m \approx 0.0045\) ft⁻¹ (using \(C_d = 0.4\)).
# 
# Would you like to use these values to set up a numerical solution, or would you like to discuss any of these parameters further?

# ## Numerical Solutions using numpy

# Let's set up a numerical solution using numpy. We will want to be able to set the initial position and velocity.
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Great! To set up a numerical solution, you'll need to solve the system of differential equations. A good approach is to use Euler's method or a more sophisticated integrator.
# 
# Here's the structure you'll want:
# 
# 1. Define your initial conditions: position $(x_0, y_0)$ and velocity $(v_{x0}, v_{y0})$
# 2. Create a function that calculates the accelerations at each time step
# 3. Use a time-stepping loop to update position and velocity
# 
# For the acceleration function, you'll need:
# ```python
# def acceleration(vx, vy, k, g):
#     v = np.sqrt(vx**2 + vy**2)
#     ax = -k * v * vx
#     ay = -g - k * v * vy
#     return ax, ay
# ```
# 
# Would you like to try writing the time-stepping loop yourself, or would you like me to show you how to structure it? Also, do you want to use a simple Euler method or would you prefer to use scipy's ODE solver?

# I want to use the Euler approach because it is easier to explain. Separately, I want do use the ODE solver. Structure it for me. I am impatient and don't want to spend time debugging.
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# I'll provide both approaches for you since you explicitly asked for the code.
# 
# **Euler Method:**
# 
# ```python
# import numpy as np
# import matplotlib.pyplot as plt
# 
# # Parameters
# g = 32.2  # ft/s^2
# k = 0.0045  # 1/ft
# 
# # Initial conditions
# x0, y0 = 0, 3  # feet
# vx0, vy0 = 100, 80  # ft/s
# 
# # Time parameters
# dt = 0.01  # time step (seconds)
# t_max = 10  # maximum time (seconds)
# 
# # Arrays to store results
# t = np.arange(0, t_max, dt)
# x = np.zeros_like(t)
# y = np.zeros_like(t)
# vx = np.zeros_like(t)
# vy = np.zeros_like(t)
# 
# # Set initial conditions
# x[0], y[0] = x0, y0
# vx[0], vy[0] = vx0, vy0
# 
# # Euler integration
# for i in range(len(t) - 1):
#     v = np.sqrt(vx[i]**2 + vy[i]**2)
#     ax = -k * v * vx[i]
#     ay = -g - k * v * vy[i]
#     
#     vx[i+1] = vx[i] + ax * dt
#     vy[i+1] = vy[i] + ay * dt
#     x[i+1] = x[i] + vx[i] * dt
#     y[i+1] = y[i] + vy[i] * dt
#     
#     # Stop if ball hits ground
#     if y[i+1] < 0:
#         t = t[:i+2]
#         x = x[:i+2]
#         y = y[:i+2]
#         break
# 
# plt.plot(x, y)
# plt.xlabel('Distance (ft)')
# plt.ylabel('Height (ft)')
# plt.title('Baseball Trajectory (Euler Method)')
# plt.grid(True)
# plt.show()
# ```
# 
# **ODE Solver (scipy):**
# 
# ```python
# from scipy.integrate import solve_ivp
# 
# # Parameters
# g = 32.2
# k = 0.0045
# 
# # Initial conditions
# x0, y0 = 0, 3
# vx0, vy0 = 100, 80
# 
# def derivatives(t, state):
#     x, y, vx, vy = state
#     v = np.sqrt(vx**2 + vy**2)
#     ax = -k * v * vx
#     ay = -g - k * v * vy
#     return [vx, vy, ax, ay]
# 
# def hit_ground(t, state):
#     return state[1]  # y position
# 
# hit_ground.terminal = True
# hit_ground.direction = -1
# 
# # Solve
# sol = solve_ivp(derivatives, [0, 10], [x0, y0, vx0, vy0], 
#                 events=hit_ground, dense_output=True, max_step=0.01)
# 
# # Plot
# t_plot = np.linspace(0, sol.t[-1], 1000)
# states = sol.sol(t_plot)
# 
# plt.plot(states[0], states[1])
# plt.xlabel('Distance (ft)')
# plt.ylabel('Height (ft)')
# plt.title('Baseball Trajectory (ODE Solver)')
# plt.grid(True)
# plt.show()
# ```
# 
# Both should give you similar trajectories. The ODE solver is more accurate and handles the "ground collision" event more elegantly. Try them out and let me know if you want to adjust any parameters!

# #### Euler - first cut - line plot

# In[ ]:


# Euler Method:

import numpy as np
import matplotlib.pyplot as plt

# Parameters
g = 32.2  # ft/s^2
k = 0.0045  # 1/ft

# Initial conditions
x0, y0 = 0, 16  # feet
vx0, vy0 = 0, 0  # ft/s

# Time parameters
dt = 0.01  # time step (seconds)
t_max = 10  # maximum time (seconds)

# Arrays to store results
t = np.arange(0, t_max, dt)
x = np.zeros_like(t)
y = np.zeros_like(t)
vx = np.zeros_like(t)
vy = np.zeros_like(t)

# Set initial conditions
x[0], y[0] = x0, y0
vx[0], vy[0] = vx0, vy0

# Euler integration
for i in range(len(t) - 1):
    v = np.sqrt(vx[i]**2 + vy[i]**2)
    ax = -k * v * vx[i]
    ay = -g - k * v * vy[i]

    vx[i+1] = vx[i] + ax * dt
    vy[i+1] = vy[i] + ay * dt
    x[i+1] = x[i] + vx[i] * dt
    y[i+1] = y[i] + vy[i] * dt

    # Stop if ball hits ground
    if y[i+1] < 0:
        t = t[:i+2]
        x = x[:i+2]
        y = y[:i+2]
        break

plt.plot(x, y)
plt.xlabel('Distance (ft)')
plt.ylabel('Height (ft)')
plt.title('Baseball Trajectory (Euler Method)')
plt.grid(True)
plt.show()


# That is great. I would like to change to a point plot showing the position every 100 milliseconds.
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# To create a point plot showing positions every 100 milliseconds, you can modify the plotting section. Since your data is sampled at `dt = 0.01` seconds (10 ms), you'll want to plot every 10th point (100 ms / 10 ms = 10).
# 
# Try changing the plot line to:
# 
# ```python
# plt.plot(x[::10], y[::10], 'o')
# ```
# 
# The `[::10]` slices the array to take every 10th element, and `'o'` makes it a point plot instead of a line. Would you like to adjust the marker size or style as well?

# #### Euler - Second Cut - Show position every 100 milliseconds

# In[ ]:


# Euler Method:

import numpy as np
import matplotlib.pyplot as plt

# Parameters
g = 32.2  # ft/s^2
k = 0.0045  # 1/ft

# Initial conditions
x0, y0 = 0, 16  # feet
vx0, vy0 = 0, 0  # ft/s

# Time parameters
dt = 0.01  # time step (seconds)
t_max = 10  # maximum time (seconds)

# Arrays to store results
t = np.arange(0, t_max, dt)
x = np.zeros_like(t)
y = np.zeros_like(t)
vx = np.zeros_like(t)
vy = np.zeros_like(t)

# Set initial conditions
x[0], y[0] = x0, y0
vx[0], vy[0] = vx0, vy0

# Euler integration
for i in range(len(t) - 1):
    v = np.sqrt(vx[i]**2 + vy[i]**2)
    ax = -k * v * vx[i]
    ay = -g - k * v * vy[i]

    vx[i+1] = vx[i] + ax * dt
    vy[i+1] = vy[i] + ay * dt
    x[i+1] = x[i] + vx[i] * dt
    y[i+1] = y[i] + vy[i] * dt

    # Stop if ball hits ground
    if y[i+1] < 0:
        t = t[:i+2]
        x = x[:i+2]
        y = y[:i+2]
        break

plt.plot(x[::10], y[::10], 'o')

plt.xlabel('Distance (ft)')
plt.ylabel('Height (ft)')
plt.title('Baseball Trajectory (Euler Method)')
plt.grid(True)
plt.show()


# #### Y vs X is nice Add Y vs T

# Now let's modify that to show the existing plot and to the right of that a y vs t plot
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# You can use `plt.subplot()` to create side-by-side plots. Here's how to structure it:
# 
# ```python
# plt.figure(figsize=(12, 5))
# 
# plt.subplot(1, 2, 1)
# plt.plot(x[::10], y[::10], 'o')
# plt.xlabel('Distance (ft)')
# plt.ylabel('Height (ft)')
# plt.title('Baseball Trajectory')
# plt.grid(True)
# 
# plt.subplot(1, 2, 2)
# plt.plot(t[::10], y[::10], 'o')
# plt.xlabel('Time (s)')
# plt.ylabel('Height (ft)')
# plt.title('Height vs Time')
# plt.grid(True)
# 
# plt.tight_layout()
# plt.show()
# ```
# 
# The `subplot(1, 2, 1)` creates a 1-row, 2-column grid and selects the first plot, while `subplot(1, 2, 2)` selects the second. Give it a try!

# In[ ]:


# Euler Method:

import numpy as np
import matplotlib.pyplot as plt

# Parameters
g = 32.2  # ft/s^2
k = 0.0045  # 1/ft

# Initial conditions
x0, y0 = 0, 16  # feet
vx0, vy0 = 0, 0  # ft/s

# Time parameters
dt = 0.01  # time step (seconds)
t_max = 10  # maximum time (seconds)

# Arrays to store results
t = np.arange(0, t_max, dt)
x = np.zeros_like(t)
y = np.zeros_like(t)
vx = np.zeros_like(t)
vy = np.zeros_like(t)

# Set initial conditions
x[0], y[0] = x0, y0
vx[0], vy[0] = vx0, vy0

# Euler integration
for i in range(len(t) - 1):
    v = np.sqrt(vx[i]**2 + vy[i]**2)
    ax = -k * v * vx[i]
    ay = -g - k * v * vy[i]

    vx[i+1] = vx[i] + ax * dt
    vy[i+1] = vy[i] + ay * dt
    x[i+1] = x[i] + vx[i] * dt
    y[i+1] = y[i] + vy[i] * dt

    # Stop if ball hits ground
    if y[i+1] < 0:
        t = t[:i+2]
        x = x[:i+2]
        y = y[:i+2]
        break

# plt.plot(x, y)

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(x[::10], y[::10], 'o')
plt.xlabel('Distance (ft)')
plt.ylabel('Height (ft)')
plt.title('Baseball Trajectory')
plt.grid(True)

plt.subplot(1, 2, 2)
plt.plot(t[::10], y[::10], 'o')
plt.xlabel('Time (s)')
plt.ylabel('Height (ft)')
plt.title('Height vs Time')
plt.grid(True)

plt.tight_layout()
plt.show()


# #### Use scipy for ODE

# 

# In[ ]:


# ODE Solver (scipy):

from scipy.integrate import solve_ivp

# Parameters
g = 32.2
k = 0.0045

# Initial conditions
x0, y0 = 0, 16
vx0, vy0 = 0, 0

def derivatives(t, state):
    x, y, vx, vy = state
    v = np.sqrt(vx**2 + vy**2)
    ax = -k * v * vx
    ay = -g - k * v * vy
    return [vx, vy, ax, ay]

def hit_ground(t, state):
    return state[1]  # y position

hit_ground.terminal = True
hit_ground.direction = -1

# Solve
sol = solve_ivp(derivatives, [0, 10], [x0, y0, vx0, vy0], 
                events=hit_ground, dense_output=True, max_step=0.01)

# Plot
t_plot = np.linspace(0, sol.t[-1], 1000)
states = sol.sol(t_plot)

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
# plt.plot(x[::10], y[::10], 'o')
plt.plot(states[0][::100], states[1][::100], 'o')
plt.xlabel('Distance (ft)')
plt.ylabel('Height (ft)')
plt.title('Baseball Trajectory')
plt.grid(True)

plt.subplot(1, 2, 2)
plt.plot(t_plot[::100], states[1][::100], 'o')
plt.xlabel('Time (s)')
plt.ylabel('Height (ft)')
plt.title('Height vs Time')
plt.grid(True)

plt.tight_layout()
plt.show()


# ## Let's explore the effect of different drag coefficients.

# Using the most recent scipy ode solution, let's set up 5 separate trajectories on the same two charts. 
# C_d can be [ 0.0, 0.4, 0.6, 0.8, 0.9 ]. 
# We can set x_0 to the same values in feet.
# 
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# To plot multiple trajectories with different drag coefficients, you'll want to loop through the `C_d` values, recalculate `k` for each one, solve the ODE, and plot all results on the same axes.
# 
# Here's the structure:
# 
# ```python
# from scipy.integrate import solve_ivp
# 
# # Parameters
# g = 32.2
# C_d_values = [0.0, 0.4, 0.6, 0.8, 0.9]
# rho = 0.00237
# A = 0.0297
# m = 0.00313
# 
# # Initial conditions
# x0, y0 = 0, 16
# vx0, vy0 = 100, 80
# 
# plt.figure(figsize=(12, 5))
# 
# for C_d in C_d_values:
#     k = 0.5 * C_d * rho * A / m
#     
#     def derivatives(t, state):
#         x, y, vx, vy = state
#         v = np.sqrt(vx**2 + vy**2)
#         ax = -k * v * vx
#         ay = -g - k * v * vy
#         return [vx, vy, ax, ay]
#     
#     def hit_ground(t, state):
#         return state[1]
#     
#     hit_ground.terminal = True
#     hit_ground.direction = -1
#     
#     sol = solve_ivp(derivatives, [0, 10], [x0, y0, vx0, vy0], 
#                     events=hit_ground, dense_output=True, max_step=0.01)
#     
#     t_plot = np.linspace(0, sol.t[-1], 100)
#     states = sol.sol(t_plot)
#     
#     plt.subplot(1, 2, 1)
#     plt.plot(states[0], states[1], 'o-', label=f'$C_d$ = {C_d}', markersize=3)
#     
#     plt.subplot(1, 2, 2)
#     plt.plot(t_plot, states[1], 'o-', label=f'$C_d$ = {C_d}', markersize=3)
# 
# plt.subplot(1, 2, 1)
# plt.xlabel('Distance (ft)')
# plt.ylabel('Height (ft)')
# plt.title('Baseball Trajectories')
# plt.legend()
# plt.grid(True)
# 
# plt.subplot(1, 2, 2)
# plt.xlabel('Time (s)')
# plt.ylabel('Height (ft)')
# plt.title('Height vs Time')
# plt.legend()
# plt.grid(True)
# 
# plt.tight_layout()
# plt.show()
# ```
# 
# This will show how drag affects both the trajectory shape and flight time. Give it a try!

# That is close, but we want the x0 to be [ 0.0, 0.4, 0.6, 0.8, 0.9 ] for the 5 separate experiments.
# Also we can either use different markers for each solution, or separate colors. Let's try separate colors.
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# I think there might be some confusion - did you mean the initial x-position `x0` should be `[0.0, 0.4, 0.6, 0.8, 0.9]` feet, or did you mean something else? Those values seem very close together (less than a foot apart).
# 
# Did you perhaps mean:
# - Keep `C_d` values as `[0.0, 0.4, 0.6, 0.8, 0.9]` (drag coefficients)
# - Keep `x0 = 0` for all (starting at origin)
# - Use different colors for each trajectory?
# 
# Or did you want to vary the initial x-position instead of the drag coefficient?

# Yes. By changing just the initial
#  x-position we can easily compare the behaviors on the first chart.
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Got it! So you want to vary the initial x-position `x0` with values `[0.0, 0.4, 0.6, 0.8, 0.9]` feet, keeping the drag coefficient constant. This will offset the trajectories horizontally for easy comparison.
# 
# To add different colors, matplotlib will automatically cycle through colors in the loop, or you can explicitly set a colormap. Try modifying the loop to use:
# 
# ```python
# x0_values = [0.0, 0.4, 0.6, 0.8, 0.9]
# 
# for x0 in x0_values:
#     # ... solve with this x0 value ...
#     plt.plot(..., label=f'$x_0$ = {x0} ft')
# ```
# 
# And update the initial condition in `solve_ivp` to use the loop variable `x0` instead of a fixed value. Want to give it a try?

# for series one - the zero drag, x0 = 0.0 and C_d = 0.0, for two x0 = 0.4 and C_d = 0.4, etc.
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Ah, I understand now! You want to pair them: `x0` and `C_d` both vary together using the same values `[0.0, 0.4, 0.6, 0.8, 0.9]`.
# 
# So series 1: `x0 = 0.0`, `C_d = 0.0`
# Series 2: `x0 = 0.4`, `C_d = 0.4`
# And so on.
# 
# You can do this by looping through the values and using each for both parameters:
# 
# ```python
# values = [0.0, 0.4, 0.6, 0.8, 0.9]
# 
# for val in values:
#     x0 = val
#     C_d = val
#     k = 0.5 * C_d * rho * A / m
#     # ... rest of your solve_ivp code ...
# ```
# 
# This will offset each trajectory horizontally while also changing its drag. Give it a try!

# in the ODE version, please describe the variables states and t_plot 
# ok, so if i want every 10th value of states[0] is that states[0][::10]?

# #### There is very little difference in how far a baseball drops in a given time for a wide range of \(C_d\)
# See the charts below

# In[ ]:


from scipy.integrate import solve_ivp

# Parameters
g = 32.2
C_d_values = [0.0, 0.4, 0.6, 0.8, 0.999]
rho = 0.00237
A = 0.0297
m = 0.00313

# Initial conditions
x0, y0 = 0, 100
vx0, vy0 = 0, 0

plt.figure(figsize=(12, 5))

for C_d in C_d_values:
    k = 0.5 * C_d * rho * A / m
    x0 = C_d

    def derivatives(t, state):
        x, y, vx, vy = state
        v = np.sqrt(vx**2 + vy**2)
        ax = -k * v * vx
        ay = -g - k * v * vy
        return [vx, vy, ax, ay]

    def hit_ground(t, state):
        return state[1]

    hit_ground.terminal = True
    hit_ground.direction = -1

    sol = solve_ivp(derivatives, [0, 10], [x0, y0, vx0, vy0], 
                    events=hit_ground, dense_output=True, max_step=0.01)

    t_plot = np.linspace(0, sol.t[-1], 100)
    states = sol.sol(t_plot)

    plt.subplot(1, 2, 1)
    plt.plot(t_plot[::10], states[3][::10], 'o-', label=f'$C_d$ = {C_d}', markersize=3)

    plt.subplot(1, 2, 2)
    plt.plot(t_plot[::10], states[1][::10], 'o-', label=f'$C_d$ = {C_d}', markersize=3)

plt.subplot(1, 2, 1)
plt.xlabel('Time (s)')
plt.ylabel('Speed (ft/s)')
plt.title('Speed (f/s) vs Time for Different Drag Coefficients')
plt.legend()
plt.grid(True)

plt.subplot(1, 2, 2)
plt.xlabel('Time (s)')
plt.ylabel('Height (ft)')
plt.title('Height vs Time for Different Drag Coefficients')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()


# #### Baseballs are pretty dense
# Let's use the 0.4 \(C_d\) but try range of masses.
# We will use a factor from 0.1 to 1 to see how that affects its trajectory.

# #### Plot velocity in the first chart

# I would like to use the most recent code cell, (Code: 763 (2:47:23a)) if that helps, and refactor that into a function that takes the initial conditions and constants as input and returns the solution as output. Before we do that, please identify the initial conditions and the constants.
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Looking at the most recent code cell, here are the initial conditions and constants:
# 
# **Constants:**
# - `g` = 32.2 (gravitational acceleration in ft/s²)
# - `rho` = 0.00237 (air density in slug/ft³)
# - `A` = 0.0297 (cross-sectional area in ft²)
# - `m` = 0.00313 (mass in slug)
# - `C_d` (drag coefficient, varies in the loop)
# 
# **Initial Conditions:**
# - `x0` (initial x-position in ft, varies with C_d in the loop)
# - `y0` = 100 (initial height in ft)
# - `vx0` = 0 (initial x-velocity in ft/s)
# - `vy0` = 0 (initial y-velocity in ft/s)
# 
# **Other parameters:**
# - Time span: `[0, 10]` seconds
# - `max_step` = 0.01 for the solver
# 
# Does this look correct? Would you like to proceed with creating a function that takes these as parameters?

# Those are correct. Yes C_d should be one of the "constants", but we may choose to vary both it and rho (rho is dependent on temperature and atmospheric pressure. So your separation is good. X0 varying in the loop was just a hack to make it easy to identify the different C_d solutions. Once we refactor, we won't need that hack.
# 
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Perfect! So to clarify the refactored function structure:
# 
# **Constants (can vary between runs):**
# - `g`, `rho`, `A`, `m`, `C_d`
# 
# **Initial Conditions:**
# - `x0`, `y0`, `vx0`, `vy0`
# 
# **Solver parameters:**
# - `t_max` (or time span)
# - `max_step`
# 
# Would you like the function to:
# 1. Return just the `sol` object from `solve_ivp`?
# 2. Return the processed `t_plot` and `states` arrays?
# 3. Return both?
# 
# Also, should the function include the `hit_ground` event, or would you like that to be optional?

# Good question. We will want to return t_plot and states. Tell me more about what the sol object is?
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# The `sol` object is what `solve_ivp` returns. It contains:
# 
# **`sol.t`** - An array of time points where the solver evaluated the solution
# 
# **`sol.y`** - A 2D array where each row is one state variable (x, y, vx, vy) and columns are the time points
# 
# **`sol.sol`** - This is the "dense output" - a continuous function you can call at any time point to get interpolated state values. That's what we use when we do `sol.sol(t_plot)` to get smooth trajectories at our chosen time points.
# 
# **`sol.success`** - Boolean indicating if the solver succeeded
# 
# **`sol.t_events`** - Times when events occurred (like when `hit_ground` triggered)
# 
# The reason we create `t_plot` and call `sol.sol(t_plot)` is to get evenly-spaced points for plotting, rather than using the adaptive time steps the solver chose.
# 
# Does this help clarify what you'd like the function to return?

# It does. We can return sol as well.
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Great! So the function will return `sol`, `t_plot`, and `states`.
# 
# For the function signature, would you like something like:
# 
# ```python
# def solve_baseball_trajectory(x0, y0, vx0, vy0, g, rho, A, m, C_d, t_max=10, max_step=0.01):
#     # ... function body ...
#     return sol, t_plot, states
# ```
# 
# Or would you prefer to group the parameters differently (like passing initial conditions as a tuple/list, or constants as a dictionary)?
# 
# Also, should `hit_ground` always be included as the termination event, or would you like that to be optional?

# I would prefer that we pass in the initial position, the initial velocity, and g through C_d as "physical constants" - perhaps as a dataclasses.dataclass. Would it be better to use numpy for the initial conditions. When we are done with this, moving on to a 3-D model makes sense.
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Using dataclasses is a great choice for organizing the parameters! And yes, using numpy arrays for initial conditions makes a lot of sense, especially since you're planning to extend to 3D later.
# 
# Here's a structure to consider:
# 
# ```python
# from dataclasses import dataclass
# import numpy as np
# 
# @dataclass
# class PhysicalConstants:
#     g: float
#     rho: float
#     A: float
#     m: float
#     C_d: float
# ```
# 
# For initial conditions, you could use:
# ```python
# pos0 = np.array([x0, y0])  # or [x0, y0, z0] for 3D
# vel0 = np.array([vx0, vy0])  # or [vx0, vy0, vz0] for 3D
# ```
# 
# Does this structure look good to you? Should `hit_ground` be a parameter to the function, or always included?

# It seems like hit_ground should be a function. I guess that it should return the state of the solution "on impact" :). I do want to know when, where and the velocity. 
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Good point! The `hit_ground` event function determines *when* to stop the simulation (when y = 0), and the solver will capture that moment in `sol.t_events`.
# 
# So you could:
# 1. Keep `hit_ground` as an internal event function in your trajectory solver
# 2. Extract the impact information from `sol` after solving
# 3. Optionally create a separate helper function to parse impact details from `sol`
# 
# For example, after solving you can get:
# - Impact time: `sol.t[-1]` (or `sol.t_events[0][0]`)
# - Impact state: `sol.y[:, -1]` gives [x, y, vx, vy] at impact
# 
# Would you like the trajectory solver function to also return the impact information directly, or handle that separately after getting `sol` back?

# We can use a helper function after sol is returned.
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Perfect! So we'll have:
# 
# 1. A main function that solves the trajectory and returns `sol`, `t_plot`, `states`
# 2. A separate helper function to extract impact information from `sol`
# 
# The helper function could look something like:
# 
# ```python
# def get_impact_info(sol):
#     # Extract impact time, position, and velocity
#     # return ...
# ```
# 
# Would you like to start by writing the main trajectory solver function first, or would you prefer I provide a complete implementation since we've discussed the structure thoroughly?

# Implementation please. I want to see it, understand it, experiment with it, test it etc.
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Here's the complete implementation:
# 
# ```python
# from dataclasses import dataclass
# import numpy as np
# from scipy.integrate import solve_ivp
# 
# @dataclass
# class PhysicalConstants:
#     g: float      # gravitational acceleration (ft/s^2)
#     rho: float    # air density (slug/ft^3)
#     A: float      # cross-sectional area (ft^2)
#     m: float      # mass (slug)
#     C_d: float    # drag coefficient (dimensionless)
# 
# def solve_baseball_trajectory(pos0, vel0, constants, t_max=10, max_step=0.01, n_points=100):
#     """
#     Solve baseball trajectory with drag.
#     
#     Parameters:
#     - pos0: np.array([x0, y0]) - initial position (ft)
#     - vel0: np.array([vx0, vy0]) - initial velocity (ft/s)
#     - constants: PhysicalConstants object
#     - t_max: maximum simulation time (s)
#     - max_step: maximum time step for solver
#     - n_points: number of points for output arrays
#     
#     Returns:
#     - sol: solution object from solve_ivp
#     - t_plot: array of time points
#     - states: array of [x, y, vx, vy] at each time point
#     """
#     k = 0.5 * constants.C_d * constants.rho * constants.A / constants.m
#     
#     def derivatives(t, state):
#         x, y, vx, vy = state
#         v = np.sqrt(vx**2 + vy**2)
#         ax = -k * v * vx
#         ay = -constants.g - k * v * vy
#         return [vx, vy, ax, ay]
#     
#     def hit_ground(t, state):
#         return state[1]  # y position
#     
#     hit_ground.terminal = True
#     hit_ground.direction = -1
#     
#     initial_state = [pos0[0], pos0[1], vel0[0], vel0[1]]
#     
#     sol = solve_ivp(derivatives, [0, t_max], initial_state,
#                     events=hit_ground, dense_output=True, max_step=max_step)
#     
#     t_plot = np.linspace(0, sol.t[-1], n_points)
#     states = sol.sol(t_plot)
#     
#     return sol, t_plot, states
# 
# def get_impact_info(sol):
#     """
#     Extract impact information from solution.
#     
#     Returns:
#     - impact_time: time when ball hits ground (s)
#     - impact_pos: np.array([x, y]) position at impact (ft)
#     - impact_vel: np.array([vx, vy]) velocity at impact (ft/s)
#     """
#     impact_time = sol.t[-1]
#     final_state = sol.y[:, -1]
#     impact_pos = np.array([final_state[0], final_state[1]])
#     impact_vel = np.array([final_state[2], final_state[3]])
#     
#     return impact_time, impact_pos, impact_vel
# ```
# 
# Try it out with your previous parameters and let me know if you'd like to adjust anything!

# My intuition suggests to me that derivatives could be "vectorized" instead of explicitly using a cartesian representation.
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# You're absolutely right! The derivatives function can be written more elegantly using vector operations. Instead of explicitly handling `x, y, vx, vy` separately, you could work with position and velocity as vectors.
# 
# Something like:
# 
# ```python
# def derivatives(t, state):
#     pos = state[:2]  # [x, y]
#     vel = state[2:]  # [vx, vy]
#     v = np.linalg.norm(vel)
#     acc = np.array([0, -constants.g]) - k * v * vel
#     return np.concatenate([vel, acc])
# ```
# 
# This would be cleaner and would extend naturally to 3D by just changing the array sizes. Would you like to try refactoring the function this way?

# I would.
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Here's the vectorized version of the function:
# 
# ```python
# def solve_baseball_trajectory(pos0, vel0, constants, t_max=10, max_step=0.01, n_points=100):
#     """
#     Solve baseball trajectory with drag.
#     
#     Parameters:
#     - pos0: np.array([x0, y0]) - initial position (ft)
#     - vel0: np.array([vx0, vy0]) - initial velocity (ft/s)
#     - constants: PhysicalConstants object
#     - t_max: maximum simulation time (s)
#     - max_step: maximum time step for solver
#     - n_points: number of points for output arrays
#     
#     Returns:
#     - sol: solution object from solve_ivp
#     - t_plot: array of time points
#     - states: array of [x, y, vx, vy] at each time point
#     """
#     k = 0.5 * constants.C_d * constants.rho * constants.A / constants.m
#     
#     def derivatives(t, state):
#         pos = state[:2]  # [x, y]
#         vel = state[2:]  # [vx, vy]
#         v = np.linalg.norm(vel)
#         acc = np.array([0, -constants.g]) - k * v * vel
#         return np.concatenate([vel, acc])
#     
#     def hit_ground(t, state):
#         return state[1]  # y position
#     
#     hit_ground.terminal = True
#     hit_ground.direction = -1
#     
#     initial_state = np.concatenate([pos0, vel0])
#     
#     sol = solve_ivp(derivatives, [0, t_max], initial_state,
#                     events=hit_ground, dense_output=True, max_step=max_step)
#     
#     t_plot = np.linspace(0, sol.t[-1], n_points)
#     states = sol.sol(t_plot)
#     
#     return sol, t_plot, states
# ```
# 
# The key changes are in the `derivatives` function and using `np.concatenate` for the initial state. Try it out and see if it works as expected!

# To make it easier to transition to 3-D, let's convert things that referent "y" to "z"
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Good thinking! That makes sense because in 3D coordinate systems, z is typically the vertical axis (height), while x and y are the horizontal plane.
# 
# So the changes would be:
# - `pos0` becomes `[x0, z0]` instead of `[x0, y0]`
# - In `hit_ground`, check `state[1]` which is now z position
# - Gravity vector becomes `[0, -constants.g]` where the second component is z
# - `get_impact_info` would reference z instead of y
# 
# Would you like me to provide the updated code with these changes, or would you prefer to make the modifications yourself?

# Exactly!
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Here's the updated code with y → z for the vertical axis:
# 
# ```python
# from dataclasses import dataclass
# import numpy as np
# from scipy.integrate import solve_ivp
# 
# @dataclass
# class PhysicalConstants:
#     g: float      # gravitational acceleration (ft/s^2)
#     rho: float    # air density (slug/ft^3)
#     A: float      # cross-sectional area (ft^2)
#     m: float      # mass (slug)
#     C_d: float    # drag coefficient (dimensionless)
# 
# def solve_baseball_trajectory(pos0, vel0, constants, t_max=10, max_step=0.01, n_points=100):
#     """
#     Solve baseball trajectory with drag.
#     
#     Parameters:
#     - pos0: np.array([x0, z0]) - initial position (ft)
#     - vel0: np.array([vx0, vz0]) - initial velocity (ft/s)
#     - constants: PhysicalConstants object
#     - t_max: maximum simulation time (s)
#     - max_step: maximum time step for solver
#     - n_points: number of points for output arrays
#     
#     Returns:
#     - sol: solution object from solve_ivp
#     - t_plot: array of time points
#     - states: array of [x, z, vx, vz] at each time point
#     """
#     k = 0.5 * constants.C_d * constants.rho * constants.A / constants.m
#     
#     def derivatives(t, state):
#         pos = state[:2]  # [x, z]
#         vel = state[2:]  # [vx, vz]
#         v = np.linalg.norm(vel)
#         acc = np.array([0, -constants.g]) - k * v * vel
#         return np.concatenate([vel, acc])
#     
#     def hit_ground(t, state):
#         return state[1]  # z position
#     
#     hit_ground.terminal = True
#     hit_ground.direction = -1
#     
#     initial_state = np.concatenate([pos0, vel0])
#     
#     sol = solve_ivp(derivatives, [0, t_max], initial_state,
#                     events=hit_ground, dense_output=True, max_step=max_step)
#     
#     t_plot = np.linspace(0, sol.t[-1], n_points)
#     states = sol.sol(t_plot)
#     
#     return sol, t_plot, states
# 
# def get_impact_info(sol):
#     """
#     Extract impact information from solution.
#     
#     Returns:
#     - impact_time: time when ball hits ground (s)
#     - impact_pos: np.array([x, z]) position at impact (ft)
#     - impact_vel: np.array([vx, vz]) velocity at impact (ft/s)
#     """
#     impact_time = sol.t[-1]
#     final_state = sol.y[:, -1]
#     impact_pos = np.array([final_state[0], final_state[1]])
#     impact_vel = np.array([final_state[2], final_state[3]])
#     
#     return impact_time, impact_pos, impact_vel
# ```
# 
# Now it's ready to extend to 3D by adding y-components! Try it out with your baseball parameters.

# - states: array of [x, z, vx, vz] at each time point --- Could states be [pos, vel] ?
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Yes, `states` could be restructured that way! Currently `states` is a 2D array where:
# - Row 0: x positions
# - Row 1: z positions  
# - Row 2: vx velocities
# - Row 3: vz velocities
# 
# You could reshape it to group position and velocity vectors together. For example:
# 
# ```python
# # After getting states from sol.sol(t_plot)
# pos = states[:2, :]  # shape (2, n_points)
# vel = states[2:, :]  # shape (2, n_points)
# ```
# 
# Or you could return them as a tuple `(pos, vel)` instead of the raw `states` array.
# 
# Which structure would you prefer for your use case?

# 

# 

# 

# 

# 

# What would you recommend, since you know that we want to transition relatively quickly to 3-D?
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# For transitioning to 3D, I'd recommend keeping `states` as is for now, since it works naturally with how `solve_ivp` returns data and extends directly to 3D (you'll just add more rows for y, vy).
# 
# However, you might want to add a helper function to extract position and velocity when you need them:
# 
# ```python
# def get_pos_vel(states):
#     n_dim = states.shape[0] // 2
#     pos = states[:n_dim, :]
#     vel = states[n_dim:, :]
#     return pos, vel
# ```
# 
# This way, in 2D it returns (2×n) arrays, and in 3D it will automatically return (3×n) arrays.
# 
# Does this approach sound good to you?

# OK. That sounds reasonable. I had a feeling that solve_ivp might have the limitation. Is there a different ODE solver that would meet my goal?
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Actually, `solve_ivp` doesn't have a limitation here - it's quite flexible! The structure of the state vector is entirely up to you.
# 
# If you want `states` to be structured differently, you could reshape the output after solving. However, most ODE solvers (including alternatives like `odeint` from scipy) work with flat state vectors in the same way.
# 
# The real question is: what structure would make your code clearest when working with the results? The helper function approach gives you flexibility - you keep the raw `states` array but can easily extract `pos` and `vel` when needed.
# 
# Would you like to try implementing the helper function and see how it feels to work with?

# Ok. Let's go with helper functions. Also I just noticed that hit_ground is internal to solve_baseball_trajectory. Maybe it would be good to have a list of "termination" functions. The list needs to understand 
# state and t, but the list of terminations probably should be an input to solve_...
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Great idea! Making termination events configurable makes the solver much more flexible. You could have different events like:
# - `hit_ground` (z = 0)
# - `max_height` (vz = 0)
# - `max_distance` (x = some value)
# - etc.
# 
# For the function signature, you could add an optional parameter:
# 
# ```python
# def solve_baseball_trajectory(pos0, vel0, constants, t_max=10, max_step=0.01, 
#                                n_points=100, events=None):
# ```
# 
# Then pass `events` directly to `solve_ivp`. If `events=None`, you could default to `hit_ground`.
# 
# Would you like to try implementing this, or would you like me to show you how to structure it?

# That would be great. Show the implementation, with hit_ground hoisted out of the solve_... function, and events defaults to [hit_ground]
# 
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Here's the implementation with configurable events:
# 
# ```python
# from dataclasses import dataclass
# import numpy as np
# from scipy.integrate import solve_ivp
# 
# @dataclass
# class PhysicalConstants:
#     g: float      # gravitational acceleration (ft/s^2)
#     rho: float    # air density (slug/ft^3)
#     A: float      # cross-sectional area (ft^2)
#     m: float      # mass (slug)
#     C_d: float    # drag coefficient (dimensionless)
# 
# def hit_ground(t, state):
#     """Event: ball hits ground (z = 0)"""
#     return state[1]  # z position
# 
# hit_ground.terminal = True
# hit_ground.direction = -1
# 
# def solve_baseball_trajectory(pos0, vel0, constants, t_max=10, max_step=0.01, 
#                                n_points=100, events=None):
#     """
#     Solve baseball trajectory with drag.
#     
#     Parameters:
#     - pos0: np.array([x0, z0]) - initial position (ft)
#     - vel0: np.array([vx0, vz0]) - initial velocity (ft/s)
#     - constants: PhysicalConstants object
#     - t_max: maximum simulation time (s)
#     - max_step: maximum time step for solver
#     - n_points: number of points for output arrays
#     - events: list of event functions (defaults to [hit_ground])
#     
#     Returns:
#     - sol: solution object from solve_ivp
#     - t_plot: array of time points
#     - states: array of [x, z, vx, vz] at each time point
#     """
#     if events is None:
#         events = [hit_ground]
#     
#     k = 0.5 * constants.C_d * constants.rho * constants.A / constants.m
#     
#     def derivatives(t, state):
#         pos = state[:2]  # [x, z]
#         vel = state[2:]  # [vx, vz]
#         v = np.linalg.norm(vel)
#         acc = np.array([0, -constants.g]) - k * v * vel
#         return np.concatenate([vel, acc])
#     
#     initial_state = np.concatenate([pos0, vel0])
#     
#     sol = solve_ivp(derivatives, [0, t_max], initial_state,
#                     events=events, dense_output=True, max_step=max_step)
#     
#     t_plot = np.linspace(0, sol.t[-1], n_points)
#     states = sol.sol(t_plot)
#     
#     return sol, t_plot, states
# 
# def get_pos_vel(states):
#     """
#     Extract position and velocity from states array.
#     
#     Returns:
#     - pos: position array, shape (n_dim, n_points)
#     - vel: velocity array, shape (n_dim, n_points)
#     """
#     n_dim = states.shape[0] // 2
#     pos = states[:n_dim, :]
#     vel = states[n_dim:, :]
#     return pos, vel
# 
# def get_impact_info(sol):
#     """
#     Extract impact information from solution.
#     
#     Returns:
#     - impact_time: time when ball hits ground (s)
#     - impact_pos: np.array([x, z]) position at impact (ft)
#     - impact_vel: np.array([vx, vz]) velocity at impact (ft/s)
#     """
#     impact_time = sol.t[-1]
#     final_state = sol.y[:, -1]
#     impact_pos = np.array([final_state[0], final_state[1]])
#     impact_vel = np.array([final_state[2], final_state[3]])
#     
#     return impact_time, impact_pos, impact_vel
# ```
# 
# Now you can create custom event functions and pass them in, or use the default `hit_ground`. Try it out!

# 
#     hit_ground.terminal = True
#     hit_ground.direction = -1
# Looks suspicious... 
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# You're right to question that! Those are attributes being added to the function object itself, which does look unusual.
# 
# `solve_ivp` checks for these attributes on event functions:
# - `terminal = True` means stop the simulation when this event occurs
# - `direction = -1` means only trigger when the event function is decreasing (going from positive to negative)
# 
# For `hit_ground`, `direction = -1` ensures it only triggers when z crosses zero going downward (not if the ball somehow went underground and came back up).
# 
# It's a bit of Python magic - functions are objects, so you can attach attributes to them. Does this make sense, or would you like to explore how it works?

# I see. We should document that! 
# The other thing that does not seem quite right is 
#         if events is None:
#             events = [hit_ground]
# 
# Won't
# def solve_baseball_trajectory(pos0, vel0, constants, t_max=10, max_step=0.01, 
#                                n_points=100, events=[hit_ground]):
# work?
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Good catch on the documentation - yes, we should add comments explaining those attributes!
# 
# However, using `events=[hit_ground]` as a default parameter has a subtle Python gotcha: mutable default arguments are evaluated once when the function is defined, not each time it's called. While it would work in this case (since we're not modifying the list), it's generally considered better practice to use `None` and then assign the default inside the function.
# 
# The real issue is that if someone later does something like `events.append(...)` inside the function, all future calls would see that modification.
# 
# Does that make sense, or would you like me to explain more about Python's mutable default argument behavior?

# I should have known that. Glad you are keeping me out of trouble
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Happy to help! It's one of those Python quirks that catches everyone at some point.
# 
# So we have a good refactored solution now with:
# - Vectorized derivatives for easy 3D extension
# - Configurable event functions
# - Helper functions for extracting position/velocity
# - z-axis for vertical (ready for 3D)
# 
# Would you like to test this implementation with some baseball parameters, or shall we start thinking about the 3D extension?

# It is so easy to test the 3-D solution with 2-D inputs, let's save space in this notebook and do 3-D now.
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Great idea! The 3D extension is straightforward from what we have.
# 
# The main changes needed:
# - `pos0` becomes `[x0, y0, z0]` 
# - `vel0` becomes `[vx0, vy0, vz0]`
# - Gravity vector becomes `[0, 0, -constants.g]` (z is still vertical)
# - `hit_ground` still checks `state[2]` (now the z position)
# - Everything else stays the same!
# 
# Would you like me to provide the updated 3D implementation, or would you prefer to make these changes yourself?

# implementation, please
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Here's the 3D implementation:
# 
# ```python
# from dataclasses import dataclass
# import numpy as np
# from scipy.integrate import solve_ivp
# 
# @dataclass
# class PhysicalConstants:
#     g: float      # gravitational acceleration (ft/s^2)
#     rho: float    # air density (slug/ft^3)
#     A: float      # cross-sectional area (ft^2)
#     m: float      # mass (slug)
#     C_d: float    # drag coefficient (dimensionless)
# 
# def hit_ground(t, state):
#     """
#     Event: ball hits ground (z = 0)
#     
#     Attributes:
#     - terminal: stops simulation when event occurs
#     - direction: -1 means trigger only when decreasing (z going negative)
#     """
#     return state[2]  # z position
# 
# hit_ground.terminal = True
# hit_ground.direction = -1
# 
# def solve_baseball_trajectory(pos0, vel0, constants, t_max=10, max_step=0.01, 
#                                n_points=100, events=None):
#     """
#     Solve baseball trajectory with drag in 3D.
#     
#     Parameters:
#     - pos0: np.array([x0, y0, z0]) - initial position (ft)
#     - vel0: np.array([vx0, vy0, vz0]) - initial velocity (ft/s)
#     - constants: PhysicalConstants object
#     - t_max: maximum simulation time (s)
#     - max_step: maximum time step for solver
#     - n_points: number of points for output arrays
#     - events: list of event functions (defaults to [hit_ground])
#     
#     Returns:
#     - sol: solution object from solve_ivp
#     - t_plot: array of time points
#     - states: array of [x, y, z, vx, vy, vz] at each time point
#     """
#     if events is None:
#         events = [hit_ground]
#     
#     k = 0.5 * constants.C_d * constants.rho * constants.A / constants.m
#     
#     def derivatives(t, state):
#         n_dim = len(state) // 2
#         pos = state[:n_dim]
#         vel = state[n_dim:]
#         v = np.linalg.norm(vel)
#         
#         # Gravity acts only in z direction (downward)
#         gravity = np.zeros(n_dim)
#         gravity[-1] = -constants.g
#         
#         acc = gravity - k * v * vel
#         return np.concatenate([vel, acc])
#     
#     initial_state = np.concatenate([pos0, vel0])
#     
#     sol = solve_ivp(derivatives, [0, t_max], initial_state,
#                     events=events, dense_output=True, max_step=max_step)
#     
#     t_plot = np.linspace(0, sol.t[-1], n_points)
#     states = sol.sol(t_plot)
#     
#     return sol, t_plot, states
# 
# def get_pos_vel(states):
#     """
#     Extract position and velocity from states array.
#     
#     Returns:
#     - pos: position array, shape (n_dim, n_points)
#     - vel: velocity array, shape (n_dim, n_points)
#     """
#     n_dim = states.shape[0] // 2
#     pos = states[:n_dim, :]
#     vel = states[n_dim:, :]
#     return pos, vel
# 
# def get_impact_info(sol):
#     """
#     Extract impact information from solution.
#     
#     Returns:
#     - impact_time: time when ball hits ground (s)
#     - impact_pos: position at impact (ft)
#     - impact_vel: velocity at impact (ft/s)
#     """
#     impact_time = sol.t[-1]
#     final_state = sol.y[:, -1]
#     n_dim = len(final_state) // 2
#     impact_pos = final_state[:n_dim]
#     impact_vel = final_state[n_dim:]
#     
#     return impact_time, impact_pos, impact_vel
# ```
# 
# Now it works for both 2D and 3D! Test it with 2D inputs first to verify it matches your previous results, then try 3D.

# Awesome. I am not sure how much you know about this solveit environment.  Is there some magic thing that I can use to just convert the answer above directly into a new code cell?
# 
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Yes! In the solveit environment, you should see a copy button on the code fence in my response. When you click it, you can copy the code block and then create a new code message to paste it into.
# 
# Alternatively, depending on your solveit setup, there might be a direct button to create a new code cell from a fenced code block in my response - look for buttons near the code block itself.
# 
# Give it a try and let me know if you need help finding the right button!

# ### 3-D Implementation

# In[ ]:


from dataclasses import dataclass
import numpy as np
from scipy.integrate import solve_ivp

@dataclass
class PhysicalConstants:
    g: float      # gravitational acceleration (ft/s^2)
    rho: float    # air density (slug/ft^3)
    A: float      # cross-sectional area (ft^2)
    m: float      # mass (slug)
    C_d: float    # drag coefficient (dimensionless)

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

def solve_baseball_trajectory(pos0, vel0, constants, t_max=10, max_step=0.01, 
                               n_points=100, events=None):
    """
    Solve baseball trajectory with drag in 3D.

    Parameters:
    - pos0: np.array([x0, y0, z0]) - initial position (ft)
    - vel0: np.array([vx0, vy0, vz0]) - initial velocity (ft/s)
    - constants: PhysicalConstants object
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

    k = 0.5 * constants.C_d * constants.rho * constants.A / constants.m

    def derivatives(t, state):
        n_dim = len(state) // 2
        pos = state[:n_dim]
        vel = state[n_dim:]
        v = np.linalg.norm(vel)

        # Gravity acts only in z direction (downward)
        gravity = np.zeros(n_dim)
        gravity[-1] = -constants.g

        acc = gravity - k * v * vel
        return np.concatenate([vel, acc])

    initial_state = np.concatenate([pos0, vel0])

    sol = solve_ivp(derivatives, [0, t_max], initial_state,
                    events=events, dense_output=True, max_step=max_step)

    t_plot = np.linspace(0, sol.t[-1], n_points)
    states = sol.sol(t_plot)

    return sol, t_plot, states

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


# Code cell to initialize the constants 
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Here's a code cell to initialize the physical constants for a baseball:
# 
# ```python
# # Physical constants for a baseball at standard conditions
# constants = PhysicalConstants(
#     g=32.2,      # gravitational acceleration (ft/s^2)
#     rho=0.00237, # air density at sea level, 59°F (slug/ft^3)
#     A=0.0297,    # cross-sectional area, diameter ~2.9 inches (ft^2)
#     m=0.00313,   # mass, ~5.125 ounces (slug)
#     C_d=0.4      # drag coefficient (typical for baseball)
# )
# ```
# 
# Try running this and let me know if you want to adjust any values!

# # Physical constants for a baseball at standard conditions
# constants = PhysicalConstants(
#     g=32.2,      # gravitational acceleration (ft/s^2)
#     rho=0.00237, # air density at sea level, 59°F (slug/ft^3)
#     A=0.0297,    # cross-sectional area, diameter ~2.9 inches (ft^2)
#     m=0.00313,   # mass, ~5.125 ounces (slug)
#     C_d=0.4      # drag coefficient (typical for baseball)
# )
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Great! You've initialized the constants. Now you're ready to set up initial conditions and run a simulation.
# 
# Would you like to:
# 1. Test with a 2D trajectory first (setting y=0, vy=0)?
# 2. Jump straight to a 3D trajectory with some lateral motion?
# 3. Try recreating one of your earlier simulations to verify it matches?
# 
# What initial position and velocity would you like to try?

# In[ ]:


# Physical constants for a baseball at standard conditions
constants = PhysicalConstants(
    g=32.2,      # gravitational acceleration (ft/s^2)
    rho=0.00237, # air density at sea level, 59°F (slug/ft^3)
    A=0.0297,    # cross-sectional area, diameter ~2.9 inches (ft^2)
    m=0.00313,   # mass, ~5.125 ounces (slug)
    C_d=0.4      # drag coefficient (typical for baseball)
)
constants


# In[ ]:


#initial conditions
pos0 = np.array([0, 0, 16])
vel0 = np.array([0, 0, 0])
t_max    = 10 
max_step = 0.01 
n_points = 100 
events = hit_ground


# In[ ]:


sol, t_plot, states = solve_baseball_trajectory(pos0, vel0, constants, t_max, max_step, n_points, events=events)


# In[ ]:


get_ipython().run_line_magic('pinfo', 'sol')


# In[ ]:


t, pos, vel = get_impact_info(sol)
t, pos, vel


# I want a convenience funtion to display get_inpact_info result as time to 3 dp, position as a list to 3 dp and velocity as a list ...
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Here's a convenience function to format the impact info:
# 
# ```python
# def display_impact_info(impact_time, impact_pos, impact_vel):
#     """Display impact information in a readable format."""
#     print(f"Impact time: {impact_time:.3f} s")
#     print(f"Position: [{', '.join(f'{p:.3f}' for p in impact_pos)}] ft")
#     print(f"Velocity: [{', '.join(f'{v:.3f}' for v in impact_vel)}] ft/s")
# ```
# 
# You can use it like:
# ```python
# display_impact_info(t, pos, vel)
# ```
# 
# Would you like to try it out?

# In[ ]:


def display_impact_info(impact_time, impact_pos, impact_vel):
    """Display impact information in a readable format."""
    print(f"Impact time: {impact_time:.3f} s")
    print(f"Position: [{', '.join(f'{p:.3f}' for p in impact_pos)}] ft")
    print(f"Velocity: [{', '.join(f'{v:.3f}' for v in impact_vel)}] ft/s")


# In[ ]:


display_impact_info(t, pos, vel)


# Sweet!
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Excellent! Now you have a nice 3D trajectory solver with clean output.
# 
# What would you like to explore next? Some ideas:
# - Try a trajectory with initial velocity (like a thrown or hit baseball)
# - Create a 3D plot of a trajectory with lateral motion
# - Compare different drag coefficients
# - Experiment with launch angles
# 
# What sounds interesting to you?

# Let's construct a function to create plots. How about showing position versus time
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Good idea! For a 3D trajectory, you could plot:
# - x vs time
# - y vs time  
# - z vs time
# 
# All on the same figure (maybe as subplots), or each component separately?
# 
# Also, would you like to plot all three position components, or start with just one or two to keep it simple?

# 3 subplots
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Here's a function to create three subplots showing position vs time:
# 
# ```python
# def plot_position_vs_time(t_plot, states):
#     """Plot x, y, z position components vs time."""
#     pos, vel = get_pos_vel(states)
#     
#     fig, axes = plt.subplots(1, 3, figsize=(15, 4))
#     labels = ['x', 'y', 'z']
#     
#     for i, (ax, label) in enumerate(zip(axes, labels)):
#         ax.plot(t_plot, pos[i], 'o-', markersize=3)
#         ax.set_xlabel('Time (s)')
#         ax.set_ylabel(f'{label} position (ft)')
#         ax.set_title(f'{label} vs Time')
#         ax.grid(True)
#     
#     plt.tight_layout()
#     plt.show()
# ```
# 
# Try it with your current solution:
# ```python
# plot_position_vs_time(t_plot, states)
# ```

# In[ ]:


def plot_position_vs_time(t_plot, states):
    """Plot x, y, z position components vs time."""
    pos, vel = get_pos_vel(states)

    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    labels = ['x', 'y', 'z']

    for i, (ax, label) in enumerate(zip(axes, labels)):
        ax.plot(t_plot, pos[i], 'o-', markersize=3)
        ax.set_xlabel('Time (s)')
        ax.set_ylabel(f'{label} position (ft)')
        ax.set_title(f'{label} vs Time')
        ax.grid(True)

    plt.tight_layout()
    plt.show()


# In[ ]:


plot_position_vs_time(t_plot, states)


# Can we identify the time at which it hit the ground as text on the subplots
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# You can add text annotations to mark the impact time on each subplot. Try adding this inside the loop in your `plot_position_vs_time` function:
# 
# ```python
# ax.axvline(t_plot[-1], color='r', linestyle='--', alpha=0.5)
# ax.text(t_plot[-1], pos[i][-1], f't={t_plot[-1]:.3f}s', 
#         verticalalignment='bottom', fontsize=9)
# ```
# 
# This will draw a vertical line at impact and label it with the time. Would you like to try modifying the function yourself, or would you like me to provide the complete updated version?

# updates version
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Here's the updated version with impact time annotations:
# 
# ```python
# def plot_position_vs_time(t_plot, states):
#     """Plot x, y, z position components vs time."""
#     pos, vel = get_pos_vel(states)
#     
#     fig, axes = plt.subplots(1, 3, figsize=(15, 4))
#     labels = ['x', 'y', 'z']
#     
#     for i, (ax, label) in enumerate(zip(axes, labels)):
#         ax.plot(t_plot, pos[i], 'o-', markersize=3)
#         ax.axvline(t_plot[-1], color='r', linestyle='--', alpha=0.5)
#         ax.text(t_plot[-1], pos[i][-1], f't={t_plot[-1]:.3f}s', 
#                 verticalalignment='bottom', fontsize=9)
#         ax.set_xlabel('Time (s)')
#         ax.set_ylabel(f'{label} position (ft)')
#         ax.set_title(f'{label} vs Time')
#         ax.grid(True)
#     
#     plt.tight_layout()
#     plt.show()
# ```
# 
# Try running it with your current trajectory!

# In[ ]:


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


# In[ ]:


plot_position_vs_time(t_plot, states, "Trajectory with Coefficient of Drag = 0.4")


# In[ ]:





# I don't see the annotation
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# You're right - the annotation might be hidden because the text is placed at position `(t_plot[-1], pos[i][-1])`, which for x and y is at 0, and for z is also at 0 (ground level).
# 
# Let's adjust the text placement to make it more visible:
# 
# ```python
# def plot_position_vs_time(t_plot, states):
#     """Plot x, y, z position components vs time."""
#     pos, vel = get_pos_vel(states)
#     
#     fig, axes = plt.subplots(1, 3, figsize=(15, 4))
#     labels = ['x', 'y', 'z']
#     
#     for i, (ax, label) in enumerate(zip(axes, labels)):
#         ax.plot(t_plot, pos[i], 'o-', markersize=3)
#         ax.axvline(t_plot[-1], color='r', linestyle='--', alpha=0.5, label=f'Impact: t={t_plot[-1]:.3f}s')
#         ax.set_xlabel('Time (s)')
#         ax.set_ylabel(f'{label} position (ft)')
#         ax.set_title(f'{label} vs Time')
#         ax.grid(True)
#         ax.legend()
#     
#     plt.tight_layout()
#     plt.show()
# ```
# 
# Using a legend instead of direct text annotation should make it more visible. Try this version!

# Is it possible to put one Title describing the experiment, centered above the subplots?
# 
# 
# ##### 🤖Reply🤖<!-- SOLVEIT_SEPARATOR_7f3a9b2c -->
# 
# Yes! You can add a main title using `fig.suptitle()`. Add this line after creating the subplots:
# 
# ```python
# fig.suptitle('Baseball Trajectory: Position vs Time', fontsize=14)
# ```
# 
# You might also want to adjust `plt.tight_layout()` to leave room for the title by using:
# 
# ```python
# plt.tight_layout(rect=[0, 0, 1, 0.96])
# ```
# 
# Would you like to try adding this yourself, or would you like me to show the complete updated function?
