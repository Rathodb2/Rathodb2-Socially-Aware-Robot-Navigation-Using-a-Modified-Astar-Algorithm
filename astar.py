import heapq
import math
from typing import Callable, Optional, Tuple

import numpy as np

from environment import OBSTACLE


# (dx, dy, step_cost) for 8-connected motion
NEIGHBORS_8 = [
    (1, 0, 1.0), (-1, 0, 1.0), (0, 1, 1.0), (0, -1, 1.0),
    (1, 1, math.sqrt(2)), (1, -1, math.sqrt(2)),
    (-1, 1, math.sqrt(2)), (-1, -1, math.sqrt(2)),
]


def octile_heuristic(a: Tuple[int, int], b: Tuple[int, int]) -> float:
    dx = abs(a[0] - b[0])
    dy = abs(a[1] - b[1])
    return max(dx, dy) + (math.sqrt(2) - 1) * min(dx, dy)


def astar(grid: np.ndarray,
          start: Tuple[int, int],
          goal: Tuple[int, int],
          cost_field: Optional[np.ndarray] = None,
          heuristic: Callable = octile_heuristic):
    H, W = grid.shape

    def passable(x, y):
        return 0 <= x < W and 0 <= y < H and grid[y, x] != OBSTACLE

    if not passable(*start) or not passable(*goal):
        return None, {"expanded": 0, "path_cost": float("inf"),
                      "reason": "start or goal blocked"}

    open_heap = []
    counter = 0
    g_score = {start: 0.0}
    came_from = {}
    heapq.heappush(open_heap, (heuristic(start, goal), counter, start))

    expanded = 0
    closed = set()

    while open_heap:
        _, _, current = heapq.heappop(open_heap)
        if current in closed:
            continue
        closed.add(current)
        expanded += 1

        if current == goal:
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            path.reverse()
            return path, {"expanded": expanded, "path_cost": g_score[goal]}

        cx, cy = current
        for dx, dy, step in NEIGHBORS_8:
            nx, ny = cx + dx, cy + dy
            if not passable(nx, ny):
                continue
            # don't cut diagonally through a corner of two walls
            if dx != 0 and dy != 0:
                if not passable(cx + dx, cy) or not passable(cx, cy + dy):
                    continue

            extra = cost_field[ny, nx] if cost_field is not None else 0.0
            tentative_g = g_score[current] + step + extra

            neighbor = (nx, ny)
            if tentative_g < g_score.get(neighbor, float("inf")):
                g_score[neighbor] = tentative_g
                came_from[neighbor] = current
                f = tentative_g + heuristic(neighbor, goal)
                counter += 1
                heapq.heappush(open_heap, (f, counter, neighbor))

    return None, {"expanded": expanded, "path_cost": float("inf"),
                  "reason": "no path"}
