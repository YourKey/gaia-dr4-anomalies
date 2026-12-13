# Anomalous dimming events in Gaia DR4 light curves

Sections 1–2: year-long grey dimmings of two nearby white dwarfs. Section 3: an all-sky search
and a mid-infrared brightening of the dipper ASASSN-V J060000.76−310027.8. Section 4: a
previously unknown K dwarf with an abrupt dimming in 2016 followed by lasting warm-dust emission. Section 5: mid-infrared
flares next to the dips of five more stars, three of them from a published dipper list.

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

## 3. All-sky search: mid-infrared brightening of ASASSN-V J060000.76−310027.8

*Added 12 December 2026.*

We read the Gaia DR4 `vari_summary` statistics of all 365 million sources (1 788 bulk files,
only the needed columns) and kept quiet stars with one smooth, one-sided dimming
(≥ 40 transits, Abbe < 0.3, dip > 0.1 mag and > 10σ, no brightening). 3 347 sources pass;
1 864 of them are not in any Gaia variability class. The fading M dwarf and the white dwarf of
section 1 come out at the very top of the list (Abbe 0.029 and 0.056); U Aqr, MV Lyr, HV And
and BG Tri are recovered blindly.

One of the recovered stars is the well-known dipper **ASASSN-V J060000.76−310027.8**
(Gaia DR3/DR4 2891196718939580672; K5 dwarf, 156 pc; Way et al. 2019, ATel 13346), whose
0.9 mag, ≈ 580-day dimming started in October 2019. ATel 13361 (December 2019) reported no
infrared excess from archival photometry, and the event has been discussed as an occultation
by a cold dust structure, possibly around an unseen companion.

NEOWISE single-exposure photometry (IRSA `neowiser_p1bs_psd`, medians per visit) shows that an
excess **appeared with the event**:

| Visit | W1 (3.4 µm) | W2 (4.6 µm) | Colour temperature of the excess |
|---|---|---|---|
| 2014.2 – 2019.73 (12 visits) | constant, rms 0.005 mag | constant, rms 0.005 mag | — |
| 2020.15 | +4.9 % | +15.3 % | ≈ 810 K |
| 2020.73 | +4.2 % | +12.2 % | ≈ 860 K |
| 2021.16 | +3.0 % | +11.5 % | ≈ 720 K |
| 2021.72 | +2.3 % | +7.9 % | ≈ 760 K |
| 2022.16 | +1.7 % | +6.0 % | ≈ 745 K |
| 2022.7 – 2024.2 | +1.3 … +2.3 % | +2.6 … +4.6 % | poorly constrained |

- The last visit before the dimming (late September 2019) shows no excess; the first visit
  after its onset (February 2020) shows the maximum. The W2 step is 0.155 ± 0.004 mag, about
  30 times the pre-event scatter.
- The image centroid follows the star's proper motion with no jump in 2020, so this is not a
  neighbouring source.
- The star was optically dimmed during the 2020–2021 visits, so the quoted excess is a lower
  limit on the dust emission.
- The excess outlives the optical event (which ended in mid-2021) and is still present in the
  last NEOWISE visit (2024.2).

Our reading: warm (≈ 800 K) dust appeared close to the star itself at the time of the dimming
and then faded over years. This is hard to reconcile with a cold disc around a distant
companion and resembles the collision-afterglow picture proposed for ASASSN-21qj, although
there the infrared brightening preceded the optical dimming by 2.5 years. We found no
publication reporting this infrared brightening (ATels 13346–13450, arXiv:2507.03080,
arXiv:2507.19594, OpenAlex, Semantic Scholar, arXiv search; NASA ADS full text could not be
queried).

![J0600](figures/j0600_ir.png)

The same on the NEOWISE single-exposure images (see "Image-level check" in section 5):

![J0600 WISE](figures/wise_J0600.gif)

### Other long dimmings of main-sequence stars

Among the smoothest candidates (Abbe < 0.15, parallax S/N > 5, uncrowded) 41 lie on the main
sequence with a dip shallower than 1.5 mag (`data/allsky_ms41.csv`; light curves in
`figures/allsky_ms_a.png`, `figures/allsky_ms_b.png`). 25 of them are in neither SIMBAD nor VSX,
and none had a Gaia science alert. NEOWISE was checked for all 41 (`data/allsky_ms_ir.csv`).
Slow 0.1–0.2 mag trends without sharp edges are probably spot activity (several such stars carry
an automatic RS label in VSX); the isolated dips are the interesting ones. Two examples:

