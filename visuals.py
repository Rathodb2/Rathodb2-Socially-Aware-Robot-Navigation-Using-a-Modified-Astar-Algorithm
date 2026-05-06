import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Rectangle

from environment import Environment


COLOR_FLOOR_LIVING  = "#E8D4B0"
COLOR_FLOOR_KITCHEN = "#DDD8CC"
COLOR_FLOOR_ENTRY   = "#D4D0C4"
COLOR_WALL          = "#3B3B3B"
COLOR_TEXT          = "#1A1A1A"
COLOR_GOAL          = "#2563EB"
COLOR_PATH          = "#FF8500"
COLOR_RING          = "#D7263D"


def draw_sofa(ax, x, y, w, h, name=""):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle="round,pad=0.02,rounding_size=0.4",
                                facecolor="#6B5A4D", edgecolor="#3D2E22",
                                linewidth=1.2, zorder=2))
    n_cushions = max(1, h // 3)
    cushion_h = (h - 1.5) / n_cushions
    for i in range(n_cushions):
        ax.add_patch(FancyBboxPatch((x + 0.6, y + 0.75 + i * cushion_h),
                                    w - 1.2, cushion_h * 0.85,
                                    boxstyle="round,pad=0.02,rounding_size=0.3",
                                    facecolor="#A8907A", edgecolor="#6B5A4D",
                                    linewidth=0.8, zorder=3))
    ax.text(x + w/2, y + h/2, "Sofa", ha="center", va="center",
            color="white", fontsize=7, fontweight="bold", zorder=4)


def draw_coffee_table(ax, x, y, w, h, name=""):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle="round,pad=0.02,rounding_size=0.3",
                                facecolor="#8B6F47", edgecolor="#4A3826",
                                linewidth=1.2, zorder=2))
    for i in range(2):
        ax.plot([x + 0.5, x + w - 0.5],
                [y + h * (0.35 + i * 0.3), y + h * (0.35 + i * 0.3)],
                color="#6B5435", linewidth=0.6, alpha=0.7, zorder=3)
    ax.text(x + w/2, y + h/2, "Coffee", ha="center", va="center",
            color="white", fontsize=6.5, fontweight="bold", zorder=4)


def draw_lamp(ax, x, y, w, h, name=""):
    cx, cy = x + w/2, y + h/2
    ax.add_patch(Circle((cx, cy), max(w, h) * 0.7,
                        facecolor="#FFE082", edgecolor=None,
                        alpha=0.35, zorder=2))
    ax.add_patch(Circle((cx, cy), min(w, h) * 0.45,
                        facecolor="#F5DEB3", edgecolor="#8B6F47",
                        linewidth=1.0, zorder=3))
    ax.add_patch(Circle((cx, cy), min(w, h) * 0.18,
                        facecolor="#FFF59D", edgecolor="#D4A017",
                        linewidth=0.8, zorder=4))


def draw_plant(ax, x, y, w, h, name=""):
    cx = x + w/2
    ax.add_patch(FancyBboxPatch((x + 0.3, y), w - 0.6, h * 0.4,
                                boxstyle="round,pad=0.01,rounding_size=0.15",
                                facecolor="#B5651D", edgecolor="#6B3410",
                                linewidth=1.0, zorder=2))
    leaf_y = y + h * 0.55
    for dx, color in [(-0.4, "#2E7D32"), (0.4, "#388E3C"), (0.0, "#43A047")]:
        ax.add_patch(Circle((cx + dx, leaf_y + abs(dx) * 0.3),
                            min(w, h) * 0.35,
                            facecolor=color, edgecolor="#1B5E20",
                            linewidth=0.6, zorder=3))


def draw_rug(ax, x, y, w, h, name=""):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle="round,pad=0.02,rounding_size=0.4",
                                facecolor="#C8553D", edgecolor="#7A2E1F",
                                linewidth=1.0, alpha=0.55, zorder=1))
    ax.add_patch(FancyBboxPatch((x + 1.2, y + 1.2), w - 2.4, h - 2.4,
                                boxstyle="round,pad=0.02,rounding_size=0.3",
                                facecolor="#E07856", edgecolor="#7A2E1F",
                                linewidth=0.7, alpha=0.55, zorder=1))
    ax.add_patch(Circle((x + w/2, y + h/2), min(w, h) * 0.18,
                        facecolor="#F5C7A8", edgecolor="#7A2E1F",
                        linewidth=0.7, alpha=0.55, zorder=1))


