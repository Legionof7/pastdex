"""Test BM 36923 obverse 5′. Write watches.csv next to this script."""
import csv
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

import erfa
import numpy as np
import swisseph as swe

SITE = (44.42, 32.54, 25)  # Babylon: east longitude, latitude, metres
FLAGS = swe.FLG_MOSEPH
STAR = ',alSco'
URL = ('https://raw.githubusercontent.com/aloistr/swisseph/'
       '7311318f62f59e7b91d2021415d80cbcd86579e0/ephe/sefstars.txt')


def event(noon, body, mode):
    status, times = swe.rise_trans(noon, body, mode, SITE, 1010, 20, FLAGS)
    assert status == 0
    return times[0]


def altitude(t):
    position = swe.fixstar2_ut(STAR, t, FLAGS)[0][:3]
    return swe.azalt(t, swe.ECL2HOR, SITE, 1010, 20, position)[1]


def cross_check(times):
    # Same site and UT samples, independent mean-place calculation. Fixed
    # ICRS catalogue position, ignoring proper motion, aberration and nutation.
    star = erfa.s2c(*np.radians([247.3519154, -26.4320026]))
    dt = swe.deltat_ex(float(times[0]), FLAGS)
    ra, dec = erfa.c2s(erfa.pmat06(times, dt) @ star)
    angle = erfa.gmst06(times, 0, times, dt) + np.radians(SITE[0]) - ra
    return np.degrees(erfa.hd2ae(angle, dec, np.radians(SITE[1]))[1])


def run():
    # Diary −330, Month VI: 8 September through 7 October, Julian.
    # Each night starts the evening before its daylight date. Year 0 = 1 BCE.
    first = swe.julday(-330, 9, 8, 12, swe.JUL_CAL)
    last = swe.julday(-330, 10, 7, 12, swe.JUL_CAL)
    rows, errors, gaps, expanded, padded = [], [], [], [], []
    for i in range(int(last - first) + 3):
        noon = first + i - 2
        sunset = event(noon, swe.SUN, swe.CALC_SET)
        dawn = event(noon + 0.45, swe.SUN, swe.CALC_RISE)
        start = dawn - (dawn - sunset) / 3
        times = np.linspace(start, dawn, 61)
        heights = np.array([altitude(t) for t in times])
        padded.append(max(heights))
        if not first <= noon + 1 <= last:
            continue
        setting = event(noon, STAR, swe.CALC_SET)
        rising = event(setting, STAR, swe.CALC_RISE)
        assert noon < setting < rising < noon + 1.5
        gaps.append(24 * (start - setting))
        errors.append(max(abs(heights - cross_check(times))))
        expanded.extend(altitude(t) for t in np.linspace((sunset + dawn) / 2, dawn, 91))
        rows.append((i, round(max(heights), 2), 0, round(gaps[-1], 2),
                     round(24 * (rising - dawn), 2)))
    print('Nights, highest sample, nights reaching horizon:', len(rows),
          max(r[1] for r in rows), sum(r[1] >= 0 for r in rows))
    print('Minimum hours set before watch, rise after sunrise:', min(gaps), min(r[4] for r in rows))
    print('Max discrepancy, wider watch max, padded month max:', max(errors), max(expanded), max(padded))
    # Diary −322D, obverse 16, night 24 of IX: a positive control.
    morning = swe.julday(-322, 12, 31, 12, swe.JUL_CAL)
    t = event(morning - 0.55, swe.SUN, swe.CALC_RISE) - 1 / 24
    print('Control altitude one hour before sunrise:', altitude(t))
    with Path(__file__).with_name('watches.csv').open('w', newline='') as out:
        writer = csv.writer(out, lineterminator='\n')
        writer.writerow(['night', 'highest_deg', 'horizon_deg', 'set_before_watch_h', 'rise_after_sunrise_h'])
        writer.writerows(rows)


if __name__ == '__main__':
    with TemporaryDirectory() as folder:
        with urlopen(URL, timeout=30) as response:
            data = response.read()
        if hashlib.sha256(data).hexdigest() != 'a9e3fbc1ac121f36458e2829848b41913d5d13b90c2b8c905bfb3811cea55599':
            raise ValueError('Unexpected star catalogue')
        Path(folder, 'sefstars.txt').write_bytes(data)
        swe.set_ephe_path(folder)
        run()
