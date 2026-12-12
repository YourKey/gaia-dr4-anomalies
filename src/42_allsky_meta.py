"""Координаты и астрометрия кандидатов всего неба (data/allsky_q.parquet) из gaiadr4.gaia_source пачками по 50.
  python3 src/42_allsky_meta.py -> data/allsky_meta.csv"""
import pandas as pd, requests, io, os, time
from concurrent.futures import ThreadPoolExecutor
q = pd.read_parquet("data/allsky_q.parquet")
kn = ['in_vari_long_period_variable','in_vari_eclipsing_binary','in_vari_yso','in_vari_agn','in_vari_rrlyrae','in_vari_cepheid']
ids = [int(x) for x in q[~q[kn].any(axis=1)].source_id]
os.makedirs("data/allsky_meta_parts", exist_ok=True)
def get(k):
    f = f"data/allsky_meta_parts/{k:05d}.csv"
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
import glob
m = pd.concat([pd.read_csv(f) for f in glob.glob("data/allsky_meta_parts/*.csv")]); m.to_csv("data/allsky_meta.csv", index=False)
print(len(ids), ok, len(m))