def draw_fridge(ax, x, y, w, h, name=""):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle="round,pad=0.02,rounding_size=0.2",
                                facecolor="#ECECEC", edgecolor="#888",
                                linewidth=1.2, zorder=2))
    ax.plot([x + 0.3, x + w - 0.3], [y + h * 0.55, y + h * 0.55],
            color="#888", linewidth=1.0, zorder=3)
    ax.add_patch(Rectangle((x + w * 0.78, y + h * 0.15),
                           0.15, h * 0.3, facecolor="#666", zorder=3))
    ax.add_patch(Rectangle((x + w * 0.78, y + h * 0.65),
                           0.15, h * 0.3, facecolor="#666", zorder=3))
    ax.text(x + w/2, y + h * 0.85, "Fridge", ha="center", va="center",
            color="#444", fontsize=5.5, fontweight="bold", zorder=4)


def draw_stove(ax, x, y, w, h, name=""):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle="round,pad=0.02,rounding_size=0.2",
                                facecolor="#2C2C2C", edgecolor="#0E0E0E",
                                linewidth=1.2, zorder=2))
    burner_r = min(w, h) * 0.18
    for fx, fy in [(0.28, 0.7), (0.72, 0.7), (0.28, 0.3), (0.72, 0.3)]:
        ax.add_patch(Circle((x + w * fx, y + h * fy), burner_r,
                            facecolor="#1A1A1A", edgecolor="#666",
                            linewidth=0.8, zorder=3))
        ax.add_patch(Circle((x + w * fx, y + h * fy), burner_r * 0.55,
                            facecolor="#3A3A3A", edgecolor=None, zorder=4))
    ax.text(x + w/2, y + h * 0.5, "Stove", ha="center", va="center",
            color="#FFD60A", fontsize=5.5, fontweight="bold", zorder=5)


def draw_kitchen_counter(ax, x, y, w, h, name=""):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle="round,pad=0.02,rounding_size=0.15",
                                facecolor="#9E9E9E", edgecolor="#5A5A5A",
                                linewidth=1.0, zorder=2))
    ax.plot([x + w * 0.2, x + w * 0.4], [y + h * 0.7, y + h * 0.5],
            color="#BBB", linewidth=0.5, alpha=0.6, zorder=3)
    ax.plot([x + w * 0.7, x + w * 0.85], [y + h * 0.3, y + h * 0.6],
            color="#BBB", linewidth=0.5, alpha=0.6, zorder=3)
    sx, sy = x + w * 0.55, y + h * 0.25
    ax.add_patch(FancyBboxPatch((sx, sy), w * 0.25, h * 0.5,
                                boxstyle="round,pad=0.02,rounding_size=0.15",
                                facecolor="#454545", edgecolor="#222",
                                linewidth=0.8, zorder=3))
    ax.add_patch(Circle((sx + w * 0.125, sy + h * 0.5), 0.25,
                        facecolor="#888", edgecolor="#444",
                        linewidth=0.5, zorder=4))


def draw_dining_table(ax, x, y, w, h, name=""):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle="round,pad=0.05,rounding_size=0.5",
                                facecolor="#A0826D", edgecolor="#5A4530",
                                linewidth=1.3, zorder=2))
    for i in range(3):
        yy = y + h * (0.25 + i * 0.25)
        ax.plot([x + 0.4, x + w - 0.4], [yy, yy],
                color="#6B5435", linewidth=0.5, alpha=0.6, zorder=3)
    ax.text(x + w/2, y + h/2, "Dining Table", ha="center", va="center",
            color="white", fontsize=7, fontweight="bold", zorder=4)


