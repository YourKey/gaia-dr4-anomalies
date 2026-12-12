"""Статистика кривых блеска DR4 для белых карликов ближе 200 пк (список из 30_wd_list.py):
запросы к gaiadr4.vari_summary пачками по 50, с дозаписью идентификаторов. -> data/wd_vari.csv"""
import io, time, requests, pandas as pd
from concurrent.futures import ThreadPoolExecutor
U = "https://gea.esac.esa.int/tap-server/tap/sync"
COLS = ("source_id,num_selected_g_fov,time_duration_g_fov,min_mag_g_fov,max_mag_g_fov,median_mag_g_fov,mad_mag_g_fov,std_dev_mag_g_fov,"
        "skewness_mag_g_fov,kurtosis_mag_g_fov,abbe_mag_g_fov,outlier_median_g_fov,median_mag_bp,max_mag_bp,mad_mag_bp,median_mag_rp,max_mag_rp,mad_mag_rp")
w = pd.read_csv("data/wd_200pc.csv")
ids = w.source_id.tolist()
import os, glob
os.makedirs("data/wd_vari_parts", exist_ok=True)
N = 50
def one(k):
    f = f"data/wd_vari_parts/{k:06d}.csv"
    if os.path.exists(f): return pd.read_csv(f)
    q = f"SELECT {COLS} FROM gaiadr4.vari_summary WHERE source_id IN ({','.join(map(str, ids[k:k+N]))})"
    for a in range(6):
        try:
            r = requests.post(U, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}, timeout=200)
            if r.text.startswith("source_id"):
                open(f, "w").write(r.text); print(k, flush=True); return pd.read_csv(f)
            print("  ответ", k, r.text[-120:].replace("\n", " "), flush=True)
        except Exception as e: print("  сбой", k, type(e).__name__, flush=True)
        time.sleep(8)
    return pd.DataFrame()
with ThreadPoolExecutor(3) as ex: parts = list(ex.map(one, range(0, len(ids), N)))
d = pd.concat(parts).merge(w, on="source_id"); d.to_csv("data/wd_vari.csv", index=False)
print(len(d), "из", len(w), "белых карликов есть в таблице переменных; пропущено пачек:", sum(len(p) == 0 for p in parts))
