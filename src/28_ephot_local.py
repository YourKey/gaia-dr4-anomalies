"""Кривая блеска Gaia DR4 для отдельных звёзд без указателя: файл находится по HEALPix-пути,
зашитому в source_id. Работает с любой машины.
  python3 src/28_ephot_local.py выход.parquet id1 id2 ..."""
import sys, re, fsspec, pyarrow.parquet as pq, pyarrow as pa, pyarrow.compute as pc
BASE = "https://cdn.gea.esac.esa.int/Gaia/gdr4/Photometry/EpochPhotometry/"
COLS = ["source_id", "transit_id", "g_obs_time", "g_mag", "g_flux_over_error", "bp_mag", "bp_flux_over_error",
        "rp_mag", "rp_flux_over_error", "transit_proc_flags"]
files = {}
for line in open("data/ephot_sizes.txt"):
    rel = line.split()[0][2:]
    files.setdefault(re.search(r"region=(\w+)/", rel).group(1), []).append(rel)
def hpath(s):
    h = s >> 35; base, rest = h >> 24, h & ((1 << 24) - 1)
    return "0123456789AB"[base] + "".join(str((rest >> (2 * i)) & 3) for i in range(11, -1, -1))
def fetch(sid):
    p = hpath(sid)
    reg = max((r for r in files if p.startswith(r)), key=len)
    fs = fsspec.filesystem("https")
    for rel in sorted(files[reg]):
        for attempt in range(4):
            try:
                f = pq.ParquetFile(fs.open(BASE + rel, block_size=1 << 20, cache_type="readahead")); break
            except Exception as e: err = e
        else: raise err
        i = f.schema_arrow.get_field_index("source_id")
        for g in range(f.metadata.num_row_groups):
            st = f.metadata.row_group(g).column(i).statistics
            if st.min <= sid <= st.max:
                t = f.read_row_group(g, columns=COLS)
                return t.filter(pc.equal(t["source_id"], sid))
    return None
if __name__ == "__main__":
    out, ids = sys.argv[1], [int(x) for x in sys.argv[2:]]
    parts = []
    for s in ids:
        t = fetch(s); print(s, None if t is None else t.num_rows, flush=True)
        if t is not None: parts.append(t)
    pq.write_table(pa.concat_tables(parts), out)
