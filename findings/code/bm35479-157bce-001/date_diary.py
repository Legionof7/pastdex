"""Run with Python 3, pyswisseph 2.10.3.2, numpy 2.6.0 and pyarrow 27.0.0."""
import csv
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

import numpy as np
import pyarrow.parquet as pq
import swisseph as swe

RAW = 'https://raw.githubusercontent.com/'
SITE = (44.42, 32.54, 25)  # Approximate observation point for Babylon, not a findspot
FLAGS = swe.FLG_MOSEPH
swe.set_topo(*SITE)


def fetch(path, source, digest):
    with urlopen(RAW + source, timeout=60) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f'Changed input: {source}')
    path.write_bytes(data)


def event(jd, body, mode):
    status, times = swe.rise_trans(jd, body, mode, SITE, 1010, 20, FLAGS)
    if status != 0:
        raise ValueError((jd, body, mode))
    return times[0]


def position(t, body):
    if isinstance(body, str):
        return np.array(swe.fixstar2_ut(',' + body, t, FLAGS)[0][:2])
    return np.array(swe.calc_ut(t, body, FLAGS | swe.FLG_TOPOCTR)[0][:2])


def wrap(angle):
    return (angle + 180) % 360 - 180


def offset(d, night, body, hours=1):
    # Negative hours mean before sunrise at the end of this Babylonian night.
    start = d + night - 1
    if hours < 0:
        t = event(start + .45, swe.SUN, swe.CALC_RISE)
    else:
        t = event(start, swe.SUN, swe.CALC_SET)
    t += hours / 24
    return wrap(position(t, swe.MOON) - position(t, body))


def target(d, h=1):
    return [offset(d, 4, 'alVir', h)[0], offset(d, 6, 'be-1Sco', h)[0],
            offset(d, 13, swe.SATURN, h)[0], *offset(d, 19, 'etTau', -h)]


def control(d):
    # Oracc X301242 obverse 8', 9', 13'. No year or month input.
    return [offset(d, 8, 'etPsc')[0], offset(d, 8, swe.SATURN)[0],
            offset(d, 11, 'alTau')[0], offset(d, 12, 'beTau')[1],
            offset(d, 20, 'alVir', -1)[0]]


def rms(delta):
    return np.sqrt(np.mean(wrap(delta)**2, axis=1))


def date(d):
    year, month, day, _ = swe.revjul(d, swe.JUL_CAL)
    return f'{year}-{month:02}-{day:02}'


def run(months):
    # Calendar lists the daylight date. Start at noon UT on the previous day.
    starts = np.array([swe.julday(r['julian_year_astro'], r['julian_month'],
                                r['julian_day'], 12, swe.JUL_CAL) - 1 for r in months])
    days = (starts[:, None] + [-1, 0, 1]).ravel()
    cubits = np.array([3, -2, -1.5, -1.5, -2.5])
    values = np.array([target(d) for d in days])
    delta = values - 2.2 * cubits
    scores = rms(delta)
    best = scores.argmin()
    d = days[best]
    print(len(starts), 'months;', len(days), 'evenings; astronomical years, Julian')
    for i in scores.argsort()[:5]:
        print(date(days[i]), round(float(scores[i]), 4), values[i].round(3))
    print('Calendar:', months[best // 3], months[best // 3 + 1])
    print('Opening lag and night 13 rise lead (minutes):',
          (event(d, 1, swe.CALC_SET) - event(d, 0, swe.CALC_SET)) * 1440,
          (event(d+12, 0, swe.CALC_SET) - event(d+12, 1, swe.CALC_RISE)) * 1440)
    for n, obj in [(6, 'be-1Sco'), (21, 'beTau'), (24, 'beGem'),
                   (25, swe.VENUS), (26, swe.VENUS), (27, swe.VENUS)]:
        print(n, obj, offset(d, n, obj, 1 if n == 6 else -1).round(3))
    # Chart shows the best month in each Babylonian year in a fixed display window.
    with open('years.csv', 'w', newline='') as out:
        writer = csv.writer(out, lineterminator='\n')
        writer.writerow(['bce', 'error'])
        years = np.repeat([1-r['bab_year_astro'] for r in months], 3)
        for year in range(135, 196):
            writer.writerow([year, f'{scores[years == year].min():.2f}'])
    for cols in ([0, 1, 2], [0, 1, 2, 4]):
        reduced = rms(delta[:, cols])
        print('Subset', cols, date(days[reduced.argmin()]), reduced.min())
    false = []
    for rotation in range(10, 360, 10):
        shifted = delta.copy()
        shifted[:, 2] -= rotation
        false.append(rms(shifted).min())
        if false[-1] <= scores[best]:
            print('False match', rotation, date(days[rms(shifted).argmin()]))
    print('Rotations as good or better:', sum(x <= scores[best] for x in false),
          'of', len(false), 'best false RMS:', min(false))
    known = rms(np.array([control(t) for t in days]) - 2.2*np.array([-3.5, 2.5, .5, -1.5, 3]))
    for i in known.argsort()[:3]:
        print('Control', date(days[i]), known[i], months[i//3]['month_index'])
    # Second test after the first missed. X300900 o37',38',41',42',43'.
    second = np.array([[*offset(t, 10, 'alTau'), offset(t, 10, swe.SATURN)[0],
                        *offset(t, 12, 'gaGem'), offset(t, 16, 'thLeo', -1)[1],
                        offset(t, 19, 'alVir', -1)[1], offset(t, 23, 'alSco', -1)[1]]
                       for t in days])
    test = rms(second - 2.2*np.array([.5, 1, -1, 1, 2, -7, -.5, 2]))
    for i in test.argsort()[:3]:
        print('Second control', date(days[i]), test[i], months[i//3]['month_index'])
    for h in (.5, 1, 1.5, 2):
        positions = values if h == 1 else np.array([target(t, h) for t in days])
        for unit in (2, 2.2, 2.5):
            errors = rms(positions - unit*cubits)
            print('Hours, cubit, best, RMS:', h, unit, date(days[errors.argmin()]), errors.min())


with TemporaryDirectory() as folder:
    root = Path(folder)
    fetch(root/'sefstars.txt', 'aloistr/swisseph/7311318f62f59e7b91d2021415d80cbcd86579e0/ephe/sefstars.txt',
          'a9e3fbc1ac121f36458e2829848b41913d5d13b90c2b8c905bfb3811cea55599')
    fetch(root/'calendar', 'tingyuansen/Babylonian_Dating/8e06f1d744fbe00490ba3b041f42ef169fbe564a/data/physical/calendar.parquet',
          '43c0df8e49e07188c6cb3f47c3129c9c14d56c10ab630a1c6c6e8cba9f503fe7')
    swe.set_ephe_path(folder)
    run(pq.read_table(root/'calendar').to_pylist())