- **Gaia DR4 5385803953130574592** (M dwarf, 415 pc, G 16.9): slow decline from 2017.3, minimum
  0.18 mag in mid-2018, fast recovery. NEOWISE shows the same dip (W1 0.12, W2 0.21 mag in the
  2018.44 visit): a grey event. Not in SIMBAD or VSX.
- **Gaia DR4 494545250548391680** (K dwarf, 950 pc, G 15.8): a nearly symmetric 0.17 mag dip
  lasting one year (2017.2–2018.2), deeper in BP than in RP, ≤ 0.03 mag in W1; ZTF is flat to
  0.01 mag in 2018.5–2026. Not in SIMBAD or VSX.

![M dwarf grey dimming](figures/dim_5385.png)
![K dwarf dip](figures/dim_4945.png)

Two deeper events in the Galactic plane turned out to be catalogued variables: ZTF18accatex
(VSX "NL/VY:", although the star has main-sequence K-dwarf colours; ZTF shows a 1.4 mag eclipse
from 2019 to 2024 with full recovery) and STSP J221911.01+554834.7 (YSO).

### The remaining white dwarfs

The 72 % of white dwarfs within 200 pc that have no `vari_summary` row were searched directly in
the epoch photometry (11 711 light curves). No new event was found (`data/wd_ephot_cands.csv`:
30 candidates, all single outliers or contamination). Raw DR4 epoch photometry has a bad
interval around day 1953–1959 (2015.35), where 30–60 % of the transits of all stars are too
faint; it must be masked.

## 4. Gaia DR4 5415437921806122880: abrupt dimming followed by lasting mid-infrared brightening

A K0 dwarf (T_eff ≈ 5150 K, G = 16.0, ≈ 1.2 kpc, b = +10°; RA 152.40217, Dec −43.37508) that is
in neither SIMBAD nor VSX and had no Gaia science alert. It was one of the 41 main-sequence
candidates of the all-sky search.

- **Gaia DR4.** Constant until 2016.14 (rms 0.017 mag). Between two visits 18 days apart
  (March 2016) the star dropped by ≥ 0.78 mag in G (0.95 in BP, 0.67 in RP, i.e. reddened) and
  was already recovering by 0.1 mag within the 10 hours of that visit. It was 0.44 mag down
  51 days later, 0.13 mag after 110 days, and then a ≈ 0.1 mag tail faded out by mid-2018.
- **SkyMapper DR4 (independent).** In February 2017 the star is fainter than in 2015 by
  0.11 (g), 0.075 (r), 0.05 (i) and 0.04 mag (z), matching Gaia. In April 2021 — after the end
  of the DR4 time span — it is again fainter by 0.07–0.10 (g, r) and 0.05 mag (i).
- **NEOWISE.** Using the per-exposure profile-fit fluxes, the five visits before the event are
  flat and agree with AllWISE 2010 (W1 = 14.14, W2 = 14.21; K − W1 = −0.05, no excess). From the
  first visit after the event (2016.42) to the end of the mission (2024.4) the star is brighter by
  **8.2 ± 1.1 % in W1 and 24.6 ± 3.2 % in W2** (≈ 7σ each), with no decline. A comparison star
  15″ away measured on the same frames changes by −3.4 % (W1) and −0.1 ± 4 % (W2). The NEOWISE
  centroid does not move (< 0.2″); the nearest Gaia source is G = 20.8 at 8.4″.
- The excess has a colour temperature of ≈ 730 K and L_dust/L_* ≈ 0.9 %. For this star that
  corresponds to dust at ≈ 0.1 au (orbital period ≈ 12 d). With 1 µm grains the emitting area
  needs at least ≈ 10^17 kg of dust, the mass of a body some tens of km across.

A sudden, reddened dimming with a simultaneous and persistent appearance of warm dust around a
previously dust-free main-sequence star is what a disruption or collision of bodies close to the
star would produce (compare ASASSN-21qj, Gaia20ehk = Gaia-GIC-1 in arXiv:2603.10952, and section 3).
We found no previous report of this star: nothing in SIMBAD, VSX, the Transient Name Server (5″ and
20″) or web searches for its identifiers (checked 12 December 2026; ADS full text not searched). Unlike J060000 the infrared excess has
not decayed in eight years, and the star dimmed again in 2021.

![5415](figures/d5415.png)

