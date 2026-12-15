"""
Visualize NYC motor vehicle collision analysis results.
"""

import matplotlib.pyplot as plt


def plot_peak_collision_times(peak_times):
    """
    Plot collision frequencies by hour.
    """
    data = peak_times.sort_values("hour")

    fig, ax = plt.subplots(figsize=(12, 5))

    ax.bar(data["hour"], data["collisions"])
    ax.set_title("NYC Collisions by Hour")
    ax.set_xlabel("Hour of Day")
    ax.set_ylabel("Number of Collisions")
    ax.set_xticks(range(24))
    ax.grid(axis="y", alpha=0.3)

    fig.tight_layout()
    return fig


def plot_borough_comparison(borough_summary):
    """
    Compare total collision counts by borough.
    """
    data = borough_summary.sort_values(
        "collisions", ascending=False
    )

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.bar(data.index, data["collisions"])
    ax.set_title("Collisions by Borough")
    ax.set_xlabel("Borough")
    ax.set_ylabel("Number of Collisions")

    fig.tight_layout()
    return fig


def plot_collision_hotspots(hotspots):
    """
    Display geographic collision concentrations.
    """
    fig, ax = plt.subplots(figsize=(10, 10))

    scatter = ax.scatter(
        hotspots["longitude"],
        hotspots["latitude"],
        c=hotspots["collisions"],
        cmap="YlOrRd",
        s=15,
        alpha=0.7
    )

    fig.colorbar(
        scatter,
        ax=ax,
        label="Number of Collisions"
    )

    ax.set_title("NYC Collision Hotspots")
    ax.set_xlabel("Longitude")
    ax.set_ylabel("Latitude")
    ax.set_aspect(1.32)

    fig.tight_layout()
    return fig


def plot_high_risk_intersections(high_risk, top_n=10):
    """
    Plot the locations with the most collisions.
    """
    data = high_risk.nlargest(
        top_n, "collisions"
    ).sort_values("collisions")

    labels = [
        f"{row.borough}: "
        f"({row.latitude:.3f}, {row.longitude:.3f})"
        for row in data.itertuples()
    ]

    fig, ax = plt.subplots(figsize=(12, 6))

    ax.barh(labels, data["collisions"])
    ax.set_title(f"Top {top_n} High-Risk Locations")
    ax.set_xlabel("Number of Collisions")
    ax.set_ylabel("Location")

    fig.tight_layout()
    return fig