"""Plot the one-collision obstruction. No cooling profile is fitted."""

import numpy as np
from matplotlib import pyplot as plt
from scipy.optimize import brentq


def split(t, alpha):
    c = (1 + alpha) / 2
    d = c * (2 - c)
    v = np.maximum(1 - c, t)
    return (
        (2 * (1 - v**3) / 3 - t * (1 - v**2)) / d
        + np.where(t < c, 2 * c / 3 - t + t**3 / (3 * c**2), 0)
        - (1 - t)
    )


navy = "#17365c"
teal = "#006f60"
rust = "#ba4b26"
plt.rcParams.update(
    {
        "font.size": 10,
        "text.color": navy,
        "axes.labelcolor": navy,
        "axes.titlesize": 11,
        "xtick.color": navy,
        "ytick.color": navy,
        "axes.titleweight": "bold",
    }
)
fig, (a, b) = plt.subplots(1, 2, figsize=(10, 3.45))
x = np.linspace(0, 1, 401)
a.axhline(0, c=navy, lw=0.8)
for alpha, col in [(0.1, rust), (0.5, navy), (0.9, teal)]:
    root = brentq(lambda t: split(t, alpha), 0, 0.5)
    a.plot(x, split(x, alpha), color=col, lw=2, label=r"$\alpha=$" + str(alpha))
    a.scatter([root], [0], c=col, s=27, zorder=5)
a.set(
    xlim=(0, 1),
    ylabel=r"$\Phi_\alpha(t)$",
    xlabel="Logarithmic mass scale  t",
    title="Change in speed penalty",
)
a.legend(frameon=False, ncol=1, fontsize=9, loc="upper right")
y = np.array([brentq(lambda t: split(t, al), 0, 0.5) for al in x])
b.fill_between(x, y, 0, color="#d8ece7")
b.plot(x, y, c=teal, lw=2.5)
b.text(0.6, 0.105, "Increasing KL examples", ha="center", color=teal, fontsize=10)
b.text(0.29, 0.29, "Sign unresolved", ha="center")
b.axhline((np.sqrt(3) - 1) / 2, ls="--", lw=1, color=navy)
b.text(0.05, 0.378, r"$(\sqrt{3}-1)/2$", fontsize=10)
b.set(
    xlim=(0, 1),
    ylim=(0, 0.439),
    xlabel=r"Restitution coefficient  $\alpha$",
    ylabel="Exponential weight  s",
    title="Lower bound on the critical weight",
)
for ax in (a, b):
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", lw=0.7, alpha=0.15)
fig.tight_layout(w_pad=1.6)
fig.savefig("split.png", dpi=184, bbox_inches="tight", pad_inches=0.08)