def draw_chair(ax, x, y, w, h, name=""):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle="round,pad=0.02,rounding_size=0.15",
                                facecolor="#7C5E48", edgecolor="#3D2E22",
                                linewidth=0.9, zorder=2))
    ax.add_patch(Circle((x + w/2, y + h/2), min(w, h) * 0.18,
                        facecolor="#A0826D", edgecolor="#3D2E22",
                        linewidth=0.5, zorder=3))


def draw_closet(ax, x, y, w, h, name=""):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle="round,pad=0.02,rounding_size=0.15",
                                facecolor="#6B4F3A", edgecolor="#2E1F12",
                                linewidth=1.2, zorder=2))
    ax.plot([x + w * 0.5, x + w * 0.5],
            [y + 0.3, y + h - 0.3],
            color="#2E1F12", linewidth=1.0, zorder=3)
    for i, fx in enumerate([0.1, 0.55]):
        ax.add_patch(Rectangle((x + w * fx, y + h * 0.2),
                               w * 0.35, h * 0.6,
                               facecolor="#83624A", edgecolor="#2E1F12",
                               linewidth=0.6, zorder=3))
        ax.add_patch(Circle((x + w * (fx + (0.32 if i == 0 else 0.03)),
                             y + h * 0.5), 0.18,
                            facecolor="#D4A017", edgecolor="#7A5810",
                            linewidth=0.5, zorder=4))
    ax.text(x + w/2, y + h * 0.07, "Closet", ha="center", va="bottom",
            color="white", fontsize=6, fontweight="bold", zorder=5)


def draw_entry_table(ax, x, y, w, h, name=""):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle="round,pad=0.02,rounding_size=0.2",
                                facecolor="#8B6F47", edgecolor="#4A3826",
                                linewidth=1.0, zorder=2))
    ax.add_patch(Circle((x + w * 0.3, y + h * 0.5), min(w, h) * 0.18,
                        facecolor="#C8553D", edgecolor="#4A3826",
                        linewidth=0.6, zorder=3))
    ax.add_patch(Rectangle((x + w * 0.7 - 0.25, y + h * 0.35),
                           0.5, h * 0.45,
                           facecolor="#4A90A4", edgecolor="#2E5C6B",
                           linewidth=0.6, zorder=3))


def draw_wall(ax, x, y, w, h, name=""):
    ax.add_patch(Rectangle((x, y), w, h,
                           facecolor=COLOR_WALL, edgecolor=COLOR_WALL,
                           linewidth=0, zorder=2.5))


KIND_DRAWERS = {
    "sofa": draw_sofa, "coffee_table": draw_coffee_table,
    "lamp": draw_lamp, "plant": draw_plant, "rug": draw_rug,
    "fridge": draw_fridge, "stove": draw_stove,
    "kitchen_counter": draw_kitchen_counter,
    "dining_table": draw_dining_table, "chair": draw_chair,
    "closet": draw_closet, "entry_table": draw_entry_table,
    "wall": draw_wall,
}


def make_robot_icon(ax, x, y, size=2.6, zorder=8):
    half = size / 2
    body = FancyBboxPatch((x - half * 0.85, y - half * 0.85),
                          size * 0.85, size * 0.85,
                          boxstyle="round,pad=0.02,rounding_size=0.45",
                          linewidth=1.5, facecolor="#2D3047",
                          edgecolor="#0E0E1A", zorder=zorder)
    ax.add_patch(body)
    wheel_l = FancyBboxPatch((x - half, y - half * 0.65),
                             size * 0.13, size * 0.65,
                             boxstyle="round,pad=0.01,rounding_size=0.1",
                             facecolor="#0E0E1A", edgecolor="#0E0E1A",
                             zorder=zorder + 1)
    wheel_r = FancyBboxPatch((x + half - size * 0.13, y - half * 0.65),
                             size * 0.13, size * 0.65,
                             boxstyle="round,pad=0.01,rounding_size=0.1",
                             facecolor="#0E0E1A", edgecolor="#0E0E1A",
                             zorder=zorder + 1)
    ax.add_patch(wheel_l)
    ax.add_patch(wheel_r)
    sensor = Circle((x, y + half * 0.15), size * 0.22,
                    facecolor="#FFD60A", edgecolor="#0E0E1A",
                    linewidth=1.0, zorder=zorder + 2)
    ax.add_patch(sensor)
    eye = Circle((x, y + half * 0.55), size * 0.10,
                 facecolor="#FF006E", edgecolor="#0E0E1A",
                 linewidth=0.8, zorder=zorder + 3)
    ax.add_patch(eye)
    return [body, wheel_l, wheel_r, sensor, eye]


