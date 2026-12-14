import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

# Simulated data
rng = np.random.default_rng(42)
data = rng.normal(loc=100, scale=15, size=10000)
mean = data.mean()
std = data.std(ddof=0)


def chebyshev(k):
    return (1 - 1 / k**2) * 100


fig, ax = plt.subplots(figsize=(12, 6))
plt.subplots_adjust(bottom=0.22)

ax.hist(data, bins=50, density=True, alpha=0.6, edgecolor="black")
ax.axvline(mean, color="red", linestyle="--", label="Mean")
ax.set_xlabel("Values")
ax.set_ylabel("Density")
ax.legend(loc="upper right")

span = [None]
info = ax.text(
    0.02, 0.95, "", transform=ax.transAxes, va="top",
    bbox=dict(facecolor="white", alpha=0.8),
)


def update(k):
    lower = mean - k * std
    upper = mean + k * std
    actual = np.mean((data >= lower) & (data <= upper)) * 100

    if span[0] is not None:
        span[0].remove()
    span[0] = ax.axvspan(lower, upper, alpha=0.2, color="green")

    ax.set_title(f"Chebyshev Theorem: k = {k:.1f}")
    info.set_text(
         f"Mean: {mean:.2f}   Std: {std:.2f}\n"
        f"Range: {lower:.1f} to {upper:.1f}\n"
        f"Chebyshev minimum: {chebyshev(k):.2f}%\n"
        f"Actual percentage: {actual:.2f}%"
    )
    fig.canvas.draw_idle()


slider_ax = fig.add_axes([0.15, 0.08, 0.7, 0.04])
k_slider = Slider(slider_ax, "Value of k", 1.1, 5.0, valinit=2.0, valstep=0.1)
k_slider.on_changed(update)

update(2.0)
plt.show()