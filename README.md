# Year-long grey dimming events of two nearby white dwarfs in Gaia DR4

Two white dwarfs within 125 pc show single, smooth, months-long dimming events in
Gaia DR4 epoch photometry. Neither event is described in the literature we could find
(checked 12 December 2026). Both dimmings are grey: equally deep in BP and RP.

| | WD J001303.61−751841.87 | SDSS J145540.88+175351.8 |
|---|---|---|
| Gaia DR3/DR4 source_id | 4685207753933299968 | 1188363918331170048 |
| RA, Dec (ICRS, deg) | 3.266182, −75.311385 | 223.920379, +17.897761 |
| Distance | 122 pc | 122 pc |
| G | 16.23 | 17.42 |
| Type | DA, Teff ≈ 20 100 K, log g ≈ 8.0 (Vincent+ 2024) | DA, Teff ≈ 10 800 K (Guidry+ 2021) |
| Event | 2016.06 → 2017.1, minimum 2016.48 | 2016.0 → 2016.6, minimum 2016.41 |
| Depth in G | 0.138 mag (12 %) | up to 0.23 mag (19 %) |
| Shape | smooth; ingress ≈ 150 d, egress ≥ 225 d | slow decline, then hour-scale changes near minimum |
| Colour (depth ratio) | BP/RP = 1.03 (+0.12 −0.10) | BP/G = 0.89 ± 0.12, RP/G = 1.06 ± 0.14 |
| Independent confirmation | **yes** — DECam g, r taken during the event | **no** — Gaia only so far |
| Status | new, confirmed | new candidate |

## 1. WD J001303.61−751841.87

![Gaia light curve and DECam points](figures/wd_confirm.png)

- **Gaia DR4.** 87 G-band transits. Outside the event the scatter is 0.4 %. Forty stars of
  similar brightness from the same archive file stay flat during the event (their light curves
  are not included in this repository).
- **DECam (NSC DR2 / DELVE DR2).** Two g and two r exposures at MJD 57630 (2016.63), inside the
  event, and one z exposure at MJD 58709 (2019.59), outside it. Zero points were tied to
  51 white dwarfs of similar colour using Gaia synthetic photometry. Relative to them the
  star is fainter by 0.057 mag in g (5.7σ) and 0.098 mag in r (7.7σ) during the event and
  normal in z after it (−0.006 mag). Gaia at the neighbouring epochs gives 0.11 and 0.06 mag.
- **SkyMapper DR4.** 49 measurements in 2014.8 and 2018.3–2021.7 only: the event is not covered;
  the star is constant outside it.
- **Spectrum.** VLT/X-shooter, 2023-10-03, public ESO archive, programme 112.25GY.001
  (ADP.2023-10-09T08:15:00.848 and .852). A plain DA spectrum: Ca II K −29 ± 10 mÅ,
  Mg II 4481 +6 ± 9 mÅ, no He I, no Ca II triplet emission. No metals or gas disc are detected
  seven years after the event. At 20 000 K weak pollution is hard to see in the optical, so this
  is a non-detection, not an exclusion.

  ![X-shooter spectrum](figures/wd_spectrum.png)
- **Other checks.** No infrared excess (Xu+ 2020). No Gaia source within 22″. RUWE 0.97, no
  astrometric excess noise. VSX lists the star only as a generic Gaia DR3 variable white dwarf.
  It is not among the 23 white dwarfs with debris transits compiled by van Roestel et al.
  (arXiv:2609.08923), nor in the gaia-dr4-fading-stars catalogue (their depth threshold is 0.3 mag).

**Reading.** A grey 12 % dimming lasting about a year needs large grains (≳ 1 µm) or opaque
clumps. If it was a single passage of an orbiting cloud, the cloud is smaller than its orbit only
for a ≳ 3 au. Dust closer than about 1 R☉ would sublimate at this temperature.

## 2. SDSS J145540.88+175351.8 (candidate)

![Gaia and ZTF](figures/wd_j1455.png)

- **Gaia DR4.** Fainter by 0.06–0.085 mag in 2016.00–2016.14; by 0.15–0.23 mag at 2016.41 with
  changes within hours; 0.10 → 0.07 mag 6.5 days later; back to normal by 2016.63.
- **Before and after.** Pan-STARRS DR2 (2010–2014) and ZTF (2018–2025) show a constant star;
  yearly ZTF medians agree within 0.01 mag.
- **Literature.** Guidry et al. 2021 (ApJ 912, 125) list it among the 1 % most variable white
  dwarfs in Gaia DR2 as an unconfirmed variable, without an explanation. The 2016 event explains
  that flag. We did not verify that table row against the journal version.
