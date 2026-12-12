"""NEOWISE (W1/W2, 2014–2024) по эпохам для кандидатов: медианы по визитам.
  python3 src/44_neowise.py id1 id2 ...  (координаты из data/allsky_meta.csv) -> data/neowise_<id>.csv, печать визитов"""
import sys, io, os, requests, pandas as pd, numpy as np
m = pd.read_csv("data/allsky_meta.csv").set_index("source_id")
def get(sid):
    f = f"data/neowise_{sid}.csv"
    if not os.path.exists(f):
        ra, dec = m.loc[sid, ["ra", "dec"]]
        q = (f"SELECT ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,qual_frame,cc_flags FROM neowiser_p1bs_psd "
             f"WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{dec},{3/3600}))=1")
        r = requests.get("https://irsa.ipac.caltech.edu/TAP/sync", params=dict(QUERY=q, FORMAT="CSV"), timeout=300)
        open(f, "w").write(r.text)
    w = pd.read_csv(f); w = w[w.qual_frame > 0]
    w["v"] = ((w.mjd - w.mjd.min()) // 100).astype(int)
    g = w.groupby("v").agg(mjd=("mjd", "median"), w1=("w1mpro", "median"), w2=("w2mpro", "median"), n=("mjd", "size"))
    g["year"] = 2000 + (g.mjd - 51544.5) / 365.25
    return g
if __name__ == "__main__":
    for s in sys.argv[1:]:
        g = get(int(s)); print(s, "W1-W2 медиана", round((g.w1 - g.w2).median(), 3))
        print(g[["year", "w1", "w2", "n"]].round(3).to_string(index=False))
