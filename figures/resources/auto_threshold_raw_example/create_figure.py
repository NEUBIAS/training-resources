"""Create an automatic-thresholding teaching figure from a repository TIFF.

Requires numpy, matplotlib, scikit-image and tifffile. Run from any directory.
No smoothing, background subtraction, or mask cleanup is performed.
"""
from pathlib import Path
import csv
import hashlib
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
import skimage
from skimage.filters import threshold_li, threshold_otsu
import tifffile

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
SOURCE = ROOT / "image_data" / "xy_8bit__nuclei_PLK1_control.tif"
raw = tifffile.imread(SOURCE)
assert raw.ndim == 2 and raw.dtype == np.uint8
otsu = float(threshold_otsu(raw))
li = float(threshold_li(raw))
mask_o, mask_l = raw > otsu, raw > li
different = mask_o ^ mask_l
BLUE, ORANGE = "#0072B2", "#D55E00"
INK, MUTED = "#152B3C", "#526575"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11,
    "text.color": INK, "axes.labelcolor": MUTED,
    "xtick.color": MUTED, "ytick.color": MUTED,
    "svg.fonttype": "none", "pdf.fonttype": 42,
})
fig = plt.figure(figsize=(15, 11), facecolor="#F5F8FB")
fig.text(.055, .955, "ONE RAW IMAGE. TWO AUTOMATIC THRESHOLDS.",
         fontsize=23, weight="bold", va="top")
fig.text(.055, .918, "Follow the pixels from intensity values to foreground decisions.",
         fontsize=13, color=MUTED)
grid = fig.add_gridspec(2, 3, left=.055, right=.965, top=.845,
                       bottom=.175, hspace=.42, wspace=.24)
axes = [fig.add_subplot(grid[r, c]) for r in range(2) for c in range(3)]

def heading(ax, letter, title, subtitle):
    ax.text(0, 1.15, letter, transform=ax.transAxes, fontsize=11,
            color="white", weight="bold", va="center", ha="center",
            bbox=dict(boxstyle="round,pad=.35", fc=INK, ec="none"))
    ax.text(.07, 1.15, title, transform=ax.transAxes, fontsize=13,
            weight="bold", va="center")
    ax.text(0, 1.055, subtitle, transform=ax.transAxes,
            fontsize=10, color=MUTED, va="bottom")

def show(ax, arr, **kwargs):
    ax.imshow(arr, interpolation="nearest", **kwargs)
    ax.set_axis_off()

heading(axes[0], "A", "Raw microscopy image", "Unfiltered input | 682 x 682 pixels | uint8")
show(axes[0], raw, cmap="gray", vmin=0, vmax=255)
heading(axes[1], "B", "Choose a threshold", "Same histogram; different algorithm criteria")
counts = np.bincount(raw.ravel(), minlength=256)
ax = axes[1]
ax.fill_between(np.arange(256), counts, step="mid", color="#A9B9C7", alpha=.8)
ax.set_yscale("log")
ax.set_ylim(.8, counts.max() * 2)
ax.set_xlim(0, 255)
ax.axvline(otsu, color=BLUE, linewidth=2, label=f"Otsu: T = {otsu:g}")
ax.axvline(li, color=ORANGE, linewidth=2, linestyle="--", label=f"Li: T = {li:.2f}")
ax.set_xlabel("Pixel intensity")
ax.set_ylabel("Pixel count (log scale)")
ax.set_box_aspect(1)
ax.set_facecolor("white")
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="y", alpha=.15)
ax.legend(loc="upper right", frameon=False, fontsize=10)
heading(axes[2], "C", "Inspect on the raw image", "Contours show the two foreground boundaries")
show(axes[2], raw, cmap="gray", vmin=0, vmax=255)
axes[2].contour(mask_l, levels=[.5], colors=[ORANGE], linewidths=.5, linestyles="dashed")
axes[2].contour(mask_o, levels=[.5], colors=[BLUE], linewidths=.55)
axes[2].legend(handles=[Line2D([0], [0], color=BLUE, label="Otsu"),
                        Line2D([0], [0], color=ORANGE, linestyle="--", label="Li")],
               loc="lower right", facecolor="white", framealpha=.95, fontsize=9)

