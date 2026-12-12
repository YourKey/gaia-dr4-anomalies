"""Поиск ИК-подъёмов (W1 и W2 одновременно, W2 сильнее) в NEOWISE у кандидатов обзора всего неба.
  python3 src/48_ir_step_search.py -> data/ir_steps.csv"""
import pandas as pd, numpy as np, glob, os
w = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(os.environ.get("IN", "data/neo_batch") + "/part_*.csv"))], ignore_index=True)
w = w[w.qual_frame > 0]; print("строк", len(w), "звёзд", w.sid.nunique())
w["cc"] = w.cc_flags.astype(str).str.zfill(4).str[:2]
out = []
for sid, t in w.groupby("sid"):
    t = t.copy(); t["v"] = ((t.mjd - 56600) // 100).astype(int)
    g = t.groupby("v").agg(mjd=("mjd", "median"), n=("mjd", "size"), f1=("w1flux", "mean"), s1=("w1flux", "std"), f2=("w2flux", "mean"), s2=("w2flux", "std"))
    g = g[g.n >= 5]
    if len(g) < 10: continue
    yr = 2000 + (g.mjd.values - 51544.5) / 365.25
    e1 = np.maximum(g.s1 / np.sqrt(g.n), 0.01 * abs(g.f1)).values; e2 = np.maximum(g.s2 / np.sqrt(g.n), 0.01 * abs(g.f2)).values
    f1, f2 = g.f1.values, g.f2.values; best = None
    for k in range(3, len(g) - 1):            # до: 0..k-1 ; после: k..k+3 (подъём может затухать)
        a = slice(0, k); b = slice(k, min(k + 4, len(g)))
        m1, m2 = f1[a].mean(), f2[a].mean()
        sa1 = max(f1[a].std(ddof=1), np.median(e1)) / np.sqrt(k); sa2 = max(f2[a].std(ddof=1), np.median(e2)) / np.sqrt(k)
        nb = b.stop - b.start
        d1 = f1[b].mean() - m1; d2 = f2[b].mean() - m2
        z1 = d1 / np.hypot(sa1, np.sqrt((e1[b] ** 2).sum()) / nb); z2 = d2 / np.hypot(sa2, np.sqrt((e2[b] ** 2).sum()) / nb)
        sc = min(z1, z2)
        if best is None or sc > best[0]: best = (sc, yr[k], z1, z2, d1 / m1, d2 / m2, f1[a].std(ddof=1) / m1, f2[a].std(ddof=1) / m2, k)
    w1 = -2.5 * np.log10(np.median(f1) / 309.54e3 * 1) if np.median(f1) > 0 else np.nan
    out.append(dict(source_id=sid, nv=len(g), score=best[0], yr=best[1], z1=best[2], z2=best[3], x1=best[4], x2=best[5], pre_rms1=best[6], pre_rms2=best[7],
                    w1mag=t.w1mpro.median(), w12=(t.w1mpro - t.w2mpro).median(), cc_bad=(t.cc != "00").mean()))
o = pd.DataFrame(out).sort_values("score", ascending=False); o.to_csv(os.environ.get("OUTF", "data/ir_steps.csv"), index=False)
pd.set_option("display.width", 250); print(o.head(45).round(3).to_string(index=False))
