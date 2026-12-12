"""Кривые блеска Gaia DR4 для произвольных звёзд постраничным чтением (datafusion).
  uv run --with datafusion,pandas,pyarrow python src/43_fetch_lc.py выход.parquet id1 id2 ..."""
import sys, importlib.util, pyarrow as pa, pyarrow.parquet as pq
from concurrent.futures import ThreadPoolExecutor
spec = importlib.util.spec_from_file_location("m", "src/39_wd_ephot_all.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
def one(s):
    for rel in m.files[m.region(s)]:
        t = m.query(rel, [s])
        if t.num_rows: print(s, t.num_rows, flush=True); return t
    print(s, "нет", flush=True); return None
if __name__ == "__main__":
    out, ids = sys.argv[1], [int(x) for x in sys.argv[2:]]
    with ThreadPoolExecutor(8) as ex: parts = [t for t in ex.map(one, ids) if t is not None]
    pq.write_table(pa.concat_tables(parts), out)
