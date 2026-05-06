from environment import make_default_room
from strategies import min_distance_to_humans, strategy_hard
from visuals import animate_path, render_static


def main():
    env = make_default_room()
    print(f"Room: {env.width}x{env.height} cells")

    path, info, label = strategy_hard(env)
    if path is None:
        print(f"ERROR: no path found for {label}")
        return

    info["min_dist_m"] = min_distance_to_humans(path, env)

    print(f"\n{label}:")
    print(f"  Path length: {len(path)} cells")
    print(f"  Path cost:   {info['path_cost']:.3f}")
    print(f"  Expanded:    {info['expanded']} nodes")
    print(f"  Min distance to human: {info['min_dist_m']:.3f} m")

    render_static(env, path, info,
                  title="Strategy 2: humans as obstacles",
                  save_path="hard_path.png")
    animate_path(env, path,
                 title="Strategy 2: humans as obstacles",
                 save_path="hard_animation.gif", fps=12)
    print("Done.")


if __name__ == "__main__":
    main()
