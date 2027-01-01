"""Draws results.png from the scores printed in my_unet.ipynb."""
import matplotlib.pyplot as plt

# scan: (simple method, [U-Net score for each of 3 random starts])
results = {
    "SET3, unseen slices\n(DESY, same sample as training)": (0.819, [0.881, 0.879, 0.880]),
    "SET7\n(lab microscope, new sample)": (0.825, [0.846, 0.834, 0.844]),
    "SET1\n(DESY, new sample)": (0.722, [0.731, 0.734, 0.730]),
}
ORANGE, BLUE, INK, GREY = "#f47230", "#257de0", "#222222", "#666666"

fig, ax = plt.subplots(figsize=(9, 4.4))
for row, (name, (simple, runs)) in enumerate(results.items()):
    mean = sum(runs) / len(runs)
    ax.plot([simple, mean], [row, row], color="#cccccc", lw=2, zorder=1)
    ax.scatter(simple, row, s=110, marker="s", color=ORANGE, edgecolor="white", lw=2, zorder=3,
               label="Blur + brightness limit" if row == 0 else None)
    ax.scatter(mean, row, s=130, color=BLUE, edgecolor="white", lw=2, zorder=3,
               label="U-Net (average of 3 runs)" if row == 0 else None)
    ax.scatter(runs, [row + 0.2] * 3, s=45, marker="|", color=BLUE, zorder=2,
               label="Each U-Net run" if row == 0 else None)
    ax.text(simple - 0.006, row, f"{simple:.3f}", ha="right", va="center", color=INK)
    ax.text(mean + 0.006, row, f"{mean:.3f}", ha="left", va="center", color=INK)

ax.set_yticks(range(len(results)), results.keys(), color=INK)
ax.set_ylim(len(results) - 0.5, -0.5)
ax.set_xlim(0.68, 0.92)
ax.set_xlabel("IoU (1 = perfect match with the labels). The axis starts at 0.68.", color=GREY)
ax.grid(axis="x", color="#eeeeee")
ax.set_axisbelow(True)
ax.spines[["top", "right", "left"]].set_visible(False)
ax.tick_params(length=0)
fig.suptitle("The U-Net's advantage is smaller on samples it never saw", x=0.02, ha="left",
             fontsize=13, fontweight="bold", color=INK)
fig.legend(loc="lower left", bbox_to_anchor=(0.01, 0.0), ncol=3, frameon=False)
fig.tight_layout(rect=(0, 0.07, 1, 0.98))
fig.savefig("results.png", dpi=160, facecolor="white")
