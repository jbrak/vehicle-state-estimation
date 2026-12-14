# Copilot instructions

## Project

This Python project compares vehicle-state estimation approaches, including Kalman filters and machine learning. The state is position and velocity; acceleration drives the simulation, and GPS measurements are noisy position observations.

## Development

- Requires Python 3.12 or newer.
- Manage dependencies with `uv`; runtime dependencies are NumPy and Matplotlib, with pytest, Ruff, and mypy in the development group.
- Keep implementation code under `src/` and tests under `tests/`.
- Use type hints and follow PEP 8. Prefer NumPy operations where they make the numerical code clearer.
- Keep simulation behavior deterministic unless randomness is explicitly requested; make noise generation reproducible when adding stochastic behavior.
- Add or update tests for behavior changes.

## Validation

- Run tests with `uv run pytest`.
- Run lint checks with `uv run ruff check src tests`.
- Run type checks with `uv run mypy src` when changing typed Python code.