Caveats specific to this object: AllWISE flags the source as possibly affected by a diffraction
spike of a K = 7.5 star 1.8′ away (the single-exposure NEOWISE flags are clean, and the
comparison star is flat); there is no optical light curve after 2021. The brightening was
re-measured on the single-exposure images themselves (see "Image-level check" in section 5):
+9.5 ± 0.4 % in W1 and +27.7 ± 1.2 % in W2 after 2016.2, with six comparison stars within ±1 %
and ±5 %.

![5415 WISE frames](figures/wise_5415.gif)

### Mid-infrared light curves of the whole candidate list

NEOWISE single-exposure photometry was retrieved for 1567 of the 1807 all-sky candidates with a
positional table upload to the IRSA TAP service (`src/46_neowise_batch.py`, about one second per
star; `data/neowise_allsky.parquet`). `src/48_ir_step_search.py` looks for a simultaneous rise in
W1 and W2 (`data/ir_steps_meta.csv`). 63 stars rise at > 10σ. Almost all of them are luminous
(M_G = 0–2), blue or reddened stars in the Galactic plane — the behaviour of Be stars building a
disc — and are not followed up here. Among dwarfs (M_G > 3.3, W1 − W2 < 0.3) the significant
cases are this star, J060000, and ATO J339.4236+39.5190 (Gaia DR4 1908310667480617344 = Gaia21ajl = AT 2021azd, a Lac OB1 member), a known
T Tauri dipper with a pre-existing 22 µm excess whose W1/W2 fluxes rose by factors 2.2/3.2 in
2020–2022 while ZTF shows irregular dips of up to 2 mag from mid-2019 onwards.

## 5. Mid-infrared flares accompanying dips of main-sequence stars

The NEOWISE test of sections 3–4 was extended to (a) 5229 further Gaia DR4 stars with a dip
> 0.15 mag and > 8σ (`src/49_allsky2_meta.py`; 4610 of them have NEOWISE data: `data/neowise_allsky2.parquet`, `data/ir_steps2_meta.csv`) and (b) the 81
main-sequence dippers of Tzanidakis et al. 2025 (ApJ 991, 118; `data/tz2025_dippers.csv`). That
paper inspected unTimely W1/W2 epochal coadds and reports no infrared brightening or dimming at the
times of the dips. Using per-exposure profile-fit fluxes in both bands
(`data/neowise_tz2025.parquet`, summary `data/tz2025_ir.csv`) we find a brightening next to the
dip for three of the 78 stars with data, and two more stars in sample (a):

| Gaia DR4 source_id | Star | Optical | NEOWISE | Order |
|---|---|---|---|---|
| 198430753251200128 (ZTF18acebnyy; in Tzanidakis+) | dwarf, 1.1 kpc, G 16.7 | one dip, onset 2018.8, minimum 2019.15–2019.3 (0.48 mag g, 0.35 mag r), normal by 2020.0 and flat to 2025.8 (ZTF) | flat to 2018.12; 2018.69: W1 +11 %, W2 +31 %; +8/+21 % (2019.12); +5/+10 % (2019.69); normal by 2020.7 | infrared peak ≈ 5 months before optical minimum |
| 2082534881979041280 (in Tzanidakis+) | K dwarf, 330 pc, G 13.6 | G 13.62 → 17.12 (2018.10) → 17.74 (2018.21) → 13.88 (2018.29) → 16.35 (2018.38) → 13.70 (2018.54) | visit 2018.38 (26 exposures): W2 +19 % (8σ), W1 −5 % (2.7σ); the other 22 visits within ±3 % | simultaneous |
| 5610215925634754048 (VSX: ROT) | K7/M0 dwarf, 715 pc, G 16.6 | flat to 2019.3; dips of 0.1–0.4 mag at 2019.35, 2019.60, 2019.77 | W1 +11 → +20 %, W2 +24 → +38 % from 2017.23 to 2019.22, back to normal in 2021 | infrared onset ≈ 2 years before the dips |
| 2056352761339940608 (not in SIMBAD/VSX) | G 13.6, BP−RP 1.51, 1.8 kpc, b = −2° (reddened; probably a late-B/A star, see below) | constant to 0.004 mag rms in 2015–2019.3; smooth dimming from 2019.5, minimum 2020.25–2020.5 (0.15 mag g, 0.13 r, 0.105 i), smooth recovery by 2022.5, flat to 2025.8 | within 1–2 % to 2019.8; +3.5/+7.4 % (2020.36), +7.2/+12.4 % (2021.4), +1.7/+6.4 % (2022.4), normal in 2023.4 | simultaneous, same duration |
| 2216259719528247808 (in Tzanidakis+) | K dwarf, 0.9 kpc | irregular at ±0.1 mag before; three dips from 2018.4 | W1 +4–6 %, W2 +9–12 % in four visits 2017.0–2018.5 | infrared first (weaker case) |

