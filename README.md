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

The GPS data will provide an input of:

$$
z_t = p_t + w_t
$$

Where $w_t$ is a white noise function, such that 

$$
\begin{align}
w_t &\sim \mathcal{N} (0,\sigma ^2)\\\\
\mathrm{E}[w_nw_m] &= \cases {\sigma^2 & n=m\\0& \text{otherwise}}
\end{align}
$$

i.e. GPS input = noisy position data.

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
a_t
$$

