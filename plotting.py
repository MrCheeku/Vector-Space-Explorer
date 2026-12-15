"""Matplotlib drawing of the span, shared by the desktop and web versions."""


def draw_span(fig, result):
    r, d = result, result["dim"]
    pts = [[float(x) for x in v] for v in r["vectors"]]
    L = 1.3 * max([1.0] + [abs(x) for v in pts for x in v])
    ax = fig.add_subplot(projection="3d" if d == 3 else None)
    basis = [[float(x) for x in v] for v in r["basis"]]
    if r["rank"] == 1:
        k = L / max(abs(x) for x in basis[0])
        ax.plot(*[[-k * x, k * x] for x in basis[0]], lw=6, alpha=.25, label="span (line)")
    if r["rank"] == 2 and d == 3:
        u, w = basis
        t = sum(a*b for a, b in zip(u, w)) / sum(a*a for a in u)
        w = [b - t*a for a, b in zip(u, w)]
        u, w = ([x / sum(y*y for y in v) ** .5 for x in v] for v in (u, w))
        grid = [[[L*(s*u[i] + q*w[i]) for q in (-1, 1)] for s in (-1, 1)] for i in range(3)]
        import numpy as np
        ax.plot_surface(*map(np.array, grid), alpha=.2)
    if result["rank"] == 3 and d == 3:
        ax.bar3d(-L, -L, -L, 2*L, 2*L, 2*L, alpha=.08, color="cyan")
    for i, v in enumerate(pts):
        color = f"C{i}"
        if d == 2:
            ax.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=color, lw=2))
            ax.text(*v, f"v{i+1}", color=color)
        else:
            ax.quiver(0, 0, 0, *v, color=color, arrow_length_ratio=.1)
            ax.text(*v, f"v{i+1}", color=color)
    ax.scatter(*[[0]] * d, color="black")
    ax.set_xlim(-L, L)
    ax.set_ylim(-L, L)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    if d == 3:
        ax.set_zlim(-L, L)
        ax.set_zlabel("z")
    else:
        ax.axhline(0, color="grey")
        ax.axvline(0, color="grey")
        if r["rank"] == 2:
            ax.set_facecolor("#d5f3fb")
    ax.set_title(f"Span: {r['span']}")
