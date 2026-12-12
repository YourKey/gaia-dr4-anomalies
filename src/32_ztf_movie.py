"""Кадры ZTF вокруг красного карлика 2241990009599974656: лучший снимок каждого квартала
в фильтрах g, r, i, приведённые к одной шкале яркости (по нуль-пункту кадра).
Запуск: uv run --with astropy,pandas,requests,pillow src/32_ztf_movie.py
-> out/movie/<filter>_<yyyy.yyy>.png, out/movie/frames.json"""
import io, json, os, time, numpy as np, pandas as pd, requests
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
from astropy.wcs import WCS
from PIL import Image
RA, DEC, SIZE, C = 292.02670, 63.27972, 91, 40   # 91 пиксель по 1,01" = 1,5 угл. мин.
os.makedirs("out/movie", exist_ok=True)
d = pd.read_csv("data/ztf_sci_meta.csv")
d["yr"] = 2000 + (d.obsjd - 2451545) / 365.25
d = d[(d.infobits == 0) & (d.seeing < 2.6) & (d.seeing > 0.5)]
d["q"] = np.floor(d.yr * 4) / 4
pick = d.sort_values("maglimit", ascending=False).groupby(["filtercode", "q"]).head(3)  # запас на случай брака
def url(r):
    f = str(r.filefracday); y, md, fr = f[:4], f[4:8], f[8:]
    return (f"https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/{y}/{md}/{fr}/ztf_{f}_{int(r.field):06d}_{r.filtercode}"
            f"_c{int(r.ccdid):02d}_o_q{int(r.qid)}_sciimg.fits?center={RA},{DEC}&size={SIZE}pix&gzip=false")
def get(r):
    try:
        for attempt in range(4):
            resp = requests.get(url(r), timeout=120); b = resp.content
            if b[:6] == b"SIMPLE": break
            time.sleep(3 * (attempt + 1))
        else:
            print("  нет кадра", resp.status_code, b[:80]); return None
        h = fits.open(io.BytesIO(b))[0]
        img = h.data.astype(float)
        if min(img.shape) < SIZE - 2: return None
        img = np.nan_to_num(img, nan=np.nanmedian(img))
        zp = h.header.get("MAGZP")
        if zp is None: return None
        img = (img - np.median(img)) * 10 ** (-0.4 * (zp - 26.0))   # единая шкала потока
        x, y = WCS(h.header).all_world2pix(RA, DEC, 0)
        x0, y0 = int(round(float(x))) - C, int(round(float(y))) - C
        if x0 < 0 or y0 < 0 or x0 + 2 * C + 1 > img.shape[1] or y0 + 2 * C + 1 > img.shape[0]: return None
        img = img[y0:y0 + 2 * C + 1, x0:x0 + 2 * C + 1]; x, y = x - x0, y - y0
        yy, xx = np.mgrid[:2 * C + 1, :2 * C + 1]
        ap = ((xx - x) ** 2 + (yy - y) ** 2) < 4 ** 2
        flux = img[ap].sum(); noise = 1.4826 * np.median(np.abs(img - np.median(img))) * np.sqrt(ap.sum())
        if h.header.get("CD2_2", 1) < 0: img = img[::-1]
        if h.header.get("CD1_1", -1) > 0: img = img[:, ::-1]
        return dict(f=r.filtercode[1], yr=round(float(r.yr), 3), q=float(r.q), date=str(r.obsdate)[:10], seeing=round(float(r.seeing), 2),
                    lim=round(float(r.maglimit), 2), mag=round(float(26.0 - 2.5 * np.log10(flux)), 2) if flux > 3 * noise else None, img=img)
    except Exception as e:
        print("  сбой", type(e).__name__, str(e)[:80]); return None
rows = [r for r in pick.itertuples(index=False)]
with ThreadPoolExecutor(3) as ex: res = [x for x in ex.map(get, rows) if x]
best = {}
for x in sorted(res, key=lambda x: -x["lim"]): best.setdefault((x["f"], x["q"]), x)
frames = sorted(best.values(), key=lambda x: (x["f"], x["yr"]))
VMAX = {"g": 600, "r": 1500, "i": 2500}   # насыщение шкалы (asinh), одно на фильтр
for x in frames:
    img = x.pop("img"); s = VMAX[x["f"]] / 40
    z = np.arcsinh(np.clip(img, -3 * s, None) / s) / np.arcsinh(VMAX[x["f"]] / s)
    z = np.clip((z + 0.15) / 1.15, 0, 1)
    name = f"{x['f']}_{x['yr']:.3f}.png"; x["file"] = name
    Image.fromarray((z[::-1] * 255).astype(np.uint8)).resize((455, 455), Image.LANCZOS).save("out/movie/" + name)
json.dump(frames, open("out/movie/frames.json", "w"), ensure_ascii=False)
print(len(frames), "кадров"); print(pd.DataFrame(frames)[["f", "yr", "mag", "lim", "seeing"]].to_string())
