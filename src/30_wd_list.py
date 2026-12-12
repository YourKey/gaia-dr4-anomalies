"""Список белых карликов ближе 200 пк из Gaia DR3 (асинхронный запрос к архиву ESA).
-> data/wd_200pc.csv"""
import time, requests, re
U = "https://gea.esac.esa.int/tap-server/tap/async"
Q = """SELECT source_id,ra,dec,parallax,phot_g_mean_mag,bp_rp FROM gaiadr3.gaia_source
WHERE parallax>5 AND parallax_over_error>10 AND bp_rp<1.6
AND phot_g_mean_mag+5*LOG10(parallax/100)>3.25*bp_rp+9.625 AND phot_g_mean_mag<18.2"""
r = requests.post(U, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "PHASE": "RUN", "QUERY": Q}, timeout=120)
job = r.url; print(job)
while True:
    ph = requests.get(job + "/phase", timeout=60).text.strip(); print(ph, flush=True)
    if ph in ("COMPLETED", "ERROR", "ABORTED"): break
    time.sleep(10)
t = requests.get(job + "/results/result", timeout=600).text
open("data/wd_200pc.csv", "w").write(t); print(t.count("\n") - 1, "строк")
