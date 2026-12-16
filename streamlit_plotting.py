"""Interactive Plotly visualizations for the Streamlit interface.

The desktop application continues to use plotting.py (Matplotlib).
"""
from itertools import product

import numpy as np
import plotly.graph_objects as go


VECTOR_COLORS = [
    "#38bdf8", "#fb923c", "#34d399", "#f472b6",
    "#a78bfa", "#facc15", "#2dd4bf", "#f87171",
]


def _float_vectors(result):
    return [[float(value) for value in vector] for vector in result["vectors"]]


def _limits(vectors):
    largest = max((abs(value) for vector in vectors for value in vector), default=1.0)
    extent = max(1.0, largest) * 1.35
    return [-extent, extent]


def _add_2d_vectors(fig, vectors):
    for index, vector in enumerate(vectors):
        color = VECTOR_COLORS[index % len(VECTOR_COLORS)]
        x, y = vector
        fig.add_trace(go.Scatter(
            x=[0, x], y=[0, y], mode="lines+markers+text",
            line=dict(color=color, width=3),
            marker=dict(size=[0, 8], color=color, symbol=["circle", "arrow"]),
            text=["", f"v{index + 1}"], textposition="top right",
            name=f"v{index + 1} = ({x:g}, {y:g})",
            hovertemplate=f"v{index + 1}<br>x: %{{x:.4g}}<br>y: %{{y:.4g}}<extra></extra>",
        ))


def _add_3d_vectors(fig, vectors):
    for index, vector in enumerate(vectors):
        color = VECTOR_COLORS[index % len(VECTOR_COLORS)]
        x, y, z = vector
        fig.add_trace(go.Scatter3d(
            x=[0, x], y=[0, y], z=[0, z],
            mode="lines+markers",
            line=dict(color=color, width=7),
            marker=dict(size=[2, 5], color=color, symbol="circle"),
            name=f"v{index + 1} = ({x:g}, {y:g}, {z:g})",
            hovertemplate=(
                f"v{index + 1}<br>x: %{{x:.4g}}<br>"
                "y: %{y:.4g}<br>z: %{z:.4g}<extra></extra>"
            ),
        ))
        # A cone at the vector tip makes its direction clear in 3D.
        if np.linalg.norm(vector) > 0:
            fig.add_trace(go.Cone(
                x=[x], y=[y], z=[z],
                u=[x * 0.001], v=[y * 0.001], w=[z * 0.001],
                anchor="tip", sizemode="absolute", sizeref=0.22,
                showscale=False, colorscale=[[0, color], [1, color]],
                hoverinfo="skip", name=f"v{index + 1} arrow", showlegend=False,
            ))


def _add_2d_span(fig, result, vectors, extent):
    rank = result["rank"]
    if rank == 1:
        basis = np.asarray([float(x) for x in result["basis"][0]])
        scale = extent[1] / max(abs(basis))
        endpoints = [-scale * basis, scale * basis]
        fig.add_trace(go.Scatter(
            x=[endpoints[0][0], endpoints[1][0]],
            y=[endpoints[0][1], endpoints[1][1]],
            mode="lines", line=dict(color="#22d3ee", width=9),
            opacity=0.28, name="Span: line", hoverinfo="skip",
        ))
    elif rank == 2:
        fig.add_shape(
            type="rect", x0=extent[0], y0=extent[0],
            x1=extent[1], y1=extent[1],
            fillcolor="rgba(34,211,238,0.10)",
            line=dict(width=0), layer="below",
        )


def _add_3d_span(fig, result, extent):
    rank = result["rank"]
    low, high = extent
    if rank == 1:
        direction = np.asarray([float(x) for x in result["basis"][0]])
        direction = direction / np.linalg.norm(direction)
        scale = high / max(abs(direction))
        ends = [(-scale * direction), (scale * direction)]
        fig.add_trace(go.Scatter3d(
            x=[ends[0][0], ends[1][0]],
            y=[ends[0][1], ends[1][1]],
            z=[ends[0][2], ends[1][2]],
            mode="lines", line=dict(color="#22d3ee", width=10),
            opacity=0.35, name="Span: line", hoverinfo="skip",
        ))
    elif rank == 2:
        u = np.asarray([float(x) for x in result["basis"][0]])
        v = np.asarray([float(x) for x in result["basis"][1]])
        u = u / np.linalg.norm(u)
        v = v - np.dot(v, u) * u
        v = v / np.linalg.norm(v)
        radius = high * 0.9
        values = np.linspace(-radius, radius, 15)
        uu, vv = np.meshgrid(values, values)
        points = uu[..., None] * u + vv[..., None] * v
        fig.add_trace(go.Surface(
            x=points[:, :, 0], y=points[:, :, 1], z=points[:, :, 2],
            colorscale=[[0, "#0891b2"], [1, "#67e8f9"]],
            opacity=0.22, showscale=False, name="Span: plane",
            hoverinfo="skip",
        ))
    elif rank == 3:
        # The span is all of R³. Show a subtle transparent cube as a visual cue.
        corners = list(product([low, high], repeat=3))
        edges = []
        for i, first in enumerate(corners):
            for second in corners[i + 1:]:
                if sum(a != b for a, b in zip(first, second)) == 1:
                    edges.append((first, second))
        for first, second in edges:
            fig.add_trace(go.Scatter3d(
                x=[first[0], second[0]], y=[first[1], second[1]],
                z=[first[2], second[2]], mode="lines",
                line=dict(color="#22d3ee", width=3), opacity=0.28,
                showlegend=False, hoverinfo="skip",
            ))


def build_span_figure(result):
    """Build an interactive 2D or 3D Plotly figure from backend results."""
    dimension = result["dim"]
    vectors = _float_vectors(result)
    extent = _limits(vectors)
    fig = go.Figure()

    if dimension == 2:
        _add_2d_span(fig, result, vectors, extent)
        _add_2d_vectors(fig, vectors)
        fig.add_trace(go.Scatter(
            x=[0], y=[0], mode="markers", marker=dict(size=7, color="white"),
            name="Origin", hovertemplate="Origin (0, 0)<extra></extra>",
        ))
        fig.update_layout(
            title=f"Vector span in R² · Rank {result['rank']}",
            xaxis=dict(title="X", range=extent, zeroline=True, scaleanchor="y", scaleratio=1),
            yaxis=dict(title="Y", range=extent, zeroline=True),
            height=620, template="plotly_dark",
            legend=dict(orientation="h", y=-0.18),
            margin=dict(l=10, r=10, t=55, b=70),
        )
    else:
        _add_3d_span(fig, result, extent)
        _add_3d_vectors(fig, vectors)
        fig.add_trace(go.Scatter3d(
            x=[0], y=[0], z=[0], mode="markers",
            marker=dict(size=5, color="white"), name="Origin",
            hovertemplate="Origin (0, 0, 0)<extra></extra>",
        ))
        fig.update_layout(
            title=f"Vector span in R³ · Rank {result['rank']}",
            scene=dict(
                xaxis=dict(title="X", range=extent, backgroundcolor="#0b1220", gridcolor="#334155"),
                yaxis=dict(title="Y", range=extent, backgroundcolor="#0b1220", gridcolor="#334155"),
                zaxis=dict(title="Z", range=extent, backgroundcolor="#0b1220", gridcolor="#334155"),
                aspectmode="cube",
                camera=dict(eye=dict(x=1.5, y=1.5, z=1.2)),
            ),
            height=680, template="plotly_dark",
            legend=dict(orientation="h", y=-0.12),
            margin=dict(l=0, r=0, t=55, b=60),
        )
    return fig
