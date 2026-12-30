---
id: bm36923-antares-001
name: "BM 36923"
short_description: "A possible Antares sighting on an Alexander diary cannot fit the last watch of Gaugamela’s month"
claim: "If BM 36923 obverse 5′ records a direct last-watch observation of Antares, it cannot date to Month VI of 331 BCE. In this candidate test at Babylon the highest sample across 30 watches was 29.34° below the horizon."
claim_type: null-result
kind: null-result
topic: power
subjects: [Babylonian, Cuneiform, Tablets (information artifacts)]
categories: [astronomical-dating, text-analysis]
status: candidate
vouched_by: null
location: none
location_reason: "A published museum tablet. Babylon is the assumed observing city. No new site or battlefield location is proposed."
provenance: documented
provenance_note: "British Museum, London, registration 1880,0617.664 (17 June 1880). The electronic Babylonian Library lists the Babylon collection. CDLI leaves provenience blank. The precise findspot and earlier custody are unknown here."
human_remains: false
exposes_living_people: false
tested_on: "One dated comparison, Diary −322D obverse 16, passed the horizon test. No new sign reading or blind date recovery claimed."
discoverer: "JZ (@Legionof7)"
discovered_date: "2026-12-30"
viewer: data-plot
coords: {lat_deg: null, lon_deg: null, uncertainty_m: null}
observed_dates: ["2026-12-30"]
identifiers: ["British Museum BM 36923", "1880,0617.664", "80-6-17,664", "CDLI P556976", "ADART 4 p. 323"]
reproduce:
  command: python3 findings/code/bm36923-antares-001/visibility.py
  files:
    - path: findings/code/bm36923-antares-001/watches.csv
      label: The numbers in the chart
    - path: findings/code/bm36923-antares-001/visibility.py
      label: "Calculate each watch, setting, rising and control"
  data_inputs: "Python 3.13 with pyswisseph==2.10.3.2 numpy==2.6.0 pyerfa==2.0.1.5. The script verifies the downloaded Swiss Ephemeris star catalogue and writes watches.csv. Month boundaries from Diary −330 in van der Spek et al. (2025)."
credit:
  observed_by: "Babylonian scribes. Hermann Hunger edited the astronomical text. R. J. van der Spek, Irving L. Finkel, Reinhard Pirngruber and Kathryn Stevens discussed Gaugamela in 2025."
  measured_by: "JZ with Amp using Swiss Ephemeris and ERFA."
  found_by: "JZ (@Legionof7) with Amp. No specialist has checked this new test or independently confirmed the damaged signs for it."
data:
  source: "eBL BM.36923, CDLI P556976, Oracc ADART I X103224, van der Spek et al. (2025), Diary −330 and pp. 931–932."
  release: "Consulted 30 December 2026. Catalogue revision and checksum in visibility.py."
  license: "Original prose and chart data CC BY 4.0, script MIT. External editions and photographs retain their own rights. Swiss Ephemeris has separate AGPL or professional terms."
  usage_rules: "Short attributed excerpts only. No museum images, external datasets or software dependencies redistributed."
known_check:
  date: "2026-12-30"
  sources:
    - "Pastdex, eBL, CDLI, Oracc ADART I, van der Spek et al. (2025), OpenAlex search for BM 36923 with Antares"
    - "English, German and Italian web searches using BM 36923, P556976, 80-6-17,664, ADART 4, Alexander, Gaugamela and Antares"
  result: "The star reading and historical parallel are published. I found no prior report of this specific visibility test. The museum catalogue blocked direct access. Print-only work and unindexed commentary could change the priority assessment."
reported_to: "not yet"
community_contact: null
viewer_data:
  plot:
    made_from: {"file": "findings/code/bm36923-antares-001/watches.csv", "x": "night", "y": ["highest_deg"], "line": ["horizon_deg"]}
    mode: "scatter"
    x_label: "Night of Month VI"
    y_label: "Height above horizon (degrees)"
    series:
      - label: "Highest Antares sample"
        style: points
        points:
          [[1, -57.71], [2, -56.77], [3, -55.83], [4, -54.87], [5, -53.92], [6, -52.96], [7, -52], [8, -51.03],
           [9, -50.06], [10, -49.09], [11, -48.12], [12, -47.14], [13, -46.16], [14, -45.18], [15, -44.2], [16, -43.22],
           [17, -42.23], [18, -41.24], [19, -40.26], [20, -39.27], [21, -38.28], [22, -37.29], [23, -36.3], [24, -35.3],
           [25, -34.31], [26, -33.32], [27, -32.32], [28, -31.33], [29, -30.34], [30, -29.34]]
      - label: "Horizon"
        style: line
        points:
          [[1, 0], [30, 0]]
---

## Plain-language summary

One side of a broken Babylonian diary names King Alexander and mentions a flight. The other may record a sighting of the star Antares late at night. If the scribe saw that star at the stated time, the observation belongs outside the month when Alexander defeated Darius III at Gaugamela. The two sides could cover different months.

## Introduction

In [Babylonian Chronographic Texts from the Hellenistic Period](https://www.sbl-site.org/wp-content/uploads/2026/06/9781628375879_txt.pdf), pp. 931–932, van der Spek and colleagues compare reverse lines 2′–4′ with Diary −330, lines 14′–18′. They translate part of line 3′ as “they fled” and explicitly allow another episode. The subject is lost. Could the astronomical entry fit the proposed battle month too?

## Methods

On the [British Museum photograph via eBL](https://www.ebl.lmu.de/api/fragments/BM.36923/photo), damage prevents me from independently confirming the star. [Hunger’s text](https://www.ebl.lmu.de/fragmentarium/BM.36923), obverse 5′, reads `[… ina ZAL]AG₂ sin ar₂? SI₄# […]`: approximately, in the last part of the night, the Moon was behind(?) Antares. Brackets mark restoration, `?` doubt and `#` damage. The test requires only the time and star.

I used Diary −330’s Month VI, 8 September–7 October 331 BCE (Julian), starting each night at the preceding sunset. At Babylon, I sampled the star’s geometric height at 61 evenly spaced times across the final third of each night, including sunrise. I also calculated when it set and next rose.

## Results

Antares reached the horizon in none of the 30 watches. It set over five hours before each watch began and rose over two hours after sunrise. The highest sample was −29.34°. A second calculation with ERFA agreed within 0.11° using the same times and site.

Further checks widened the watch to half the night or added a night at each end of the month. Even then the star stayed more than 28° below the horizon. For comparison, [Diary −322D](https://oracc.museum.upenn.edu/adsd/adart1/X103224/html), obverse 16, places the Moon behind Antares on night 24 of Month IX. The time phrase there is restored. One hour before sunrise on 31 December 323 BCE, Antares stood 32.92° above the horizon.

## Discussion

The result rules out a direct sighting under those assumptions. A different reading, a calculated entry or a copying error could explain the discrepancy. Diaries can span several months. Nothing preserved securely links the two faces to one month, so this test neither identifies the people who fled nor changes the date of Gaugamela.
