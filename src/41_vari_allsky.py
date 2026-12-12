"""Обзор всего неба по VariSummary DR4 (1788 файлов, 135 ГБ, 365 млн звёзд) с ноутбука.
datafusion читает только нужные столбцы и отбирает на лету гладкие асимметричные кривые (кандидаты в потускнения).
  uv run --with datafusion,pandas,pyarrow python src/41_vari_allsky.py [потоков] -> data/vari_all/*.parquet, data/vari_allsky.parquet"""
import sys, os, time, threading, glob, pandas as pd
from concurrent.futures import ThreadPoolExecutor
from datafusion import SessionContext, SessionConfig
from datafusion.object_store import Http
BASE = "https://cdn.gea.esac.esa.int/Gaia/gdr4/Variability/VariSummary/"
OUT = "data/vari_all"; os.makedirs(OUT, exist_ok=True)
COLS = ("source_id,num_selected_g_fov,time_duration_g_fov,median_mag_g_fov,min_mag_g_fov,max_mag_g_fov,mad_mag_g_fov,"
        "std_dev_mag_g_fov,skewness_mag_g_fov,kurtosis_mag_g_fov,abbe_mag_g_fov,median_mag_bp,max_mag_bp,mad_mag_bp,median_mag_rp,max_mag_rp,mad_mag_rp,"
        "in_vari_long_period_variable,in_vari_eclipsing_binary,in_vari_yso,in_vari_agn,in_vari_rrlyrae,in_vari_cepheid,"
        "in_vari_microlensing,in_vari_rotation_modulation,in_vari_short_timescale")
WHERE = ("num_selected_g_fov>=30 and abbe_mag_g_fov<0.5 and skewness_mag_g_fov>1 and median_mag_g_fov<17.5 "
         "and max_mag_g_fov-median_mag_g_fov>0.05")
_tl = threading.local()
def ctx():
    if not hasattr(_tl, "c"):
        cfg = (SessionConfig().set("datafusion.execution.parquet.pushdown_filters", "true")
               .set("datafusion.execution.parquet.enable_page_index", "true")
               .set("datafusion.execution.parquet.reorder_filters", "true")
               .set("datafusion.execution.target_partitions", "1"))
        _tl.c = SessionContext(cfg); _tl.k = 0
        _tl.c.register_object_store("https://", Http("https://cdn.gea.esac.esa.int"), "cdn.gea.esac.esa.int")
    return _tl.c
def work(rel):
    out = f"{OUT}/{os.path.basename(rel)}"
    if os.path.exists(out): return 0
    c = ctx(); err = None
    for attempt in range(6):
        _tl.k += 1; name = f"t{threading.get_ident()}_{_tl.k}"
        try:
            c.register_parquet(name, BASE + rel)
            d = c.sql(f"select {COLS} from {name} where {WHERE}").to_pandas()
            c.deregister_table(name)
            d.to_parquet(out + ".tmp"); os.replace(out + ".tmp", out); return len(d)
        except Exception as e:
            err = e; time.sleep(4 * (attempt + 1))
            try: c.deregister_table(name)
            except Exception: pass
    print("ERR", rel, str(err)[:150], flush=True); return 0
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    files = [l.split()[0][2:] for l in open("data/vari_sizes.txt") if l.strip()]
    t0 = time.time(); done = rows = 0
    with ThreadPoolExecutor(n) as ex:
        for k in ex.map(work, files):
            done += 1; rows += k
            if done % 50 == 0: print(f"{done}/{len(files)} строк {rows} {time.time()-t0:.0f}s", flush=True)
    fs = glob.glob(OUT + "/*.parquet")
    d = pd.concat([pd.read_parquet(f) for f in fs], ignore_index=True); d.to_parquet("data/vari_allsky.parquet")
    print("готово: файлов", len(fs), "строк", len(d), flush=True)