![1984](figures/d1984.png)
![2082](figures/d2082.png)
![5610](figures/d5610.png)
![2056](figures/d2056.png)

Together with J060000 (section 3) and Gaia DR4 5415437921806122880 (section 4) these are seven
stars (see the reassessment of their nature below — not all of them were dust-free dwarfs) in which a dimming episode is accompanied by a temporary
or lasting appearance of warm dust. In two or three of them the infrared rise precedes the optical
dips, the order reported for ASASSN-21qj and interpreted there as a collision afterglow followed
by the transit of the debris cloud.

Black-body fits to the W1/W2 excesses (Monte Carlo over the flux errors; stellar temperatures
estimated from colour) give similar dust in all cases:

| Star | T_dust (K) | L_dust/L_* |
|---|---|---|
| J060000 (first visit after onset) | 640 (560–740) | 0.9 % |
| 5415437921806122880 (2016–2024 mean) | 740 (660–820) | 0.9 % |
| 198430753251200128 (peak) | 780 (660–960) | 1.6 % |
| 5610215925634754048 (2017.8–2019.2) | 830 (730–970) | 3.5 % |
| 2216259719528247808 (2017) | 920 (740–1270) | 0.5 % |
| 2082534881979041280 | not constrained (W1 attenuated during the visit) | — |

### Image-level check

All seven brightenings were re-measured on the NEOWISE single-exposure (L1b) images, independently
of the catalogue (`src/51_wise_cutouts.py`, `src/52_wise_image_check.py`). For each star 530–1210
3′ cutouts were resampled to a common grid; fluxes were measured with a PSF-shaped weight and
divided by the summed flux of comparison stars on the same frames (for J060000, which has no
comparably bright neighbours, the frame zero points were used instead). Per-visit results are in
`data/wise_frames/`. "Reference" visits are those outside the event.

| Star | Frames | Peak visit: W1, W2 | Comparison stars, event visits (W1; W2) |
|---|---|---|---|
| J060000 | 809 | 2020.15: +3.1 ± 0.8 %, +15.9 ± 2.3 % | 2 faint stars, not constraining |
| 5415437921806122880 | 696 | 2016.4–2024.4 mean: +9.5 ± 0.4 %, +27.7 ± 1.2 % | 6 stars, −1.1…+0.3 %; −4.5…+3.1 % |
| 198430753251200128 | 532 | 2018.69: +15.7 ± 2.4 %, +47 ± 10 % | 4 stars, −1.3…+0.3 %; −3.6…+1.4 % |
| 5610215925634754048 | 663 | 2017.80: +22.7 ± 1.4 %, +56.1 ± 3.4 % | 6 stars, −2.0…+3.8 %; −5.1…+7.0 % |
| 2056352761339940608 | 806 | 2021.81: +6.5 ± 0.7 %, +16.4 ± 1.9 % | 6 stars, −1.9…+0.3 %; −1.1…+2.8 % |
| 2082534881979041280 | 1015 | 2018.38: −3.7 ± 1.5 %, +23.8 ± 2.0 % | 6 stars, −1.0…+1.5 %; −5.5…+3.0 % |
| 2216259719528247808 | 1214 | 2017.52: +5.8 ± 1.7 %, +22.2 ± 4.7 % | 3 stars, −0.5…+0.7 %; −1.9…+0.8 % |

Every catalogue-based brightening is reproduced, and in the difference images (event visits minus
reference visits) a positive point source sits at the position of the target in W2 for all seven
stars and in W1 for all except 2082… (where W1 is attenuated) and J060000 (where the W1 excess of
2–3 % is at the level of a season-dependent systematic). Bright neighbours leave only
positive–negative pairs caused by proper motion. For 5610… the image-based peak is larger than the
catalogue one. 2216… has a brighter star ≈ 10″ away and remains the weakest case.

In the animations the left panel is the W2 coadd of one visit, the middle panels are the W1 and W2
differences from the reference visits (target in the orange circle, comparison stars dashed), and
the right panel is the light curve measured from the frames. Static summaries are in
`figures/wise_*_diff.png`.

![1984 WISE](figures/wise_1984.gif)
![5610 WISE](figures/wise_5610.gif)
![2056 WISE](figures/wise_2056.gif)
![2082 WISE](figures/wise_2082.gif)
![2216 WISE](figures/wise_2216.gif)