def update_robot_icon(parts, x, y, size=2.6):
    body, wheel_l, wheel_r, sensor, eye = parts
    half = size / 2
    body.set_x(x - half * 0.85)
    body.set_y(y - half * 0.85)
    wheel_l.set_x(x - half)
    wheel_l.set_y(y - half * 0.65)
    wheel_r.set_x(x + half - size * 0.13)
    wheel_r.set_y(y - half * 0.65)
    sensor.center = (x, y + half * 0.15)
    eye.center = (x, y + half * 0.55)


def draw_human_icon(ax, x, y, name="", size=2.4, zorder=5):
    body = Ellipse((x, y - size * 0.05),
                   width=size * 1.0, height=size * 0.65,
                   facecolor="#3B82F6", edgecolor="#1E3A8A",
                   linewidth=1.2, zorder=zorder)
    ax.add_patch(body)
    arm_l = Ellipse((x - size * 0.55, y - size * 0.05),
                    width=size * 0.30, height=size * 0.45,
                    facecolor="#3B82F6", edgecolor="#1E3A8A",
                    linewidth=1.0, zorder=zorder)
    arm_r = Ellipse((x + size * 0.55, y - size * 0.05),
                    width=size * 0.30, height=size * 0.45,
                    facecolor="#3B82F6", edgecolor="#1E3A8A",
                    linewidth=1.0, zorder=zorder)
    ax.add_patch(arm_l)
    ax.add_patch(arm_r)
    head = Circle((x, y + size * 0.05), size * 0.32,
                  facecolor="#FCD8B4", edgecolor="#7C2D12",
                  linewidth=1.2, zorder=zorder + 1)
    ax.add_patch(head)
    hair = Circle((x, y + size * 0.05), size * 0.18,
                  facecolor="#3B2F1E", edgecolor=None,
                  alpha=0.85, zorder=zorder + 2)
    ax.add_patch(hair)
    if name:
        ax.text(x, y - size * 0.7, name,
                ha="center", va="top", color="#1E3A8A",
                fontsize=8.5, fontweight="bold", zorder=zorder + 3)


def draw_goal(ax, x, y, zorder=6):
    ax.plot(x + 0.5, y + 0.5, marker="*", markersize=22,
            color=COLOR_GOAL, markeredgecolor="black",
            markeredgewidth=1.0, zorder=zorder)
    ax.text(x + 0.5, y + 1.8, "GOAL", ha="center", va="bottom",
            color=COLOR_GOAL, fontsize=9, fontweight="bold", zorder=zorder)


def draw_floor_zones(ax, env: Environment):
    # entry has its own floor, kitchen/living share since the wall is open;
    # extend entry floor up through the doorway gap so it looks open
    ax.add_patch(Rectangle((1, 1), env.width - 2, 24,
                           facecolor=COLOR_FLOOR_ENTRY,
                           edgecolor=None, zorder=1))
    ax.add_patch(Rectangle((21, 24), 8, 2,
                           facecolor=COLOR_FLOOR_ENTRY,
                           edgecolor=None, zorder=1.05))
    ax.add_patch(Rectangle((1, 26), env.width - 2, env.height - 27,
                           facecolor=COLOR_FLOOR_LIVING,
                           edgecolor=None, zorder=1))
    ax.add_patch(Rectangle((1, 26), env.width - 2, 27,
                           facecolor=COLOR_FLOOR_KITCHEN,
                           edgecolor=None, alpha=0.55, zorder=1.1))

    ax.text(env.width - 2, 24, "ENTRY", ha="right", va="top",
            color="#999", fontsize=8, style="italic",
            fontweight="bold", zorder=1.5, alpha=0.7)
    ax.text(env.width - 2, 52, "KITCHEN / DINING", ha="right", va="top",
            color="#999", fontsize=8, style="italic",
            fontweight="bold", zorder=1.5, alpha=0.7)
    ax.text(env.width - 2, 78, "LIVING ROOM", ha="right", va="top",
            color="#999", fontsize=8, style="italic",
            fontweight="bold", zorder=1.5, alpha=0.7)


