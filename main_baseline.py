from environment import make_default_room
from strategies import min_distance_to_humans, strategy_ignore
from visuals import animate_path, render_static


def main():
    env = make_default_room()
    print(f"Room: {env.width}x{env.height} cells "
          f"({env.width * env.cell_size:.1f}m x {env.height * env.cell_size:.1f}m)")

    path, info, label = strategy_ignore(env)
    if path is None:
        print("ERROR: no path found")
        return

    info["min_dist_m"] = min_distance_to_humans(path, env)

    print(f"\n{label}:")
    print(f"  Path length: {len(path)} cells")
    print(f"  Path cost:   {info['path_cost']:.3f}")
    print(f"  Expanded:    {info['expanded']} nodes")
    print(f"  Min distance to human: {info['min_dist_m']:.3f} m")

    render_static(env, path, info,
                  title="Strategy 1: robot ignores humans",
                  save_path="baseline_path.png")
    animate_path(env, path,
                 title="Strategy 1: robot ignores humans",
                 save_path="baseline_animation.gif", fps=12)
    print("Done.")


if __name__ == "__main__":
    main()
