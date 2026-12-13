"""Проверка ИК-подъёма по самим кадрам NEOWISE: апертурная фотометрия, разностные снимки, анимация.
uv run --with astropy,reproject,pandas,matplotlib,pillow python src/52_wise_image_check.py <имя> <ra> <dec> "<title>" "<y1-y2,y3-y4 опорные годы>"
Вход: data/wise_cut/<имя>/ (src/51). Выход: data/wise_cut/<имя>_ap.csv, out/wise_<имя>.gif, out/wise_<имя>_diff.png"""
import sys, os, io, glob, warnings, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from astropy.io import fits; from astropy.wcs import WCS; from reproject import reproject_interp; from PIL import Image
warnings.filterwarnings("ignore")
name, ra, dec, title, refs = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4], sys.argv[5]
refs = [tuple(map(float, s.split("-"))) for s in refs.split(",")]
d = f"data/wise_cut/{name}"; PS = 1.375; N = 121; c = N // 2
w = WCS(naxis=2); w.wcs.crpix = [c + 1, c + 1]; w.wcs.cdelt = [-PS / 3600, PS / 3600]; w.wcs.crval = [ra, dec]; w.wcs.ctype = ["RA---TAN", "DEC--TAN"]
yy, xx = np.mgrid[:N, :N]
fr = pd.read_csv(d + "/frames.csv"); fr = fr[fr.qual_frame > 0].sort_values("mjd_obs")
cache = d + "_stack.npz"
if os.path.exists(cache):
    z = np.load(cache); cube, mjd, band = z["cube"], z["mjd"], z["band"]
else:
    cube, mjd, band = [], [], []
    for r in fr.itertuples():
        fn = f"{d}/{r.scan_id}{r.frame_num:03d}-w{r.band}.fits"
        if not os.path.exists(fn): continue
        try:
            h = fits.open(fn)[0]; a = h.data.astype(float)
            if a.shape[0] < 50 or a.shape[1] < 50: continue
            a = (a - np.nanmedian(a)) * 10 ** (-0.4 * (h.header["MAGZP"] - 20.5))
            im, fp = reproject_interp((a, WCS(h.header)), w, shape_out=(N, N)); im[fp == 0] = np.nan
        except Exception: continue
        cube.append(im.astype("f4")); mjd.append(r.mjd_obs); band.append(r.band)
    cube, mjd, band = np.array(cube), np.array(mjd), np.array(band); np.savez_compressed(cache, cube=cube, mjd=mjd, band=band)
yr = 2000 + (mjd - 51544.5) / 365.25
vis = np.cumsum(np.r_[0, np.diff(mjd) > 30])
G = lambda x, y: np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * (6.2 / 2.355 / PS) ** 2))   # профиль звезды, FWHM 6,2"
def ap(im, x, y):                               # поток с весом по профилю, фон в кольце 14-22"
    rr = np.hypot(xx - x, yy - y); g = G(x, y); m = (rr < 7) & np.isfinite(im)
    if m.sum() < 100: return np.nan
    return np.sum(g[m] * (im[m] - np.nanmedian(im[(rr > 10) & (rr < 16)]))) / np.sum(g[m] ** 2)
deep = {b: np.nanmedian(cube[band == b], 0) for b in (1, 2)}
# звёзды сравнения: локальные максимумы глубокого снимка W1 вдали от цели и края
from scipy.ndimage import maximum_filter
D = deep[1]; pk = (D == maximum_filter(np.nan_to_num(D), 9)) & (np.hypot(xx - c, yy - c) > 18) & (xx > 18) & (xx < N - 18) & (yy > 18) & (yy < N - 18)
cand = sorted([(D[y, x], x, y) for y, x in zip(*np.where(pk))], reverse=True)
ft = ap(D, c, c); fc = [(ap(D, x, y), x, y) for v, x, y in cand]
comp = [(x, y) for f, x, y in fc if 1.0 * ft < f < 40 * ft][:6]
if len(comp) < 3: comp = [(x, y) for f, x, y in sorted(fc, reverse=True) if 0.03 * ft < f < 40 * ft][:6]
rows = []
for v in np.unique(vis):
    for b in (1, 2):
        m = (vis == v) & (band == b)
        if m.sum() < 4: continue
        rec = dict(vis=v, band=b, yr=yr[m].mean(), n=m.sum())
        for k, (x, y) in enumerate([(c, c)] + comp):
            f = np.array([ap(im, x, y) for im in cube[m]]); f = f[np.isfinite(f)]
            med = np.median(f); s = 1.4826 * np.median(np.abs(f - med)) + 1e-9; f = f[np.abs(f - med) < 4 * s]
            rec[f"f{k}"] = f.mean(); rec[f"e{k}"] = f.std() / np.sqrt(len(f))
        rows.append(rec)
P = pd.DataFrame(rows)
isref = lambda y: any(a <= y <= b for a, b in refs)
P["ref"] = P.yr.map(isref)
K = range(1, 1 + len(comp))
for b in (1, 2):                                # дифференциальная фотометрия: делим на сумму звёзд сравнения
    m = P.band == b
    for k in range(1 + len(comp)):
        ens = P.loc[m, [f"f{j}" for j in K if j != k]].sum(axis=1) if len(comp) > (k > 0) else 1.0
        if k == 0 and np.mean(ens) < P.loc[m, "f0"].mean(): ens = 1.0; print(f" W{b}: звёзды сравнения слабее цели - абсолютная калибровка кадров")
        q = P.loc[m, f"f{k}"] / ens
        base = q[P.loc[m, "ref"]].mean(); P.loc[m, f"r{k}"] = q / base; P.loc[m, f"re{k}"] = P.loc[m, f"e{k}"] / P.loc[m, f"f{k}"] * q / base
