"""Анимация по снимкам ZTF для любой звезды: лучший кадр в каждом интервале времени + апертурная кривая.
uv run --with astropy,pandas,requests,pillow,matplotlib python src/53_ztf_gif.py <имя> <ra> <dec> "<title>" <год1> <год2> <шаг_сут> [фильтр=r]
-> out/ztf_<имя>.gif, data/ztf_frames_<имя>.csv"""
import io, os, sys, time, numpy as np, pandas as pd, requests
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits; from astropy.wcs import WCS; from PIL import Image
name, RA, DEC, title, y1, y2, step = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4], float(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7])
flt = "z" + (sys.argv[8] if len(sys.argv) > 8 else "r"); SIZE, C = 91, 40
mf = f"data/ztf_sci_meta_{name}.csv"
if not os.path.exists(mf):
    r = requests.get("https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci", params={"POS": f"{RA},{DEC}", "ct": "csv"}, timeout=300); open(mf, "w").write(r.text)
d = pd.read_csv(mf); d["yr"] = 2000 + (d.obsjd - 2451545) / 365.25
d = d[(d.infobits == 0) & (d.seeing < 3.0) & (d.seeing > 0.5) & (d.filtercode == flt) & (d.yr >= y1) & (d.yr <= y2)]
d["q"] = np.floor((d.yr - y1) * 365.25 / step)
pick = d.sort_values("maglimit", ascending=False).groupby("q").head(2)
def url(r):
    f = str(r.filefracday); y, md, fr = f[:4], f[4:8], f[8:]
    return (f"https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/{y}/{md}/{fr}/ztf_{f}_{int(r.field):06d}_{r.filtercode}"
            f"_c{int(r.ccdid):02d}_o_q{int(r.qid)}_sciimg.fits?center={RA},{DEC}&size={SIZE}pix&gzip=false")
def get(r):
    try:
        for k in range(4):
            b = requests.get(url(r), timeout=120).content
            if b[:6] == b"SIMPLE": break
            time.sleep(3 * (k + 1))
        else: return None
        h = fits.open(io.BytesIO(b))[0]; img = h.data.astype(float)
        if min(img.shape) < SIZE - 2 or h.header.get("MAGZP") is None: return None
        img = np.nan_to_num(img, nan=np.nanmedian(img)); img = (img - np.median(img)) * 10 ** (-0.4 * (h.header["MAGZP"] - 26.0))
        x, y = WCS(h.header).all_world2pix(RA, DEC, 0); x0, y0 = int(round(float(x))) - C, int(round(float(y))) - C
        if x0 < 0 or y0 < 0 or x0 + 2 * C + 1 > img.shape[1] or y0 + 2 * C + 1 > img.shape[0]: return None
        img = img[y0:y0 + 2 * C + 1, x0:x0 + 2 * C + 1]; x, y = x - x0, y - y0
        yy, xx = np.mgrid[:2 * C + 1, :2 * C + 1]; ap = ((xx - x) ** 2 + (yy - y) ** 2) < 4 ** 2
        flux = img[ap].sum(); noise = 1.4826 * np.median(np.abs(img - np.median(img))) * np.sqrt(ap.sum())
        if h.header.get("CD2_2", 1) < 0: img = img[::-1]
        if h.header.get("CD1_1", -1) > 0: img = img[:, ::-1]
        return dict(yr=float(r.yr), q=float(r.q), date=str(r.obsdate)[:10], lim=float(r.maglimit), flux=flux, noise=noise,
                    mag=float(26.0 - 2.5 * np.log10(flux)) if flux > 3 * noise else np.nan, img=img)
    except Exception as e: return None
with ThreadPoolExecutor(3) as ex: res = [x for x in ex.map(get, pick.itertuples(index=False)) if x]
best = {}
for x in sorted(res, key=lambda x: -x["lim"]): best.setdefault(x["q"], x)
fr = sorted(best.values(), key=lambda x: x["yr"])
pd.DataFrame([{k: v for k, v in x.items() if k != "img"} for x in fr]).to_csv(f"data/ztf_frames_{name}.csv", index=False)
yr = np.array([x["yr"] for x in fr]); mag = np.array([x["mag"] for x in fr]); lim = np.array([26 - 2.5 * np.log10(3 * x["noise"]) for x in fr])
vmax = 1.5 * np.nanmedian([x["img"][C - 1:C + 2, C - 1:C + 2].max() for x in fr[:max(3, len(fr) // 4)]]); s = vmax / 40
show = np.where(np.isfinite(mag), mag, lim); out = []
for k, x in enumerate(fr):
    z = np.arcsinh(np.clip(x["img"], -3 * s, None) / s) / np.arcsinh(vmax / s); z = np.clip((z + 0.15) / 1.15, 0, 1)[::-1]
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.6, 3.6), gridspec_kw={"width_ratios": [1, 1.25]}, facecolor="white")
    a.imshow(z, cmap="gray", vmin=0, vmax=1); n = z.shape[0]
    a.add_patch(plt.Circle((n / 2, n / 2), n * 0.075, fill=False, color="#f2a600", lw=1.2)); a.axis("off")
    a.set_title(f"ZTF {flt[1]} band   {x['date']}", fontsize=10, loc="left")
    b.plot(yr, show, "-", color="#c2c2c2", lw=1); m = np.isfinite(mag[:k + 1])
    b.plot(yr[:k + 1][m], mag[:k + 1][m], "o", ms=3.5, color="#f47230"); b.plot(yr[:k + 1][~m], lim[:k + 1][~m], "v", ms=4, color="#888888")
    b.plot(yr[k], show[k], "o", ms=9, mfc="none", mec="#222222")
    b.set_ylim(np.nanmax(show) + 0.3, np.nanmin(show) - 0.3); b.set_xlabel("year"); b.set_ylabel(f"{flt[1]}, mag (aperture; triangles: limits)")
    b.set_title(title, fontsize=10, loc="left"); b.grid(alpha=.25); b.ticklabel_format(axis="x", useOffset=False)
    for sp in ("top", "right"): b.spines[sp].set_visible(False)
    fig.tight_layout(); buf = io.BytesIO(); fig.savefig(buf, dpi=85); plt.close(fig)
    out.append(Image.open(buf).convert("P", palette=Image.ADAPTIVE, colors=64))
out[0].save(f"out/ztf_{name}.gif", save_all=True, append_images=out[1:], duration=[350] * (len(out) - 1) + [2000], loop=0, optimize=True)
print(name, len(out), "кадров", f"{np.nanmin(show):.2f}..{np.nanmax(show):.2f}")
