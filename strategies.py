import numpy as np

from astar import astar
from environment import Environment


def min_distance_to_humans(path, env: Environment) -> float:
    """Smallest Euclidean distance (in meters) from any cell on the
    path to any human in the env."""
    if path is None or len(path) == 0 or len(env.humans) == 0:
        return float("inf")

    min_d = float("inf")
    for (cx, cy) in path:
        for h in env.humans:
            dx = cx - h.x
            dy = cy - h.y
            d_cells = (dx * dx + dy * dy) ** 0.5
            d_meters = d_cells * env.cell_size
            if d_meters < min_d:
                min_d = d_meters
    return min_d


def strategy_ignore(env: Environment):
    """Plain A*. Robot has no idea humans exist."""
    grid = env.build_grid(humans_as_obstacles=False)
    path, info = astar(grid, env.start, env.goal)
    return path, info, "Strategy 1: Ignore humans"


def strategy_hard(env: Environment, human_footprint_radius: int = 1):
    """Treat each human's body as a blocked region."""
    grid = env.build_grid(humans_as_obstacles=True,
                          human_footprint_radius=human_footprint_radius)
    path, info = astar(grid, env.start, env.goal)
    return path, info, "Strategy 2: Humans as obstacles"


def build_social_cost_field(env: Environment,
                            sigma_cells: float = 6.0,
                            alpha: float = 8.0) -> np.ndarray:
    """Sum of Gaussian bumps centered on each human.

    cost(c) = alpha * sum_h exp(-||c - h||^2 / (2 * sigma^2))

    sigma_cells = 6 ~= 1.2 m at 0.2 m/cell, which roughly matches
    a person's "personal space" zone.
    """
    H, W = env.height, env.width
    field = np.zeros((H, W), dtype=np.float64)
    yy, xx = np.meshgrid(np.arange(H), np.arange(W), indexing="ij")
    two_sigma_sq = 2.0 * sigma_cells * sigma_cells
    for h in env.humans:
        dx = xx - h.x
        dy = yy - h.y
        d_sq = dx * dx + dy * dy
        field += alpha * np.exp(-d_sq / two_sigma_sq)
    return field


def strategy_soft(env: Environment,
                  sigma_cells: float = 6.0,
                  alpha: float = 8.0):
    """Humans are not blocked, but cells near them are expensive to traverse."""
    grid = env.build_grid(humans_as_obstacles=False)
    cost_field = build_social_cost_field(env, sigma_cells=sigma_cells,
                                         alpha=alpha)
    path, info = astar(grid, env.start, env.goal, cost_field=cost_field)
    info["sigma_cells"] = sigma_cells
    info["alpha"] = alpha
    return path, info, "Strategy 3: Soft social cost"
