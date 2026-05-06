from environment import make_default_room
from strategies import (build_social_cost_field, min_distance_to_humans,
                        strategy_hard, strategy_ignore, strategy_soft)
from visuals import render_comparison


SIGMA_CELLS = 6.0
ALPHA = 8.0


def main():
    env = make_default_room()
    print(f"Room: {env.width}x{env.height} cells")

    results = []
    for strat_fn, kwargs in [
        (strategy_ignore, {}),
        (strategy_hard, {}),
        (strategy_soft, dict(sigma_cells=SIGMA_CELLS, alpha=ALPHA)),
    ]:
        path, info, label = strat_fn(env, **kwargs)
        info["min_dist_m"] = min_distance_to_humans(path, env)
        results.append((path, info, label))

        print(f"\n{label}:")
        print(f"  Path length: {len(path)} cells")
        print(f"  Path cost:   {info['path_cost']:.3f}")
        print(f"  Expanded:    {info['expanded']} nodes")
        print(f"  Min distance to human: {info['min_dist_m']:.3f} m")

    cost_field = build_social_cost_field(env,
                                         sigma_cells=SIGMA_CELLS,
                                         alpha=ALPHA)

    print("\nRendering side-by-side comparison...")
    render_comparison(env, results,
                      save_path="comparison.png",
                      cost_field=cost_field)
    print("Done.")


if __name__ == "__main__":
    main()
