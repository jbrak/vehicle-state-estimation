import numpy as np

def simulate(a : np.ndarray, dt:np.float64, x0 : np.ndarray) -> np.ndarray:
    """
    Simulates the motion of an object given an array of accelerations and a time step.
    :param a: An array of accelerations.
    :param dt: The time step.
    :param x0: The initial state of the object.
    :return: An array of states.
    """

    # Define the state transition matrix for x
    G = np.array(([1 , dt], [0,1]))

    # define the state transition vector for a
    g = np.array(([0.5*dt**2], [dt]))

    # Create list of vectors to hold the states at each time step
    # Add one to the length of the array of accelerations to account for the initial state
    x = np.zeros((len(a)+1, 2))

    # Set the inital state
    x[0] = x0

    # iterate through the array of accelerations and update the state at each time step
    for i in range(0, len(a)):
        # Update the state using the state transition matrix and vector
        x[i+1] = G @ x[i] + g.flatten() * a[i]


    return x

def gps_measurement(x : np.ndarray, scale:np.float64, rng) -> np.ndarray:
    """
    Simulates GPS measurements given an array of states.
    :param x: An array of states.
    :param scale: The standard deviation of the GPS measurement noise.
    :param rng: The numpy random number generator.
    :return: An array of GPS measurements.
    """
    # Create an empty array of GPS measurements
    z = np.zeros(len(x))

    # iterate through the array of states and generate a GPS measurement at each time step
    for i in range(0, len(x)):
        z[i] = x[i][0] + rng.normal(0, scale)

    return z
