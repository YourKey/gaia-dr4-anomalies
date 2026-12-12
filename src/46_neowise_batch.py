"""NEOWISE (W1/W2 single-exposure) для всех кандидатов обзора всего неба пакетами через TAP_UPLOAD IRSA.
  python3 src/46_neowise_batch.py [размер_пачки=60] [потоков=3] -> data/neo_batch/part_XXXX.csv (возобновляемо)"""
import pandas as pd, requests, time, sys, os
from concurrent.futures import ThreadPoolExecutor
OUT = os.environ.get("OUT", "data/neo_batch"); os.makedirs(OUT, exist_ok=True)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 60
T = int(sys.argv[2]) if len(sys.argv) > 2 else 3
m = pd.read_csv(os.environ.get("META", "data/allsky_meta.csv")).sort_values("source_id").reset_index(drop=True)
Q = ("SELECT u.sid,n.mjd,n.w1mpro,n.w1sigmpro,n.w1flux,n.w1sigflux,n.w2mpro,n.w2sigmpro,n.w2flux,n.w2sigflux,"
     "n.qual_frame,n.cc_flags,n.ra,n.dec FROM neowiser_p1bs_psd n, TAP_UPLOAD.t u "
     "WHERE CONTAINS(POINT('ICRS',n.ra,n.dec),CIRCLE('ICRS',u.ra,u.dec,0.000833))=1")
def work(i):
    f = f"{OUT}/part_{i:04d}.csv"
    if os.path.exists(f): return
    p = m.iloc[i * N:(i + 1) * N]
    vot = ('<?xml version="1.0"?><VOTABLE version="1.3" xmlns="http://www.ivoa.net/xml/VOTable/v1.3"><RESOURCE><TABLE>'
           '<FIELD name="sid" datatype="long"/><FIELD name="ra" datatype="double" unit="deg"/><FIELD name="dec" datatype="double" unit="deg"/>'
           '<DATA><TABLEDATA>' + "".join(f"<TR><TD>{r.source_id}</TD><TD>{r.ra}</TD><TD>{r.dec}</TD></TR>" for r in p.itertuples())
           + "</TABLEDATA></DATA></TABLE></RESOURCE></VOTABLE>")
    for k in range(4):
        t = time.time()
        try:
            r = requests.post("https://irsa.ipac.caltech.edu/TAP/sync", data=dict(QUERY=Q, FORMAT="CSV", UPLOAD="t,param:tab"),
                              files={"tab": ("t.xml", vot, "application/x-votable+xml")}, timeout=1800)
            if r.status_code == 200 and r.text.startswith("sid,"):
                open(f + ".tmp", "w").write(r.text); os.rename(f + ".tmp", f)
                print(i, len(p), r.text.count("\n"), round(time.time() - t), flush=True); return
            print(i, "bad", r.status_code, r.text[:200].replace("\n", " "), flush=True)
        except Exception as e:
            print(i, "err", repr(e)[:150], flush=True)
        time.sleep(30)
with ThreadPoolExecutor(T) as ex:
    list(ex.map(work, range((len(m) + N - 1) // N)))
