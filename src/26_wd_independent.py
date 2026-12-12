"""Независимые измерения блеска белого карлика 4685207753933299968 в 2014-2021:
NOIRLab Source Catalog DR2 (DECam) и SkyMapper DR4."""
import io, sys, requests, pandas as pd
RA, DEC = 3.266182, -75.311385
def tap(url, q, fmt="csv"):
    r = requests.post(url, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": fmt, "QUERY": q}, timeout=120)
    if r.status_code != 200 or "ERROR" in r.text[:300].upper():
        print("  ошибка", r.status_code, r.text[:300]); return None
    return pd.read_csv(io.StringIO(r.text))
print("NSC DR2 object")
o = tap("https://datalab.noirlab.edu/tap/sync",
        f"SELECT id,ra,dec,ndet,gmag,rmag,imag,zmag FROM nsc_dr2.object WHERE ra BETWEEN {RA-0.004} AND {RA+0.004} AND dec BETWEEN {DEC-0.001} AND {DEC+0.001}")
print(o)
if o is not None and len(o):
    for oid in o.id:
        m = tap("https://datalab.noirlab.edu/tap/sync",
                f"SELECT objectid,mjd,filter,mag_auto,magerr_auto,mag_aper2,fwhm,flags FROM nsc_dr2.meas WHERE objectid='{oid}'")
        if m is not None:
            m.to_csv(f"data/wd_nsc_{oid}.csv", index=False); print(m.sort_values("mjd").to_string())
print("SkyMapper DR4")
for base in ["https://api.skymapper.nci.org.au/public/tap/sync", "https://api.skymapper.nci.org.au/aus/tap/sync"]:
    s = tap(base, f"SELECT object_id,raj2000,dej2000,g_psf,r_psf,i_psf,ngood FROM dr4.master WHERE raj2000 BETWEEN {RA-0.004} AND {RA+0.004} AND dej2000 BETWEEN {DEC-0.001} AND {DEC+0.001}")
    print(base, s)
    if s is not None and len(s):
        for oid in s.object_id:
            p = tap(base, f"SELECT object_id,date,filter,mag_psf,e_mag_psf,flags,nimaflags FROM dr4.photometry WHERE object_id={oid}")
            if p is not None:
                p.to_csv("data/wd_skymapper.csv", index=False); print(p.sort_values("date").to_string())
        break