The optical dips on ZTF r-band images (`src/53_ztf_gif.py`; best frame per 5–45 day bin, aperture
photometry on the right):

![2082 ZTF](figures/ztf_2082.gif)
![1984 ZTF](figures/ztf_1984.gif)
![2216 ZTF](figures/ztf_2216.gif)
![2056 ZTF](figures/ztf_2056.gif)

### What kind of stars are these? (13 December 2026)

Before the events, were these dust-free field dwarfs? Gaia DR3 astrophysical parameters, AllWISE
12/22 µm photometry (2010) and the Hunt & Reffert (2023) cluster catalogue give a mixed answer
(`data/seven_gaia.csv`):

| Star | Evidence | Verdict |
|---|---|---|
| J060000 | 157 pc; AllWISE W3 detected at 15σ and photospheric (W1 − W3 = −0.05) | dust-free dwarf before 2020 |
| 5415437921806122880 | tangential velocity 64 km/s, 225 pc above the plane, no cluster; K − W1 = −0.05; W3 not detected (limit W1 − W3 < 1.9); 0.5 mag above the main sequence (possible binary) | kinematically old field star; no near-infrared excess, 12 µm unconstrained |
| 2082534881979041280 | RSG 5 member (probability 1.0, ≈ 40 Myr); W3 photospheric within 2.8σ | young, without detected prior excess |
| 198430753251200128 | A_G ≈ 1.4, b = −3.7°; W3 not detected; possible Class II in Tzanidakis et al. | unclear, possibly young |
| 2216259719528247808 | tangential velocity 48 km/s; W3 detected at 5.5σ with W1 − W3 = 2.0, but a neighbour 16″ away shows a similar W3 flux (diffuse background?) | possible pre-existing 12 µm excess |
| 5610215925634754048 | W3 detected at 4.9σ with W1 − W3 = 1.6; ≈ 0.7 mag above the main sequence | **probably a young star that already had a disc in 2010** |
| 2056352761339940608 | Gaia GSP-Phot: T_eff ≈ 8800 K, A_G ≈ 2.65, M_G ≈ −0.4; W1 − W3 = 0.45 (a neighbour 12″ away shows the same) | **probably a reddened late-B/A star, not a dwarf**; a shallow fading with infrared brightening is how Be shell stars behave when the disc grows |

So the "seven stars" are not one clean class. A dimming with newly appearing warm dust around a
star with no sign of youth or earlier dust holds for J060000 (a known object) and for
Gaia DR4 5415437921806122880; 2082… is young but had no detected excess; 5610… and 2056… most
likely belong to ordinary classes (young disc-bearing star, Be shell star), and 1984… and 2216…
are undecided. The infrared measurements themselves are unaffected.

### Literature check and caveats

- Ten works citing Tzanidakis et al. 2025 were found through OpenAlex and Semantic Scholar (13
  December 2026; ADS and Google Scholar not searched); none reports infrared brightening of these
  dippers. The paper itself states that visual inspection of the unTimely W1/W2 light curves
  showed no infrared brightening or dimming at the times of the dips.
- The phenomenon as such is not new: besides ASASSN-21qj and Gaia20ehk, Forés-Toribio et al.
  (arXiv:2507.19594) describe ASASSN-24fa, whose mid-infrared excess begins when the optical light
  fades. Our stars are not in their candidate list.
- Not all of these stars are old main-sequence stars. 2082534881979041280 (= ZTF18aboksfn =
  ASASSN-V J201504.29+462719.9) is listed by Tzanidakis et al. as a member of the ≈ 40 Myr cluster
  RSG-5 and carries a tentative "RCB:" type in VSX (Shields et al. 2019), which its parallax rules
  out; 198430753251200128 is flagged there as a possible Class II young star. Circumstellar
  material in young systems is a less exotic source of both dips and warm dust than a collision.
- The 2082… detection rests on a single visit. `figures/d2216.png` shows the fourth star.
- All of this was done by an AI system and has not been checked by an astronomer.

## 6. Gaia DR4 2536139400439072384: a field M dwarf at 91 pc with deep dips and a variable infrared excess

A third sample — 9576 Gaia DR4 stars with shallower dips (0.08–0.15 mag; `src/54_allsky3_meta.py`,
`data/allsky3_meta.csv`, NEOWISE in `data/neowise_allsky3_a.parquet` and `_b.parquet`, step search in
`data/ir_steps3_meta.csv`) — gave 123 significant infrared rises among 6600 stars with enough
visits. Almost all are known young stars or reddened luminous stars in the Galactic plane. One is
not:

