from dataclasses import dataclass, field
from typing import List, Tuple

import numpy as np


FREE = 0
OBSTACLE = 1


@dataclass
class Furniture:
    name: str
    kind: str
    x: int
    y: int
    w: int
    h: int
    blocks: bool = True

    def cells(self):
        return [(yy, xx)
                for yy in range(self.y, self.y + self.h)
                for xx in range(self.x, self.x + self.w)]


@dataclass
class Human:
    x: int
    y: int
    name: str = "Person"


@dataclass
class Environment:
    width: int
    height: int
    cell_size: float = 0.2
    furniture: List[Furniture] = field(default_factory=list)
    humans: List[Human] = field(default_factory=list)
    start: Tuple[int, int] = (0, 0)
    goal: Tuple[int, int] = (0, 0)

    def build_grid(self, humans_as_obstacles: bool = False,
                   human_footprint_radius: int = 1) -> np.ndarray:
        grid = np.zeros((self.height, self.width), dtype=np.int8)
        for f in self.furniture:
            if not f.blocks:
                continue
            for (yy, xx) in f.cells():
                if 0 <= yy < self.height and 0 <= xx < self.width:
                    grid[yy, xx] = OBSTACLE
        if humans_as_obstacles:
            r = human_footprint_radius
            for h in self.humans:
                for dy in range(-r, r + 1):
                    for dx in range(-r, r + 1):
                        yy, xx = h.y + dy, h.x + dx
                        if 0 <= yy < self.height and 0 <= xx < self.width:
                            grid[yy, xx] = OBSTACLE
        return grid


def _wall_segments(x_start, y, length, gap_start=None, gap_len=0,
                   horizontal=True, thickness=1):
    """Wall along a line, optionally with a doorway gap."""
    segs = []
    if horizontal:
        if gap_start is None:
            segs.append(Furniture("Wall", "wall", x_start, y, length, thickness))
        else:
            left_len = gap_start - x_start
            if left_len > 0:
                segs.append(Furniture("Wall", "wall", x_start, y,
                                      left_len, thickness))
            right_start = gap_start + gap_len
            right_len = (x_start + length) - right_start
            if right_len > 0:
                segs.append(Furniture("Wall", "wall", right_start, y,
                                      right_len, thickness))
    else:
        if gap_start is None:
            segs.append(Furniture("Wall", "wall", x_start, y, thickness, length))
        else:
            bottom_len = gap_start - y
            if bottom_len > 0:
                segs.append(Furniture("Wall", "wall", x_start, y,
                                      thickness, bottom_len))
            top_start = gap_start + gap_len
            top_len = (y + length) - top_start
            if top_len > 0:
                segs.append(Furniture("Wall", "wall", x_start, top_start,
                                      thickness, top_len))
    return segs


def make_house() -> Environment:
    # 50 x 80 cells at 0.2 m/cell -> 10m x 16m house
    W, H = 50, 80
    env = Environment(width=W, height=H)

    # outer walls
    env.furniture.append(Furniture("Wall", "wall", 0, 0, W, 1))
    env.furniture.append(Furniture("Wall", "wall", 0, H - 1, W, 1))
    env.furniture.append(Furniture("Wall", "wall", 0, 0, 1, H))
    env.furniture.append(Furniture("Wall", "wall", W - 1, 0, 1, H))

    # entry / kitchen wall, 2 cells thick, with a doorway
    DOOR_X, DOOR_W = 21, 8
    env.furniture.extend(_wall_segments(
        x_start=1, y=24, length=W - 2,
        gap_start=DOOR_X, gap_len=DOOR_W, horizontal=True))
    env.furniture.extend(_wall_segments(
        x_start=1, y=25, length=W - 2,
        gap_start=DOOR_X, gap_len=DOOR_W, horizontal=True))

    # entry
    env.furniture.append(Furniture("Closet", "closet", x=33, y=4, w=10, h=6))
    env.furniture.append(Furniture("Entry Table", "entry_table", x=6, y=4, w=10, h=4))
    env.furniture.append(Furniture("Plant", "plant", x=4, y=15, w=3, h=3))

    # kitchen / dining
    env.furniture.append(Furniture("Counter", "kitchen_counter", x=1, y=44, w=14, h=4))
    env.furniture.append(Furniture("Fridge", "fridge", x=15, y=44, w=4, h=4))
    env.furniture.append(Furniture("Stove", "stove", x=42, y=44, w=7, h=4))
    env.furniture.append(Furniture("Dining Table", "dining_table", x=18, y=32, w=14, h=6))
    env.furniture.append(Furniture("Chair", "chair", x=20, y=29, w=3, h=2))
    env.furniture.append(Furniture("Chair", "chair", x=27, y=29, w=3, h=2))
    env.furniture.append(Furniture("Chair", "chair", x=20, y=39, w=3, h=2))
    env.furniture.append(Furniture("Chair", "chair", x=27, y=39, w=3, h=2))
    env.furniture.append(Furniture("Plant", "plant", x=44, y=28, w=3, h=3))

    # living room
    env.furniture.append(Furniture("Sofa", "sofa", x=4, y=60, w=6, h=10))
    env.furniture.append(Furniture("Coffee Table", "coffee_table", x=12, y=63, w=8, h=4))
    env.furniture.append(Furniture("Lamp", "lamp", x=3, y=74, w=3, h=3))
    env.furniture.append(Furniture("Lamp", "lamp", x=42, y=74, w=3, h=3))
    env.furniture.append(Furniture("End Table", "entry_table", x=39, y=68, w=8, h=5))
    env.furniture.append(Furniture("Plant", "plant", x=33, y=58, w=3, h=3))

    env.humans.append(Human(x=12, y=38, name="Alice"))
    env.humans.append(Human(x=37, y=42, name="Bob"))

    env.start = (24, 3)
    env.goal = (W - 5, H - 5)
    return env


make_default_room = make_house


if __name__ == "__main__":
    env = make_house()
    grid = env.build_grid()
    print(f"Grid: {grid.shape}, obstacles: {np.sum(grid == OBSTACLE)}, "
          f"free: {np.sum(grid == FREE)}")
    print(f"Start: {env.start}, Goal: {env.goal}")
