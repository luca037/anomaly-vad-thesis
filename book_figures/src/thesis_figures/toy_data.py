"""Shared toy datasets and diffusion-process simulations.

These are used by the Chapter 9 figure scripts.  The spiral dataset matches the
construction used in the book's supporting code (``smalldiffusion.Swissroll``).
"""

from __future__ import annotations

import numpy as np

# Defaults for the book's two-pixel spiral dataset.
SPIRAL_TMIN = np.pi / 2
SPIRAL_TMAX = 5 * np.pi
SPIRAL_N = 100


def swissroll(tmin: float = SPIRAL_TMIN, tmax: float = SPIRAL_TMAX,
              n: int = SPIRAL_N, center=(0.0, 0.0), scale: float = 1.0):
    """A 2-D Archimedean spiral of ``n`` points (the toy image dataset).

    ``t`` runs from ``tmin`` to ``tmin + tmax`` and the radius is ``t / tmax``,
    so with the defaults the radius is between 0.1 and 1.1 and the spiral makes
    2.5 turns.  Returns an ``(n, 2)`` array.
    """
    t = tmin + np.linspace(0.0, 1.0, n) * tmax
    x = t * np.cos(t) / tmax * scale + center[0]
    y = t * np.sin(t) / tmax * scale + center[1]
    return np.stack([x, y], axis=1)


def nearest_index(points: np.ndarray, target) -> int:
    """Index of the row of ``points`` closest to ``target``."""
    return int(np.argmin(np.linalg.norm(points - np.asarray(target), axis=1)))


# --------------------------------------------------------------------------- #
# Noise schedules
# --------------------------------------------------------------------------- #

def sigma_cosine(n_steps: int = 100, sigma_max: float = 1.0,
                 s: float = 0.008) -> np.ndarray:
    """Cumulative noise level ``sigma_t`` for t = 0..n_steps.

    Uses the cosine schedule of Nichol & Dhariwal (2021) rescaled so that the
    final value is exactly ``sigma_max``.  Early steps add little noise and the
    middle steps add most of it, which matches the look of Figure 9.16.
    """
    t = np.arange(n_steps + 1)
    alpha_bar = np.cos(((t / n_steps) + s) / (1 + s) * np.pi / 2) ** 2
    sigma = np.sqrt(np.clip(1.0 - alpha_bar, 0.0, None))
    return sigma / sigma[-1] * sigma_max


def sigma_loglinear(n_steps: int = 100, sigma_min: float = 0.01,
                    sigma_max: float = 1.0) -> np.ndarray:
    """Log-linear cumulative noise schedule (as in the smalldiffusion package)."""
    t = np.arange(n_steps + 1)
    return sigma_min * (sigma_max / sigma_min) ** (t / n_steps)


# --------------------------------------------------------------------------- #
# Random walks
# --------------------------------------------------------------------------- #

def random_walk(start, steps: int = 100, sigma: float = 0.10, seed: int = 0):
    """Constant-step Gaussian random walk (used for Figure 9.15).

    Returns an ``(steps + 1, 2)`` array whose first row is ``start``.
    """
    start = np.asarray(start, dtype=float)
    rng = np.random.default_rng(seed)
    increments = rng.normal(0.0, sigma, size=(steps, 2))
    return np.vstack([start, start + np.cumsum(increments, axis=0)])


def schedule_from_t(t, sigma_min=0.02, sigma_max=3.0):
    """Cumulative noise level for a normalised time ``t`` in [0, 1].

    Uses a log-linear schedule ``sigma = sigma_min * (sigma_max / sigma_min)**t``
    so that ``t = 0`` is (almost) no noise and ``t = 1`` is maximum noise.
    """
    return sigma_min * (sigma_max / sigma_min) ** np.asarray(t, dtype=float)


def denoising_field(grid: np.ndarray, data: np.ndarray, sigma: float):
    """The denoising direction ``E[y | x] - x`` at every point of ``grid``.

    ``data`` are the clean samples and the conditional expectation uses a
    Gaussian kernel of bandwidth ``sigma``.  For large ``sigma`` the field
    points smoothly to the data mean; for small ``sigma`` it resolves the
    individual data points.  Returns an array shaped like ``grid``.
    """
    grid = np.asarray(grid, dtype=float)
    data = np.asarray(data, dtype=float)
    d2 = ((grid[:, None, :] - data[None, :, :]) ** 2).sum(-1)
    logits = -d2 / (2.0 * sigma ** 2)
    logits -= logits.max(axis=1, keepdims=True)
    weights = np.exp(logits)
    weights /= weights.sum(axis=1, keepdims=True)
    return (weights[..., None] * (data[None, :, :] - grid[:, None, :])).sum(axis=1)


def reverse_sample(data: np.ndarray, sigmas: np.ndarray, x_init: np.ndarray,
                   method: str = "ddpm", seed: int = 0):
    """Run DDPM or DDIM reverse (generation) sampling on the toy dataset.

    ``sigmas`` is the *decreasing* noise schedule (largest first).  ``x_init``
    are the starting points (usually ``sigma_max * noise``).  The denoising
    field is the analytic ``E[y | x] - x`` of a Gaussian kernel density
    estimate, so the predicted noise is ``eps = -(E[y | x] - x) / sigma``.

    ``method='ddpm'`` adds the stochastic term (mu = 0.5), ``method='ddim'``
    is the deterministic ODE (mu = 0, no noise).  Returns an array of shape
    ``(len(sigmas), N, 2)`` holding every step of every trajectory.
    """
    data = np.asarray(data, dtype=float)
    x = np.array(x_init, dtype=float)
    rng = np.random.default_rng(seed)
    mu = 0.5 if method == "ddpm" else 0.0

    trajectory = [x.copy()]
    for s, s_next in zip(sigmas[:-1], sigmas[1:]):
        eps = -denoising_field(x, data, s) / s
        s_p = (s_next / s ** mu) ** (1.0 / (1.0 - mu))
        x = x - (s - s_p) * eps
        if method == "ddpm":
            eta = np.sqrt(max(s_next ** 2 - s_p ** 2, 0.0))
            x = x + eta * rng.normal(0.0, 1.0, x.shape)
        trajectory.append(x.copy())
    return np.array(trajectory)


def forward_trajectories(x0: np.ndarray, sigmas: np.ndarray, seed: int = 0):
    """Simulate the forward diffusion Markov chain for every point in ``x0``.

    ``sigmas`` is the cumulative noise level at every step (length ``T + 1``).
    The increment at step ``t`` has standard deviation
    ``sqrt(sigmas[t]**2 - sigmas[t-1]**2)`` so that the marginal at step ``t`` is
    ``x0 + sigmas[t] * N(0, I)``.

    Returns an array of shape ``(T + 1, len(x0), 2)``: ``walks[t, i]`` is the
    position of point ``i`` at step ``t`` (``walks[0] == x0``).
    """
    x0 = np.asarray(x0, dtype=float)
    rng = np.random.default_rng(seed)
    step_std = np.sqrt(np.clip(np.diff(sigmas ** 2), 0.0, None))
    increments = rng.normal(0.0, 1.0, size=(len(step_std),) + x0.shape)
    increments *= step_std[:, None, None]
    walked = np.concatenate([np.zeros((1,) + x0.shape), np.cumsum(increments, axis=0)])
    return x0[None, :, :] + walked
