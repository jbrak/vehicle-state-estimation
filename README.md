# vehicle-state-estimation

This is a simple project dedicated to comparing state estimation of a veichle using Kalman Filters and Machine Learning.

We define the state of a vehicle to be:
$$
\bf{x_t} =  \begin{bmatrix}
p_t \\
v_t
\end{bmatrix}
$$

Where $p_t$ is position at time $t$ and $v_t$ is velocity at time $t$.

The GPS data will provide a measurement of:

$$
z_t = p_t + w_t = \begin{bmatrix}1 & 0
\end{bmatrix}\mathbf{x_t} + w_t = \mathbf{H}\mathbf{x_t} + w_t
$$

Where $w_t$ is a zero-mean Gaussian white noise process, such that 

$$
\begin{align}
w_t &\sim \mathcal{N} (0,\sigma ^2)\\\\
\mathrm{E}[w_nw_m] &= \cases {\sigma^2 & n=m\\0& \text{otherwise}}
\end{align}
$$

i.e. GPS measurement = noisy position data.

### Generating Data

We will define an acceleration sequence corresponding to different scinerios, and then iterativly generate the states $\bf{x_t}$

$$
\mathbf{x_{t+1}} = \begin{bmatrix}
p_{t} + v_{t}\Delta t + \frac 12 a_t \Delta t^2 \\
v_t + a_t \Delta t
\end{bmatrix}
= \begin{bmatrix}
1 & \Delta t \\
0 & 1
\end{bmatrix}\mathbf{x_t} +
\begin{bmatrix}
\frac 12 \Delta t^2 \\
\Delta t
\end{bmatrix} 
a_t = \mathbf{F}\mathbf{x_t} + \mathbf{B}a_t
$$

### Kalman Filter

Our system is assumed to have no process noise, and the only noise is in the measurement. The Kalman Filter will be used to estimate the state of the vehicle based on the noisy GPS measurements.

A Kalman filter is a recursive algorithm that estimates the state of a dynamic system from a series of noisy measurements and a mathematical model of the system. It consists of two main steps: prediction and update.

We denote the posterior state estimate at time $t$ by $\hat{\mathbf{x}}_t$ and its associated estimation error covariance by $\mathbf{P}_t$. 
The corresponding prior state estimate and error covariance, before incorporating the measurement at time $t$, are denoted by $\hat{\mathbf{x}}_{t\mid t-1}$ and $\mathbf{P}_{t\mid t-1}$, respectively.
1. Prediction Step:
   - Predict the next state based on the previous state and the system model.
   - Predict the uncertainty of the next state using the system model and previous uncertainty.
    
    Prediction equations:

    $\hat{\mathbf{x}}_{t\mid t-1} = \mathbf{F}\hat{\mathbf{x}}_{t-1} + \mathbf{B} a_{t-1}$

    $\mathbf{P}_{t\mid t-1} = \mathbf{F}\mathbf{P}_{t-1}\mathbf{F}^T$


2. Update Step:
   - Calculate the optimal Kalman Gain, $\mathbf{K_t}$ based on the predicted uncertainty and the measurement noise. This determines how much to weight the new measurement versus the predicted state.
   - Update the predicted state based on the error between the measurement and predicted measurement(called _innovation_), weighted by the Kalman Gain.
   - Update the uncertainty of the state estimate.

    Update equations:

    $\mathbf{K}_t = \frac{\mathbf{P}_{t\mid t-1}\mathbf{H}^T}{\mathbf{H}\mathbf{P}_{t\mid t-1}\mathbf{H}^T + \sigma ^2}$

    $\hat{\mathbf{x}}_t = \hat{\mathbf{x}}_{t\mid t-1} + \mathbf{K}_t(z_t - \mathbf{H}\hat{\mathbf{x}}_{t\mid t-1})$

    $\mathbf{P}_t = (\mathbf{I} - \mathbf{K}_t\mathbf{H})\mathbf{P}_{t\mid t-1}$