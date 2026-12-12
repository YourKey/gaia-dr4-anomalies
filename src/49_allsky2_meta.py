"""Расширенная выборка для ИК-поиска: n>=40, dip>0.15 и >8σ, bri<5σ+0.02, вне классов Gaia, ещё не проверенные.
  python3 src/49_allsky2_meta.py -> data/allsky2_meta.csv (координаты из gaiadr4.gaia_source пачками по 50)"""
import pandas as pd, requests, os, time, glob
from concurrent.futures import ThreadPoolExecutor
v = pd.read_parquet("data/vari_allsky.parquet")
kn = ['in_vari_long_period_variable','in_vari_eclipsing_binary','in_vari_yso','in_vari_agn','in_vari_rrlyrae','in_vari_cepheid']
sig = 1.4826 * v.mad_mag_g_fov; dip = v.max_mag_g_fov - v.median_mag_g_fov; bri = v.median_mag_g_fov - v.min_mag_g_fov
s = v[(v.num_selected_g_fov >= 40) & (dip > 0.15) & (dip > 8 * sig) & (bri < 5 * sig + 0.02) & ~v[kn].fillna(False).any(axis=1)]
ids = sorted(set(int(x) for x in s.source_id) - set(pd.read_csv("data/allsky_meta.csv").source_id))
os.makedirs("data/allsky2_meta_parts", exist_ok=True)
def get(k):
    f = f"data/allsky2_meta_parts/{k:05d}.csv"
    if os.path.exists(f): return 1
    sql = ("SELECT source_id,ra,dec,l,b,parallax,parallax_over_error,pmra,pmdec,ruwe,phot_g_mean_mag,bp_rp,"
           "ipd_frac_multi_peak,ipd_frac_odd_win FROM gaiadr4.gaia_source WHERE source_id IN (%s)" % ",".join(map(str, ids[k:k+50])))
    for a in range(4):
        try:
            r = requests.post("https://gea.esac.esa.int/tap-server/tap/sync", data=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=sql), timeout=200)
            if r.text.startswith("source_id"): open(f, "w").write(r.text); return 1
            err = r.text[:200]
        except Exception as e: err = str(e)[:200]
        time.sleep(5)
    print("ERR", k, err, flush=True); return 0
with ThreadPoolExecutor(3) as ex: ok = sum(ex.map(get, range(0, len(ids), 50)))
m = pd.concat([pd.read_csv(f) for f in glob.glob("data/allsky2_meta_parts/*.csv")]); m.to_csv("data/allsky2_meta.csv", index=False)
print(len(ids), ok, len(m))
