"""Анимация: красный карлик Gaia DR4 2241990009599974656 на снимках ZTF (фильтр r), 2018-2025.
Вход: out/movie/frames.json и кадры (готовит src/32_ztf_movie.py). -> out/fading_dwarf.gif"""
import json, io, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image
fr = sorted([f for f in json.load(open("out/movie/frames.json")) if f["f"] == "r"], key=lambda f: f["yr"])
yr = np.array([f["yr"] for f in fr]); mag = np.array([f["mag"] for f in fr], float)
out = []
for k, f in enumerate(fr):
    im = np.asarray(Image.open("out/movie/" + f["file"]))
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.6, 3.6), gridspec_kw={"width_ratios": [1, 1.25]}, facecolor="white")
    a.imshow(im, cmap="gray", vmin=0, vmax=255); n = im.shape[0]
    a.add_patch(plt.Circle((n / 2, n / 2), n * 0.075, fill=False, color="#f2a600", lw=1.2)); a.axis("off")
    a.set_title(f"ZTF r band   {f['date']}", fontsize=10, loc="left")
    b.plot(yr, mag, "-", color="#c2c2c2", lw=1); b.plot(yr[:k + 1], mag[:k + 1], "o", ms=3.5, color="#f47230")
    if np.isfinite(mag[k]): b.plot(yr[k], mag[k], "o", ms=9, mfc="none", mec="#222222")
    b.set_ylim(np.nanmax(mag) + 0.3, np.nanmin(mag) - 0.3); b.set_xlabel("year"); b.set_ylabel("r, mag (aperture)")
    b.set_title("Gaia DR4 2241990009599974656", fontsize=10, loc="left"); b.grid(alpha=.25)
    for s in ("top", "right"): b.spines[s].set_visible(False)
    fig.tight_layout(); buf = io.BytesIO(); fig.savefig(buf, dpi=85); plt.close(fig)
    out.append(Image.open(buf).convert("P", palette=Image.ADAPTIVE, colors=64))
out[0].save("out/fading_dwarf.gif", save_all=True, append_images=out[1:], duration=[350] * (len(out) - 1) + [2000], loop=0, optimize=True)
print(len(out), "кадров")
