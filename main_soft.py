from environment import make_default_room
from strategies import (build_social_cost_field, min_distance_to_humans,
                        strategy_soft)
from visuals import animate_path, render_static


SIGMA_CELLS = 6.0   # ~1.2 m personal-space radius at 0.2 m/cell
ALPHA = 8.0         # peak penalty at the human's location


def main():
    env = make_default_room()
    print(f"Room: {env.width}x{env.height} cells")
    print(f"Sigma: {SIGMA_CELLS} cells = {SIGMA_CELLS * env.cell_size:.2f} m")
    print(f"Alpha: {ALPHA}")

    path, info, label = strategy_soft(env, sigma_cells=SIGMA_CELLS, alpha=ALPHA)
    if path is None:
        print(f"ERROR: no path found for {label}")
        return

    info["min_dist_m"] = min_distance_to_humans(path, env)

    print(f"\n{label}:")
    print(f"  Path length: {len(path)} cells")
    print(f"  Path cost:   {info['path_cost']:.3f}")
    print(f"  Expanded:    {info['expanded']} nodes")
    print(f"  Min distance to human: {info['min_dist_m']:.3f} m")

    cost_field = build_social_cost_field(env,
                                         sigma_cells=SIGMA_CELLS,
                                         alpha=ALPHA)

    render_static(env, path, info,
                  title="Strategy 3: soft social cost (Gaussian)",
                  save_path="soft_path.png",
                  cost_field=cost_field)
    animate_path(env, path,
                 title="Strategy 3: soft social cost (Gaussian)",
                 save_path="soft_animation.gif", fps=12,
                 cost_field=cost_field)
    print("Done.")


if __name__ == "__main__":
    main()