heading(axes[3], "D", "Otsu binary mask",
        f"T = {otsu:g} | {mask_o.mean():.1%} of pixels selected")
show(axes[3], mask_o, cmap="gray", vmin=0, vmax=1)
heading(axes[4], "E", "Li binary mask",
        f"T = {li:.2f} | {mask_l.mean():.1%} of pixels selected")
show(axes[4], mask_l, cmap="gray", vmin=0, vmax=1)
heading(axes[5], "F", "Where do they disagree?",
        f"Orange: Li only | {different.mean():.1%} of all pixels")
rgb = np.zeros((*raw.shape, 3), dtype=float)
rgb[mask_o & mask_l] = [.84, .88, .92]
rgb[mask_l & ~mask_o] = matplotlib.colors.to_rgb(ORANGE)
rgb[mask_o & ~mask_l] = matplotlib.colors.to_rgb(BLUE)
show(axes[5], rgb)

fig.text(.055, .122, "DISCUSS", fontsize=11, weight="bold", color=BLUE)
fig.text(.13, .122, "Which mask includes more dim pixels? Which boundaries fit the intended objects?",
         fontsize=12, weight="bold")
fig.text(.055, .088, "White = foreground in D and E. Rule: intensity > T. "
         "Automatic selection still needs visual inspection; neither mask is ground truth.",
         fontsize=10, color=MUTED)
fig.text(.055, .059, "Data: NEUBIAS training-resources / xy_8bit__nuclei_PLK1_control.tif. "
         "Full image; no preprocessing. Raw display: 0-255.", fontsize=9, color=MUTED)
fig.text(.055, .037, "Histogram uses every input pixel. "
         "No spatial scale bar is shown because physical pixel size has not been verified.",
         fontsize=9, color=MUTED)

for ext in ("png", "svg", "pdf"):
    fig.savefig(OUT / f"auto_threshold_raw_example.{ext}", dpi=180,
                facecolor=fig.get_facecolor())
plt.close(fig)
tifffile.imwrite(OUT / "otsu_mask.tif", mask_o.astype(np.uint8) * 255)
tifffile.imwrite(OUT / "li_mask.tif", mask_l.astype(np.uint8) * 255)
with (OUT / "histogram.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["intensity", "pixel_count"])
    writer.writerows(enumerate(counts.tolist()))
metadata = {
    "source": str(SOURCE.relative_to(ROOT)),
    "source_url": "https://github.com/NEUBIAS/training-resources/blob/master/image_data/" + SOURCE.name,
    "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    "shape_yx": list(raw.shape), "dtype": str(raw.dtype),
    "preprocessing": "none", "display_limits": [0, 255],
    "mask_rule": "raw > threshold", "skimage_version": skimage.__version__,
    "otsu_threshold": otsu, "li_threshold": li,
    "otsu_foreground_fraction": float(mask_o.mean()),
    "li_foreground_fraction": float(mask_l.mean()),
    "disagreement_fraction": float(different.mean()),
    "ground_truth": "not provided",
}
(OUT / "provenance.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
assert int(counts.sum()) == raw.size
assert np.array_equal(mask_o, raw > otsu)
assert np.array_equal(mask_l, raw > li)
assert np.array_equal(tifffile.imread(OUT / "otsu_mask.tif") > 0, mask_o)
assert np.array_equal(tifffile.imread(OUT / "li_mask.tif") > 0, mask_l)
print(json.dumps(metadata, indent=2))
print("Saved PNG, SVG, PDF, TIFF masks, histogram CSV, and provenance JSON to", OUT)