- **Missing.** No independent photometry during 2016 yet (the NOIRLab Data Lab service was down
  when we tried). No spectrum found in SDSS DR18.

## How the objects were found

1. A search for smooth dimmings in Gaia DR4 epoch photometry of stars within 100 pc gave the
   first white dwarf.
2. The same criteria were then applied to `gaiadr4.vari_summary` statistics of white dwarfs within
   200 pc (16 385 selected from Gaia DR3; only 4 411 have a `vari_summary` row; 2 of 328 query
   batches failed). Criteria: ≥ 40 G transits, Abbe value < 0.7, skewness > 1, maximum dimming
   > 0.04 mag and > 6σ, no comparable brightening. This returns 38 objects (`data/wd_cands.csv`).
3. The selection recovers four known debris-transit white dwarfs blindly: ZTF J0923+4236,
   WD 1145+017, SBSS 1232+563 and ZTF J0347−1802. WD J0013−7518 ranks first by a wide margin
   (Abbe value 0.056; the next is 0.25).
4. Rejected: dips confined to the first months of the mission (late 2014 – early 2015), which
   appear in about twenty white dwarfs at once; sources with BP/RP excess factor > 1.3 (blended
   neighbours); G 191-B2B (too bright).

All 38 light curves: [figures/wd_cands1.png](figures/wd_cands1.png),
[figures/wd_cands2.png](figures/wd_cands2.png).

## Addendum: the fading M dwarf Gaia DR4 2241990009599974656

This star (144 pc, dimmed by about 2.5 mag for most of a decade) was published first by the
[gaia-dr4-fading-stars](https://github.com/Frostbyrne/gaia-dr4-fading-stars) project
(DOI 10.5281/zenodo.24943346); priority is theirs. We found it independently and add two checks:

- Pan-STARRS DR2 shows a flat light curve in 2009.5–2014.8, before the dimming.
- The star has no co-moving group: 33 stars with similar motion within 12°, against 17–41 in
  control fields. It lies on the main sequence, so it does not look young.

![M dwarf](figures/fading_dwarf.png)

The same star on ZTF r-band images, 2018–2025 (81″ field, target in the circle; one best frame
per quarter). The aperture magnitudes on the right include light from a neighbour 2.5″ away, so
the drop looks shallower than in the PSF light curve above.

![ZTF animation](figures/fading_dwarf.gif)

## Caveats

- The second object rests on Gaia alone.
- The DECam calibration uses Gaia DR3 synthetic photometry, whose mean spectra include the event.
- 72 % of the white dwarfs within 200 pc have no `vari_summary` row and were not searched.
- The ESO spectra are not included here; they can be downloaded from the ESO archive by the
  ADP identifiers above (place them in `data/eso/` to run `src/35_wd_spectrum.py`).
- The analysis was carried out by an AI model (Claude Fable 5.2, in Claude Code) directed by
  the author. Numbers were recomputed from the data in this repository, but no professional
  astronomer has reviewed them.

## Contents

- `data/` — Gaia DR4 light curves (`main_lc.parquet`, `wdc_lc*.parquet`), DECam and SkyMapper
  measurements, the calibration sample, `vari_summary` statistics of the 4 411 white dwarfs
  searched, candidates, ZTF and Pan-STARRS light curves. Two inputs are not stored because they
  are reproducible: the 200 pc white-dwarf list (`src/30_wd_list.py` rebuilds
  `data/wd_200pc.csv` from the Gaia archive) and the file listing of Gaia DR4 epoch photometry
  (save `https://cdn.gea.esac.esa.int/Gaia/gdr4/Photometry/EpochPhotometry/_data_file_sizes.txt`
  as `data/ephot_sizes.txt` before running `src/28_ephot_local.py`).
- `src/` — scripts that fetched the data and made the figures (comments are in Russian).
  `28_ephot_local.py` reads the Gaia DR4 light curve of any source directly from the bulk files
  using the HEALPix path encoded in `source_id`.
- `figures/` — the plots shown above.

## Data sources

Gaia DR4 (ESA/DPAC), NOIRLab Source Catalog DR2 and DELVE DR2 (DECam), SkyMapper DR4,
Pan-STARRS1 DR2 (MAST), ZTF (IRSA), ESO Science Archive, VizieR, SIMBAD, AAVSO VSX.

## Author

Yuriy Kochenin — [t.me/yourkey](https://t.me/yourkey). Analysis: Claude Fable 5.2 (Anthropic).

## Licence

Code: MIT. Text and figures: CC BY 4.0.
