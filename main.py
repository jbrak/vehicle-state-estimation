"""
The entry point that ties together the project’s vehicle simulation, state estimation, and visualization components.
"""

import numpy as np
import matplotlib.pyplot as plt

import src.simulation as sim
from src.kalman import KalmanFilter

# Set simulation parameters
dt = 0.1  # time step
a = np.ones(1000) # Acceleration scenario
x0 = np.array([0, 0]) # Initial state
scale = 100 # GPS measurement noise scale

# setup random number generator for reproducibility
rng = np.random.default_rng(seed=42)

# create data for simulation
x = sim.simulate(a , dt, x0)
gps = sim.gps_measurement(x, scale=scale, rng=rng)

# Plot the results
plt.figure()
plt.plot(x[:, 0], label='True Position', color='blue')
plt.scatter(range(len(gps)), gps, label='GPS Measurements', color='red', s=10)
plt.title('Vehicle Simulation and GPS Measurements')
plt.xlabel('Time Step')
plt.ylabel('Position')
plt.legend()

F = np.array([[1, dt], [0, 1]])  # State transition matrix
B = np.array([0.5 * dt ** 2, dt])  # Control input matrix
P = np.array([[1, 0], [0, 1]])  # Initial estimate error covariance
H = np.array([[1, 0]])  # Observation matrix
R = np.array([[scale ** 2]])  # Measurement noise covariance
Q = 0  # Process noise covariance

Kalman = KalmanFilter(F, B, P, H, scale**1/2)

xhat = Kalman.simulate(gps, a, x0=x0)

# Plot the results
plt.figure()
plt.plot(x[:, 0], label='True Position', color='blue')
plt.scatter(range(len(gps)), gps, label='GPS Measurements', color='red', s=10)
plt.plot(xhat[:, 0], label='Kalman Filter Estimate', color='green')
plt.xlabel('Time Step')
plt.ylabel('Position')
plt.legend()

plt.show()