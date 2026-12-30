# Dating one month on BM 35479 + 35573

## Check the object first

[CDLI P364861](https://cdli.earth/artifacts/364861) assigns the joined tablet to Babylon and the Hellenistic period, 323–63 BCE. Pinches, Strassmaier and Sachs published the pieces in *Late Babylonian Astronomical and Related Texts* (1955), nos. 730 and 748. The [electronic Babylonian Library record](https://www.ebl.lmu.de/fragmentarium/BM.35479) credits the join to Hermann Hunger in 1986. The proposed date concerns the monthly section after the single ruling on the reverse. It does not date the manufacture of the tablet, identify a military campaign or propose a new join.

See Hunger, [ADART IV](https://doi.org/10.1553/978OEAW90325), pp. 230–232, via eBL, and van der Spek, Finkel, Pirngruber and Stevens, [Babylonian Chronographic Texts from the Hellenistic Period](https://www.sbl-site.org/wp-content/uploads/2026/06/9781628375879_txt.pdf) (2025), pp. 915–917. The latter compares prices in 188, 170/169 and 141/140 BCE. Those are historical comparisons, not previously established dates for the tablet. See p. 493 for the proposed parallel month.

## What enters the calculation

Open the [British Museum photograph via eBL](https://www.ebl.lmu.de/api/fragments/BM.35479/photo) and [annotation file](https://www.ebl.lmu.de/api/fragments/BM.35479/annotations). The path column is the first index in `data.path`. The excerpts follow eBL's transliteration, with square brackets for restorations or losses and # for damage. The English column paraphrases the edition. Neither the annotation nor the translation is an independent reading of the clay.

| Reverse / photo path | Short excerpt | Moon relative to target | Model in degrees |
|---|---|---|---|
| 7′ / 43 | sin ar₂ SA₄ ša₂ ABSIN 3 K[UŠ₃ ...] | Night 4: 3 cubits east of Spica | 7.34 east |
| 8′ / 45 | sin ina IGI MUL₂ e š[a₂ SA]G GIR₂.TAB 2 KUŠ₃# | Night 6: 2 west of β Scorpii | 3.44 west |
| 10′ / 49 | sin ina IGI GENNA 1 ½ K[UŠ₃ ...] | Night 13: 1½ west of Saturn | 3.04 west |
| 12′ / 53 | sin ina IGI MUL₂.MUL₂ 1# ½# KUŠ₃ sin 2 ½ KUŠ₃ ana ULU₃ SIG | Night 19: 1½ west and 2½ south of the Pleiades, represented by η Tauri | 3.32 west, 6.32 south |

The observation site is an approximate city reference, not a findspot. Swiss Ephemeris uses the Moshier model, built-in Earth rotation correction, topocentric Moon and planets, and fixed stars with proper motion. The score is the square root of the mean of five squared angular discrepancies. We approximate behind/front by east/west in ecliptic longitude and high/low by latitude. Two measurements come from one night. Giving each component equal weight is a modeling choice. There is no fitted statistical error distribution.

The initial search screened by season and included a tentative night for Pollux. A later search removed both assumptions. This submission reruns the five-component test on **all** tabulated month starts plus their neighbors, without a season or proximity filter. It does not use a price, a ruler, the parallel diary or a proposed year to choose a winner. These are retrospective checks, not a preregistered experiment. A calendar is itself an astronomical reconstruction.

## Independent of the score

* Reverse 6′: damaged 10 time-degrees from sunset to moonset (about 40 minutes), versus 51 calculated. Reverse 10′: `GE₆ 13 8 ME muš` separates the night number from the interval. The eBL English has 13° where the annotated reading has 8°, or 32 minutes, versus 27.5 calculated. The photo check focused on this discrepancy. A specialist should check the numerals on both records.
* [Diary −156A](https://oracc.museum.upenn.edu/adsd/adart3/X301561/html) r7′ preserves the same night and interval. Compare r11′ with the target r13′: one cubit at β Tauri, 2½ south, followed by north wind on night 22. The dated text r21′ preserves the end of year [1]55 and King Demetrius. The two tablets may draw on the same ancient notes.
* Counterevidence: −156A r5′ restores “behind” where the target has “in front.” The parallel also puts the Moon a cubit north of β Scorpii, whereas the model gives almost zero latitude difference. The prior month's Jupiter visibility is restored differently. The parallel r16′ preserves 2 kur for the next commodity but does not confirm the full fruit price. Do not equate the Tigris notices across different months.
* Reverse 15′ puts the Moon four cubits above Venus. Of nights 25–27, only night 26 gives close horizontal alignment. The calculated vertical separation is 9.19°. The day is inferred, so this is a consistency check only.

## Reproduction

The baseline uses 2.2 degrees per cubit and one hour after sunset or before sunrise. The sensitivity grid combines 2, 2.2 and 2.5 degrees per cubit with half an hour, one hour, 90 minutes and two hours. These are alternative assumptions, not independent trials or confidence intervals.

In a fresh Python environment install `pyswisseph==2.10.3.2 numpy==2.6.0 pyarrow==27.0.0`. Run `python3 findings/code/bm35479-157bce-001/date_diary.py` from the repository root. It downloads a star catalogue and [calendar table](https://github.com/tingyuansen/Babylonian_Dating/tree/8e06f1d744fbe00490ba3b041f42ef169fbe564a/data/physical) pinned by revision and SHA-256. Output dates are Julian opening evenings in astronomical numbering (−156 means 157 BCE). The calendar gives the following daylight date. `years.csv` in the working directory should match the attached file. Each point is the smallest error for any tested start in the Babylonian year beginning that spring. The 195–135 BCE display window includes the price comparisons. The search extends well beyond it.

Rotation controls move Saturn east in ten-degree steps, repeating the entire calendar ranking. A 230° shift gives 0.54° on 17 August CE 30, better than the real sky but outside the catalogued period. The shifts are correlated and do not give a false-positive probability. The fixed-date checks use the same score, without supplying the known dates:

* [−124B](https://oracc.museum.upenn.edu/adsd/adart3/X301242/html), obverse 8′, 9′, 13′: night 8 η Piscium and Saturn, restored night 11 Aldebaran, night 12 β Tauri latitude, night 20 Spica. This fails: 213 BCE instead of December 125 BCE (2025 edition, p. 687). The minimum error is 5.27°. Do not silently move the observations to other nights.
* After the miss, a second test uses [−90](https://oracc.museum.upenn.edu/adsd/adart3/X300900/html), obverse 37′–38′ and 41′–43′: nights 10, 12, 16, 19 and 23. It has eight components rather than five. Compare with Month X beginning at sunset 21 December 91 BCE (2025 edition, p. 800). These two selected tests cannot establish population accuracy.

## Priority limits

The [2026 computational study](https://arxiv.org/abs/2610.34297) has no separate row for these two numbers in its [undated results](https://github.com/tingyuansen/Babylonian_Dating/blob/8e06f1d744fbe00490ba3b041f42ef169fbe564a/data/results/adart_iv_dates.parquet). The neighboring BM 35478 entry covers pp. 230–232 and ties all years. It may absorb material from the joined tablet. This is not evidence that nobody has dated the section. Searches included both BM numbers, Sp. II 1071 and III 81, LBAT 730 and 748, and P364861. Unindexed print scholarship, the museum files and unpublished identifications remain open.
