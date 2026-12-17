import io
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt


def create_graph(sleep, water, stress, activity):
    """
    Create a PNG chart from the four MindCare values.
    """

    labels = [
        "Sleep (hours)",
        "Water (litres)",
        "Stress (0-10)",
        "Activity (minutes)"
    ]

    values = [sleep, water, stress, activity]

    fig, axes = plt.subplots(2, 2, figsize=(10, 7))
    fig.suptitle("MindCare AI - Daily Wellness Report", fontsize=16)

    colors = ["#4A90E2", "#50BFA5", "#F5A623", "#8E70C1"]

    for ax, label, value, color in zip(
        axes.flatten(), labels, values, colors
    ):
        ax.barh([label], [value], color=color)
        ax.set_title(label)
        ax.set_xlabel("Recorded value")
        ax.grid(axis="x", linestyle="--", alpha=0.3)
        ax.text(value, 0, f"  {value:g}", va="center")

    plt.tight_layout()

    image_buffer = io.BytesIO()
    fig.savefig(image_buffer, format="png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    image_buffer.seek(0)
    return image_buffer.getvalue()
