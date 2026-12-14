from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation

try:
    import imageio_ffmpeg
    plt.rcParams["animation.ffmpeg_path"] = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    pass

rng = np.random.default_rng(42)
data = rng.normal(loc=100, scale=15, size=10000)
mean = data.mean()
std = data.std(ddof=0)

fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(data, bins=50, density=True, alpha=0.6, edgecolor="black")
ax.axvline(mean, color="red", linestyle="--", label="Mean")
ax.set_xlabel("Values")
ax.set_ylabel("Density")
ax.legend(loc="upper right")
info = ax.text(
    0.02, 0.95, "", transform=ax.transAxes, va="top",
    bbox=dict(facecolor="white", alpha=0.8),
)
artists = []


def update(k):
    for a in artists:
        a.remove()
    artists.clear()
    lower, upper = mean - k * std, mean + k * std
    actual = np.mean((data >= lower) & (data <= upper)) * 100
    artists.append(ax.axvspan(lower, upper, alpha=0.2, color="green"))
    artists.append(ax.axvline(lower, color="green"))
    artists.append(ax.axvline(upper, color="green"))
    ax.set_title(f"Chebyshev Theorem: k = {k:.2f}")
    info.set_text(
        f"Mean: {mean:.2f}   Std: {std:.2f}\n"
        f"Range: {lower:.1f} to {upper:.1f}\n"
        f"Chebyshev minimum: {(1 - 1 / k**2) * 100:.2f}%\n"
        f"Actual percentage: {actual:.2f}%"
    )


ks = np.concatenate([np.arange(1.1, 5.0, 0.05), np.arange(5.0, 1.1, -0.05)])
anim = animation.FuncAnimation(fig, update, frames=ks)

Path("outputs").mkdir(exist_ok=True)
if animation.writers.is_available("ffmpeg"):
    anim.save("outputs/chebyshev.mp4", writer=animation.FFMpegWriter(fps=15))
    print("Saved outputs/chebyshev.mp4")
else:
    anim.save("outputs/chebyshev.gif", writer=animation.PillowWriter(fps=15))
    print("Saved outputs/chebyshev.gif")