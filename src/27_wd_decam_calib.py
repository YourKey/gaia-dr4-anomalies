"""Калибровка: разность DELVE (DECam) минус синтетическая фотометрия Gaia для горячих
белых карликов того же цвета, что 4685207753933299968. Нужна, чтобы понять,
был ли карлик слабее нормы на снимке DECam 2016.63."""
import io, requests, pandas as pd, numpy as np
from concurrent.futures import ThreadPoolExecutor
def tap(u, q, t=180):
    r = requests.post(u, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}, timeout=t)
    return pd.read_csv(io.StringIO(r.text))
q = """SELECT g.source_id,g.ra,g.dec,g.pmra,g.pmdec,g.phot_g_mean_mag,g.bp_rp,
s.g_sdss_mag,s.r_sdss_mag,s.z_sdss_mag
FROM gaiadr3.gaia_source AS g JOIN gaiadr3.synthetic_photometry_gspc AS s USING (source_id)
WHERE g.parallax>5 AND g.parallax_over_error>20 AND g.bp_rp BETWEEN -0.32 AND -0.18
AND g.phot_g_mean_mag BETWEEN 15.3 AND 17.0 AND g.phot_g_mean_mag+5*LOG10(g.parallax/100)>10
AND g.dec<-30"""
w = tap("https://gea.esac.esa.int/tap-server/tap/sync", q).sample(120, random_state=1); print(len(w), "белых карликов", flush=True)
def one(row):
    d = 0.0012
    try:
        x = tap("https://datalab.noirlab.edu/tap/sync",
                f"SELECT ra,dec,mag_auto_g,mag_auto_r,mag_auto_z,mag_psf_g,mag_psf_r,mag_psf_z,flags_g,flags_r,flags_z FROM delve_dr2.objects WHERE 't'=q3c_radial_query(ra,dec,{row.ra},{row.dec},0.0008)", 60)
    except Exception: return None
    if len(x) == 0: return None
    x['sep'] = np.hypot((x.ra-row.ra)*np.cos(np.radians(row.dec)), x.dec-row.dec)*3600
    x = x.sort_values('sep').rename(columns={'ra':'ra_d','dec':'dec_d'})
    if x.sep.iloc[0] > 2.5: return None
    return {**row._asdict(), **x.iloc[0].to_dict()}
with ThreadPoolExecutor(6) as ex: res = [r for r in ex.map(one, w.itertuples(index=False)) if r]
d = pd.DataFrame(res); d.to_csv("data/wd_decam_calib.csv", index=False); print(len(d), "найдено в DELVE")
tgt = {"g": (16.053587, 16.146837, 16.13742), "r": (16.417433, 16.610046, 16.587576), "z": (16.997885, 17.084404, 17.064928)}
for b in "grz":
    for kind, k in (("auto", 1), ("psf", 2)):
        m = d[(d[f"mag_{kind}_{b}"] < 30) & (d[f"flags_{b}"] == 0)]
        diff = m[f"mag_{kind}_{b}"] - m[f"{b}_sdss_mag"]
        med = diff.median(); mad = 1.4826 * (diff - med).abs().median()
        t = tgt[b][k] - tgt[b][0]
        print(f"{b} {kind}: n={len(m)} медиана {med:+.3f} разброс {mad:.3f} | наш объект {t:+.3f} -> избыток {t-med:+.3f} ({(t-med)/mad:.1f} сигма)")
