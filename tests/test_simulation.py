import numpy as np
import pytest

from src.simulation import gps_measurement, simulate


# Each acceleration value drives one transition from x_t to x_(t+1).
# With dt=1, the README's equations reduce to:
#   position_(t+1) = position_t + velocity_t + 0.5 * acceleration_t
#   velocity_(t+1) = velocity_t + acceleration_t
# The expected rows include x0 first, followed by one state for each of the
# three acceleration values. This checks both the physics and the output length.
@pytest.mark.parametrize(
    ("accelerations", "initial_state", "expected_states"),
    [
        (
            [0, 0, 0],
            [0, 0],
            [[0, 0], [0, 0], [0, 0], [0, 0]],
        ),
        (
            [0, 0, 0],
            [0, 1],
            [[0, 1], [1, 1], [2, 1], [3, 1]],
        ),
        (
            [1, 1, 1],
            [0, 0],
            [[0, 0], [0.5, 1], [2, 2], [4.5, 3]],
        ),
        (
            [-1, -1, -1],
            [0, 1],
            [[0, 1], [0.5, 0], [0, -1], [-1.5, -2]],
        ),
    ],
)
def test_simulate(accelerations, initial_state, expected_states):
    # Convert the scenario inputs to arrays because simulate operates on NumPy
    # vectors; compare the complete trajectory against the hand-calculated one.
    states = simulate(
        np.array(accelerations),
        dt=1,
        x0=np.array(initial_state),
    )

    np.testing.assert_allclose(states, expected_states)


def test_gps_measurement_adds_seeded_noise_to_position():
    states = np.array([[0, 4], [1.5, 3], [4, 2]])
    scale = 0.25

    # Use two generators with the same seed: one for the function under test,
    # and one to independently calculate the expected Gaussian noise sequence.
    # This makes the test deterministic while confirming noise is added to
    # position only (velocity is not part of the GPS measurement).
    rng = np.random.default_rng(seed=42)
    expected_rng = np.random.default_rng(seed=42)
    expected_measurements = states[:, 0] + expected_rng.normal(
        0,
        scale,
        size=len(states),
    )

    measurements = gps_measurement(states, scale=scale, rng=rng)

    np.testing.assert_allclose(measurements, expected_measurements)