P.to_csv(d + "_ap.csv", index=False)
co = {(v, b): np.nanmedian(cube[(vis == v) & (band == b)], 0) for v in np.unique(vis) for b in (1, 2) if ((vis == v) & (band == b)).sum() >= 4}
refim = {b: np.nanmean([co[(r.vis, b)] for r in P[(P.band == b) & P.ref].itertuples()], 0) for b in (1, 2)}
print(title, "| кадров", len(cube), "| визитов", P.vis.nunique(), "| звёзд сравнения", len(comp))
for b in (1, 2):
    q = P[(P.band == b) & ~P.ref]
    if len(q):
        wt = 1 / q.re0 ** 2; print(f" W{b}: вне опорных визитов цель {np.average(q.r0, weights=wt):.3f}±{1/np.sqrt(wt.sum()):.3f}; сравнение",
            " ".join(f"{np.average(q[f'r{k}'], weights=1/q[f're{k}']**2):.3f}" for k in range(1, 1 + len(comp))))
C = {1: "#257de0", 2: "#f47230"}
def panel(ax, im, t, vm, cmap="gray", sym=False):
    ax.imshow(im, origin="lower", cmap=cmap, vmin=-vm if sym else -0.05 * vm, vmax=vm); ax.axis("off"); ax.set_title(t, fontsize=9, loc="left")
    ax.add_patch(plt.Circle((c, c), 6, fill=False, color="#f2a600", lw=1))
    for x, y in comp: ax.add_patch(plt.Circle((x, y), 5, fill=False, color="#00b894", lw=.7, ls="--"))
vm = {b: 3 * np.nanmax(deep[b][c-2:c+3, c-2:c+3]) for b in (1, 2)}; dv = {b: 4 * np.nanstd((co[min(k for k in co if k[1] == b)] - refim[b])[30:-30, 30:-30]) for b in (1, 2)}
for b in (1, 2):
    evd = np.nanmean([co[(r.vis, b)] for r in P[(P.band == b) & ~P.ref].itertuples()], 0) - refim[b]
    dv[b] = max(dv[b], 0.8 * np.nanmax(np.abs(evd[c-2:c+3, c-2:c+3])) / 0.7)
def curve(ax, upto=None):
    for b in (1, 2):
        q = P[P.band == b]
        for k in range(1, 1 + len(comp)): ax.plot(q.yr, q[f"r{k}"], "-", color="#c2c2c2", lw=.7, zorder=1)
        ax.errorbar(q.yr, q.r0, q.re0, fmt="o-", ms=3.5, lw=1, color=C[b], label=f"W{b} target (from frames)", zorder=3)
    ax.plot([], [], "-", color="#c2c2c2", lw=.7, label="comparison stars"); ax.axhline(1, color="#888", lw=.6)
    if upto is not None: ax.axvline(upto, color="#222", lw=.8)
    ax.set_xlabel("year"); ax.set_ylabel("flux / reference level"); ax.legend(fontsize=7, frameon=False); ax.grid(alpha=.25)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    lo = min(P.r0.min(), 0.92); hi = max(P.r0.max(), 1.08); ax.set_ylim(lo - .04, hi + .04)
out = []
for v in sorted(P.vis.unique()):
    if (v, 1) not in co or (v, 2) not in co: continue
    y = P[P.vis == v].yr.mean()
    fig, ax = plt.subplots(1, 4, figsize=(11.5, 3.3), gridspec_kw={"width_ratios": [1, 1, 1, 1.7]}, facecolor="white")
    panel(ax[0], co[(v, 2)], f"W2 (4.6 µm)  {y:.2f}", vm[2])
    panel(ax[1], co[(v, 1)] - refim[1], "W1 minus reference", dv[1], "RdBu_r", True)
    panel(ax[2], co[(v, 2)] - refim[2], "W2 minus reference", dv[2], "RdBu_r", True)
    curve(ax[3], y); ax[3].set_title(title, fontsize=9, loc="left")
    fig.tight_layout(); buf = io.BytesIO(); fig.savefig(buf, dpi=80); plt.close(fig)
    out.append(Image.open(buf).convert("P", palette=Image.ADAPTIVE, colors=96))
out[0].save(f"out/wise_{name}.gif", save_all=True, append_images=out[1:], duration=[450] * (len(out) - 1) + [2500], loop=0, optimize=True)
# сводная картинка: опорный снимок, снимок вне опорных визитов, разность
fig, ax = plt.subplots(2, 4, figsize=(11.5, 6), gridspec_kw={"width_ratios": [1, 1, 1, 1.7]}, facecolor="white")
for i, b in enumerate((1, 2)):
    ev = np.nanmean([co[(r.vis, b)] for r in P[(P.band == b) & ~P.ref].itertuples()], 0)
    panel(ax[i, 0], refim[b], f"W{b} reference epochs", vm[b]); panel(ax[i, 1], ev, f"W{b} event epochs", vm[b])
    panel(ax[i, 2], ev - refim[b], f"W{b} difference", dv[b] * .7, "RdBu_r", True)
gs = ax[0, 3].get_gridspec(); ax[0, 3].remove(); ax[1, 3].remove(); a = fig.add_subplot(gs[:, 3]); curve(a); a.set_title(title, fontsize=9, loc="left")
fig.tight_layout(); fig.savefig(f"out/wise_{name}_diff.png", dpi=110)