- **The star.** RA 15.84376, Dec −0.59280 (b = −63°); G = 15.73, BP − RP = 2.70, parallax
  11.01 ± 0.04 mas (91 pc), RUWE 1.05; Gaia GSP-Phot T_eff ≈ 3300 K. SIMBAD lists it only as a
  high-proper-motion star; it is not in VSX. It lies ≈ 0.6 mag above the main sequence.
- **Optical.** Gaia DR4: mostly constant in 2014–2018 with occasional 0.1–0.3 mag dips, then
  0.5–0.9 mag dips in early 2019. ZTF (2018–2025, 562 points): the star is more than 0.3 mag below
  its bright level in 39 % (g) and 27 % (r) of the measurements, with dips up to 2.8 mag; the
  deepest episode is in mid-2019, others in 2020.7, 2024.0 and 2025. The dips are grey
  (Δg/Δr = 1.04).
- **Infrared.** AllWISE (2010): W1 − W2 = 0.27, W1 − W3 = 1.2 (W3 detected at 7σ) — a modest
  12 µm excess. NEOWISE, measured both from the catalogue and from 456 single-exposure images:
  within ±10 % in 2014–2019.0; during the deep optical dip of 2019.5 the star is **fainter by
  38 % in W1 and 19 % in W2**; half a year later it is **brighter by 26 % (W1) and 38 % (W2)**
  and stays 15–45 % above the earlier level until 2021.9, with further changes afterwards.
- **Not an obvious young-group member.** With a free radial velocity its space motion comes no
  closer than 7 km/s to any of 15 nearby young associations tried (closest: AB Dor / Pleiades
  motion, but the star is 91 pc away at high latitude); tangential velocity 33 km/s.

An occulter that is opaque enough to dim the star by a factor of ten in the optical and by a third
at 3.4 µm, followed by two years of extra warm emission, around an M dwarf that does not belong to
a known young group: the simplest reading is an M dwarf with a long-lived, nearly edge-on disc (a
"dipper"), which would be unusual at this distance from any star-forming region. No radial velocity,
spectrum or lithium measurement exists, so youth cannot be excluded. We found no previous report of
its variability (SIMBAD, VSX; 13 December 2026).

![2536](figures/d2536.png)
![2536 ZTF](figures/ztf_2536.gif)
![2536 WISE](figures/wise_2536.gif)

A second striking event in this sample, Gaia DR4 5942679070471273216 (l = 338.6°, b = −0.7°), is
probably ordinary: W1 and W2 both rose by a factor 3.6 in mid-2019 and decayed over two years
(`figures/wise_5942_diff.png`), with only a brief +8 % optical brightening at the start. With the
extinction expected at 2.7 kpc in the plane the star is a reddened late-B/A star, and this is how a
Be-star disc outburst looks.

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
- The NEOWISE brightenings of sections 3–5 were re-measured on the single-exposure images (section 5, "Image-level check"). For J060000 the W2 excess is confirmed (+15.9 ± 2.3 % at 2020.15); its small W1 excess is not independently established.
- The 41 main-sequence candidates were inspected by eye; periods and spot activity were not modelled.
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
  `39`–`50` are the all-sky search and its infrared follow-up: they read remote parquet files page by page with
  `datafusion` (about 1 MB per star instead of a 67 MB row group).
  `54` selects the third sample; `51`–`53` are the image-level check (NEOWISE frame cutouts, difference images) and the
  WISE/ZTF animations.
  `28_ephot_local.py` reads the Gaia DR4 light curve of any source directly from the bulk files
  using the HEALPix path encoded in `source_id`.
- `data/wise_frames/` — frame lists and per-visit photometry from the NEOWISE images.
- `figures/` — the plots and animations shown above.

## Data sources

Gaia DR4 (ESA/DPAC), NOIRLab Source Catalog DR2 and DELVE DR2 (DECam), SkyMapper DR4,
Pan-STARRS1 DR2 (MAST), ZTF and NEOWISE (IRSA), ESO Science Archive, VizieR, SIMBAD, AAVSO VSX.

## Author

Yuriy Kochenin — [t.me/yourkey](https://t.me/yourkey). Analysis: Claude Fable 5.2 (Anthropic).

## Licence

Code: MIT. Text and figures: CC BY 4.0.
