"""Спектр белого карлика 4685207753933299968: VLT/X-shooter, 2023-10-03 (ESO 112.25GY.001, открытые данные).
Ищем линии металлов (Ca II K 3933.66, Mg II 4481.2, Ca II 8542 в излучении) и строим обзорный график.
Запуск: uv run --with astropy,matplotlib,numpy src/35_wd_spectrum.py -> figures/wd_spectrum.png"""
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from astropy.io import fits
def load(f):
    h = fits.open(f); d = h[1].data; print(f[-12:], h[0].header.get("DATE-OBS"), h[0].header.get("SNR"), d.columns.names)
    w = np.ravel(d["WAVE"]) * (10 if np.ravel(d["WAVE"]).max() < 3000 else 1)   # нм -> ангстремы
    return w, np.ravel(d["FLUX"]), np.ravel(d["ERR"])
uw, uf, ue = load("data/eso/ADP.2023-10-09T08:15:00.848.fits")
vw, vf, ve = load("data/eso/ADP.2023-10-09T08:15:00.852.fits")
def ew(w, f, e, c, half=1.2, cont=(4, 10), vshift=0):
    c = c * (1 + vshift / 299792.458)
    m = (np.abs(w - c) > cont[0]) & (np.abs(w - c) < cont[1])
    p = np.polyfit(w[m] - c, f[m], 1); n = f / np.polyval(p, w - c); ne = e / np.polyval(p, w - c)
    k = np.abs(w - c) < half; dw = np.median(np.diff(w))
    return float(((1 - n[k]) * dw).sum()), float(np.sqrt((ne[k] ** 2).sum()) * dw), float(np.std(n[m]))
# лучевая скорость по ядру H-beta
m = np.abs(uw - 4861.35) < 6; core = uw[m][np.argmin(np.convolve(uf[m], np.ones(9) / 9, "same")[5:-5]) + 5]
v = (core / 4861.35 - 1) * 299792.458; print("сдвиг ядра H-beta, км/с:", round(v, 1))
for name, c, W, F, E in (("Ca II K 3933.66", 3933.663, uw, uf, ue), ("Mg II 4481.2", 4481.2, uw, uf, ue), ("Si II 4130.9", 4130.89, uw, uf, ue),
                         ("He I 4471.5", 4471.5, uw, uf, ue), ("He I 5875.6", 5875.62, vw, vf, ve), ("Ca II 8542.1", 8542.09, vw, vf, ve), ("Ca II 8662.1", 8662.14, vw, vf, ve),
                         ("Na I D 5889.95 (межзв.)", 5889.95, vw, vf, ve)):
    a, b, s = ew(W, F, E, c, vshift=v if "межзв" not in name else 0)
    print(f"{name:26s} EW = {a*1000:+7.1f} ± {b*1000:.1f} мÅ   (шум континуума {s:.3f})")
fig, ax = plt.subplots(2, 3, figsize=(11, 6))
g = fig.add_gridspec(2, 3); [a.remove() for a in ax[0]]; top = fig.add_subplot(g[0, :])
sm = lambda f, n=15: np.convolve(f, np.ones(n) / n, "same")
top.plot(uw[20:-20], sm(uf)[20:-20] / 1e-15, color="#257de0", lw=0.8); kk = vw > 5600; top.plot(vw[kk], sm(vf)[kk] / 1e-15, color="#f47230", lw=0.8)
top.set_xlim(3300, 9500); top.set_ylim(0, np.nanpercentile(uf, 99.5) / 1e-15 * 1.1); top.set_xlabel("wavelength, Å"); top.set_ylabel("flux, 10⁻¹⁵ erg/s/cm²/Å")
top.set_title("White dwarf Gaia DR4 4685207753933299968 — VLT/X-shooter, 3 October 2023 (ESO archive)", fontsize=10)
for a, (name, c, W, F, hw) in zip(ax[1], (("Ca II K 3933.7 Å", 3933.663, uw, uf, 12), ("Mg II 4481.2 Å", 4481.2, uw, uf, 12), ("Ca II 8542 Å (gas emission)", 8542.09, vw, vf, 40))):
    cc = c * (1 + v / 299792.458); k = np.abs(W - cc) < hw
    a.plot(W[k], sm(F, 3)[k] / np.median(F[k]), color="#257de0", lw=0.9); a.axvline(cc, color="#f47230", lw=0.8, ls="--"); a.set_title(name, fontsize=9); a.set_xlabel("Å")
for a in [top, *ax[1]]: a.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("figures/wd_spectrum.png", dpi=130)
