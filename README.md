# Socially-Aware Indoor Navigation with A*

A small simulator that compares three ways a household robot can plan a path
through a room with people in it:

1. **Ignore humans** — vanilla A*. The robot may walk straight through a person.
2. **Humans as obstacles** — each person's body is treated as a wall.
3. **Soft social cost** — humans are surrounded by a Gaussian "personal space"
   field; the planner is free to pass close by, but it pays for it.

The third strategy is the interesting one: the robot trades a slightly longer
path for one that doesn't crowd anybody.

## Demo

| Strategy | Result |
| --- | --- |
| 1. Ignore humans | ![baseline](baseline_path.png) |
| 2. Humans as obstacles | ![hard](hard_path.png) |
| 3. Soft social cost | ![soft](soft_path.png) |

Side-by-side comparison: `comparison.png`.

## Layout

```
.
├── astar.py            # 8-connected A* with optional cost-field term
├── environment.py      # the 50x80 cell house + furniture + people
├── strategies.py       # the three planning strategies + metric
├── visuals.py          # matplotlib drawing of the room, paths, animations
├── main_baseline.py    # run strategy 1
├── main_hard.py        # run strategy 2
├── main_soft.py        # run strategy 3
└── main_compare.py     # run all three and produce comparison.png
```

The room is 50 x 80 cells at 0.2 m / cell, so 10 m x 16 m, split into entry,
kitchen / dining, and a living room. Two people stand in the kitchen.

## Running

```bash
pip install -r requirements.txt

python main_compare.py     # the headline figure
python main_baseline.py    # strategy 1 alone (PNG + GIF)
python main_hard.py        # strategy 2 alone
python main_soft.py        # strategy 3 alone
```

Each `main_*.py` saves a PNG of the path and a GIF of the robot walking it.

## Soft cost field

The cost added to a cell `c` is

```
cost(c) = alpha * sum_h exp(-||c - h||^2 / (2 * sigma^2))
```

with `sigma = 6 cells = 1.2 m` and `alpha = 8` by default. Both knobs live at
the top of `main_soft.py` and `main_compare.py`.

## Metric

The headline number is `min_distance_to_humans(path, env)` in
`strategies.py` — the closest the robot ever gets to a person along the
whole path. Bigger is more polite.

Typical numbers on the default room:

| Strategy | Path length | Cost | Min dist to human |
| --- | --- | --- | --- |
| Ignore | 73 cells | 82.4 | 0.00 m |
| Humans as obstacles | 73 cells | 82.4 | 0.40 m |
| Soft social cost | 80 cells | 142.0 | 1.28 m |