def draw_room(ax, env: Environment, title: str = ""):
    ax.set_facecolor(COLOR_WALL)
    draw_floor_zones(ax, env)

    for f in env.furniture:
        drawer = KIND_DRAWERS.get(f.kind, draw_wall)
        drawer(ax, f.x, f.y, f.w, f.h, name=f.name)

    personal_radius = 1.2 / env.cell_size
    for h in env.humans:
        ax.add_patch(Circle((h.x + 0.5, h.y + 0.5), personal_radius,
                            facecolor=COLOR_RING, alpha=0.13,
                            edgecolor=COLOR_RING, linestyle="--",
                            linewidth=1.0, zorder=4))
        draw_human_icon(ax, h.x + 0.5, h.y + 0.5, name=h.name)

    draw_goal(ax, *env.goal)

    ax.set_xlim(-0.5, env.width + 0.5)
    ax.set_ylim(-0.5, env.height + 0.5)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
    if title:
        ax.set_title(title, fontsize=11, fontweight="bold", color=COLOR_TEXT)


def _add_heatmap(ax, env, cost_field):
    if cost_field is None:
        return
    grid = env.build_grid()
    field = cost_field.copy()
    field[grid == 1] = np.nan  # don't bleed heat onto walls/furniture

    H, W = field.shape
    xs = np.arange(W) + 0.5
    ys = np.arange(H) + 0.5
    X, Y = np.meshgrid(xs, ys)

    vmax = np.nanmax(field)
    if vmax <= 0.05:
        return
    levels = np.linspace(0.05, vmax, 12)
    ax.contourf(X, Y, field, levels=levels,
                cmap="YlOrRd", alpha=0.55, zorder=1.3,
                antialiased=True, extend="max")


def render_static(env: Environment, path, info,
                  title: str = "A* Path", save_path: str = None,
                  cost_field=None):
    fig, ax = plt.subplots(figsize=(6.4, 9.6), dpi=140)
    draw_room(ax, env, title=title)
    _add_heatmap(ax, env, cost_field)

    if path is not None and len(path) > 0:
        xs = [p[0] + 0.5 for p in path]
        ys = [p[1] + 0.5 for p in path]
        ax.plot(xs, ys, color=COLOR_PATH, linewidth=2.5,
                solid_capstyle="round", solid_joinstyle="round",
                zorder=7, alpha=0.92,
                label=f"Path (cost={info['path_cost']:.2f})")

    sx, sy = env.start
    make_robot_icon(ax, sx + 0.5, sy + 0.5, size=2.6)

    if info is not None:
        stats_parts = [
            f"Path length: {len(path)} cells",
            f"Cost: {info['path_cost']:.2f}",
            f"Nodes expanded: {info['expanded']}",
        ]
        if "min_dist_m" in info:
            stats_parts.append(f"Min distance to human: {info['min_dist_m']:.2f} m")
        stats = "   ".join(stats_parts)
        fig.text(0.5, 0.025, stats, ha="center",
                 fontsize=9, color=COLOR_TEXT)

    if path is not None:
        ax.legend(loc="lower right", framealpha=0.9, fontsize=9)

    plt.tight_layout(rect=(0, 0.03, 1, 1))
    if save_path:
        plt.savefig(save_path, dpi=160, bbox_inches="tight", facecolor="white")
        print(f"Saved PNG: {save_path}")
    plt.close(fig)


