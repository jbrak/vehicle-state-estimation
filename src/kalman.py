import numpy as np

class KalmanFilter:
    def __init__(self, F: np.ndarray, B: np.ndarray, P: np.ndarray, H: np.ndarray, sigma: float, Q: np.ndarray = 0):
        """
        Initializes the Kalman Filter with the given parameters.
        :param F: State transition matrix.
        :param B: Control input matrix.
        :param P: Initial estimate error covariance matrix.
        :param H: Observation matrix.
        :param sigma: Standard deviation of the measurement noise.
        :param Q: Process noise covariance matrix (default is 0).
        """
        self.F = F
        self.B = B
        self.P = P
        self.H = H
        self.sigma = sigma
        self.Q = Q

        self.x_hat_t = None  # Placeholder for the state estimate
        self.x_hat_t_pred = None  # Placeholder for the predicted state estimate
        self.P_t = None  # Placeholder for the estimate error covariance
        self.P_t_pred = None  # Placeholder for the predicted estimate error covariance
        self.K_t = None # Placeholder for the Kalman Gain

    def predict(self, at_minus_1: np.ndarray):
        """
        Predicts the next state and updates the estimate error covariance.
        :param at_minus_1: The control input.
        :return: The predicted state estimate.
        """
        # Predict the next state
        self.x_hat_t_pred = self.F @ self.x_hat_t + self.B * at_minus_1

        # Update the estimate error covariance
        self.P_t_pred = self.F @ self.P_t @ self.F.T + self.Q


    def update(self, z_t):
        """
        Updates the state estimate and estimate error covariance based on the new measurement.
        :param z_t: The new measurement.
        :return: The updated state estimate.
        """

        # Calculate the Kalman Gain
        self.K_t = self.P_t_pred @ self.H.T / (self.H @ self.P_t_pred @ self.H.T + self.sigma ** 2)

        # Update the state estimate
        self.x_hat_t = self.x_hat_t_pred + self.K_t @ (z_t - self.H @ self.x_hat_t_pred)

        # Update the estimate error covariance
        self.P_t = (np.eye(self.P_t_pred.shape[0]) - self.K_t @ self.H) @ self.P_t_pred

    def simulate(self, z: np.ndarray, a: np.ndarray, x0: np.ndarray):
        """
        Simulates the Kalman Filter over a series of measurements and control inputs.
        :param z: An array of measurements.
        :param a: An array of control inputs.
        :return: An array of state estimates.
        """
        # Initialize the state estimate and estimate error covariance
        self.x_hat_t = x0.T
        self.P_t = self.P

        # Create an array to hold the state estimates
        x_hat = np.zeros((len(z), 2))
        x_hat[0] = self.x_hat_t

        # Iterate through the measurements and control inputs
        for i in range(len(z)-1):
            self.predict(a[i])
            self.update(z[i+1])
            x_hat[i+1] = self.x_hat_t.T

        return x_hat