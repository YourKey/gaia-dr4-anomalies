"""Кривые блеска Gaia DR4 для белых карликов 200 пк, которых нет в vari_summary (E8).
Читает через datafusion со страничным индексом parquet: на объект уходит меньше 1 МБ вместо 67 МБ группы строк.
Результат: data/wd_ephot/<регион>.parquet, повторный запуск продолжает с места остановки.
  uv run --with datafusion,pandas,pyarrow src/39_wd_ephot_all.py [потоков]"""
import sys, re, os, time, threading, pandas as pd, pyarrow.parquet as pq, pyarrow as pa
from datafusion import SessionContext, SessionConfig
from datafusion.object_store import Http
from concurrent.futures import ThreadPoolExecutor
BASE = "https://cdn.gea.esac.esa.int/Gaia/gdr4/Photometry/EpochPhotometry/"
COLS = ["source_id", "transit_id", "g_obs_time", "g_mag", "g_flux_over_error", "bp_mag", "bp_flux_over_error",
        "rp_mag", "rp_flux_over_error", "transit_proc_flags"]
OUT = "data/wd_ephot"; os.makedirs(OUT, exist_ok=True)
files = {}
for line in open("data/ephot_sizes.txt"):
    rel = line.split()[0][2:]
    files.setdefault(re.search(r"region=(\w+)/", rel).group(1), []).append(rel)
for r in files: files[r].sort()
def hpath(s):
    h = s >> 35; base, rest = h >> 24, h & ((1 << 24) - 1)
    return "0123456789AB"[base] + "".join(str((rest >> (2 * i)) & 3) for i in range(11, -1, -1))
def region(s):
    p = hpath(s); return max((r for r in files if p.startswith(r)), key=len)

_tl = threading.local()
def ctx():
    if not hasattr(_tl, "c"):
        cfg = (SessionConfig().set("datafusion.execution.parquet.pushdown_filters", "true")
               .set("datafusion.execution.parquet.enable_page_index", "true")
               .set("datafusion.execution.target_partitions", "1"))
        _tl.c = SessionContext(cfg); _tl.k = 0
        _tl.c.register_object_store("https://", Http("https://cdn.gea.esac.esa.int"), "cdn.gea.esac.esa.int")
    return _tl.c

def query(rel, ids):
    c = ctx(); _tl.k += 1; name = f"t{threading.get_ident()}_{_tl.k}"
    for attempt in range(5):
        try:
            c.register_parquet(name, BASE + rel)
            t = c.sql(f"select {','.join(COLS)} from {name} where source_id in ({','.join(map(str, ids))})").to_arrow_table()
            c.deregister_table(name); return t
        except Exception as e:
            err = e; time.sleep(3 * (attempt + 1))
            try: c.deregister_table(name)
            except Exception: pass
    raise err

def work(item):
    reg, ids = item; out = f"{OUT}/{reg}.parquet"
    if os.path.exists(out): return reg, -1, 0
    try:
        parts = []; left = set(ids)
        for rel in files[reg]:
            if not left: break
            t = query(rel, sorted(left))
            if t.num_rows:
                parts.append(t); left -= set(t["source_id"].unique().to_pylist())
        tab = pa.concat_tables(parts) if parts else None
        if tab is None: open(out + ".empty", "w").close(); return reg, 0, len(left)
        pq.write_table(tab, out + ".tmp"); os.replace(out + ".tmp", out)
        return reg, len(ids) - len(left), len(left)
    except Exception as e:
        return reg, f"ERR {type(e).__name__}: {e}"[:200], 0

if __name__ == "__main__":
    nthr = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    w = pd.read_csv("data/wd_200pc.csv"); v = pd.read_csv("data/wd_vari.csv")
    rest = [int(s) for s in w.source_id[~w.source_id.isin(v.source_id)]]
    by = {}
    for s in rest: by.setdefault(region(s), []).append(s)
    items = sorted(by.items()); t0 = time.time(); done = 0
    print(len(rest), "объектов,", len(items), "регионов", flush=True)
    with ThreadPoolExecutor(nthr) as ex:
        for reg, n, miss in ex.map(work, items):
            done += 1
            if n != -1: print(f"{done}/{len(items)} {reg} найдено={n} нет={miss} {time.time()-t0:.0f}s", flush=True)