def animate_path(env: Environment, path,
                 title: str = "Robot navigating with A*",
                 save_path: str = None, fps: int = 12,
                 cost_field=None):
    fig, ax = plt.subplots(figsize=(6.4, 9.6), dpi=90)
    draw_room(ax, env, title=title)
    _add_heatmap(ax, env, cost_field)

    trail_line, = ax.plot([], [], color=COLOR_PATH, linewidth=2.5,
                          solid_capstyle="round", zorder=7, alpha=0.92)

    sx, sy = path[0]
    robot_parts = make_robot_icon(ax, sx + 0.5, sy + 0.5, size=2.6)

    step_text = ax.text(
        0.02, 0.985, "", transform=ax.transAxes,
        ha="left", va="top", fontsize=10, fontweight="bold",
        color=COLOR_TEXT,
        bbox=dict(boxstyle="round,pad=0.4", facecolor="white",
                  edgecolor="#999", alpha=0.9), zorder=10,
    )

    xs_so_far, ys_so_far = [], []

    def init():
        trail_line.set_data([], [])
        step_text.set_text("Step 0")
        return [trail_line, step_text, *robot_parts]

    def update(frame):
        if frame < len(path):
            cx, cy = path[frame]
            update_robot_icon(robot_parts, cx + 0.5, cy + 0.5, size=2.6)
            xs_so_far.append(cx + 0.5)
            ys_so_far.append(cy + 0.5)
            trail_line.set_data(xs_so_far, ys_so_far)
            step_text.set_text(f"Step {frame + 1} / {len(path)}")
        else:
            step_text.set_text(f"Goal reached! ({len(path)} steps)")
        return [trail_line, step_text, *robot_parts]

    total_frames = len(path) + int(fps * 1.0)
    anim = FuncAnimation(fig, update, frames=total_frames,
                         init_func=init, interval=1000 / fps,
                         blit=False, repeat=False)

    if save_path:
        anim.save(save_path, writer=PillowWriter(fps=fps))
        print(f"Saved GIF: {save_path}")
    plt.close(fig)


def render_comparison(env: Environment,
                      results: list,
                      save_path: str = None,
                      cost_field=None):
    n = len(results)
    fig, axes = plt.subplots(1, n, figsize=(5.5 * n, 9.0), dpi=130)
    if n == 1:
        axes = [axes]

    for i, (ax, (path, info, label)) in enumerate(zip(axes, results)):
        draw_room(ax, env, title=label)
        # heatmap only on the soft-cost panel
        if cost_field is not None and i == n - 1:
            _add_heatmap(ax, env, cost_field)

        if path is not None and len(path) > 0:
            xs = [p[0] + 0.5 for p in path]
            ys = [p[1] + 0.5 for p in path]
            ax.plot(xs, ys, color=COLOR_PATH, linewidth=2.5,
                    solid_capstyle="round", solid_joinstyle="round",
                    zorder=7, alpha=0.92)

        sx, sy = env.start
        make_robot_icon(ax, sx + 0.5, sy + 0.5, size=2.6)

    header_cells = ["Strategy", "Path length", "Cost", "Min dist to human"]
    rows = []
    for path, info, label in results:
        short = label.split(":")[0] if ":" in label else label
        path_len = f"{len(path)} cells" if path else "-"
        cost = f"{info['path_cost']:.2f}" if info else "-"
        mdist = f"{info.get('min_dist_m', float('nan')):.2f} m" \
                if info and 'min_dist_m' in info else "-"
        rows.append([short, path_len, cost, mdist])

    col_widths = [22, 14, 10, 22]
    table_lines = []
    table_lines.append("  ".join(c.ljust(w) for c, w in zip(header_cells, col_widths)))
    table_lines.append("  ".join("-" * w for w in col_widths))
    for row in rows:
        table_lines.append("  ".join(c.ljust(w) for c, w in zip(row, col_widths)))
    table_text = "\n".join(table_lines)

    fig.text(0.5, 0.02, table_text, ha="center", va="bottom",
             fontsize=10, family="monospace", color=COLOR_TEXT)

    fig.suptitle("Comparison of Three Navigation Strategies",
                 fontsize=14, fontweight="bold", y=0.99)

    plt.tight_layout(rect=(0, 0.10, 1, 0.97))

    if save_path:
        plt.savefig(save_path, dpi=160, bbox_inches="tight",
                    facecolor="white")
        print(f"Saved comparison PNG: {save_path}")
    plt.close(fig)
