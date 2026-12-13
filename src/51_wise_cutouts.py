"""Вырезки одиночных кадров NEOWISE (L1b) вокруг звезды с IRSA IBE.
python3 src/51_wise_cutouts.py <имя> <ra> <dec> [размер_угл_сек=180] -> data/wise_cut/<имя>/frames.csv + *.fits"""
import sys, os, io, requests, pandas as pd, time
from concurrent.futures import ThreadPoolExecutor
name, ra, dec = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); size = int(sys.argv[4]) if len(sys.argv) > 4 else 180
d = f"data/wise_cut/{name}"; os.makedirs(d, exist_ok=True)
B = "https://irsa.ipac.caltech.edu/ibe"
if not os.path.exists(d + "/frames.csv"):
    r = requests.get(f"{B}/search/wise/neowiser/p1bm_frm", params={"POS": f"{ra},{dec}", "ct": "csv"}, timeout=300)
    open(d + "/frames.csv", "w").write(r.text)
f = pd.read_csv(d + "/frames.csv"); f = f[f.qual_frame > 0]
def get(row):
    fn = f"{d}/{row.scan_id}{row.frame_num:03d}-w{row.band}.fits"
    if os.path.exists(fn): return 0
    u = f"{B}/data/wise/neowiser/p1bm_frm/{row.scangrp}/{row.scan_id}/{row.frame_num:03d}/{row.scan_id}{row.frame_num:03d}-w{row.band}-int-1b.fits"
    for k in range(4):
        try:
            r = requests.get(u, params={"center": f"{ra},{dec}", "size": f"{size}arcsec", "gzip": "false"}, timeout=120)
            if r.status_code == 200 and r.content[:6] == b"SIMPLE":
                open(fn, "wb").write(r.content); return 1
            if r.status_code in (400, 404): return -1
        except Exception: pass
        time.sleep(5)
    return -1
with ThreadPoolExecutor(3) as ex: res = list(ex.map(get, f.itertuples()))
print(name, len(f), "кадров; скачано", res.count(1), "было", res.count(0), "ошибок", res.count(-1))
