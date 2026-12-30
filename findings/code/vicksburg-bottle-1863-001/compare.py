"""Compare published English correspondence, not handwriting or authorship.

Python 3, standard library. Optional argument: directory containing ITEM.txt
OCR files. Without it, download to a temporary directory. The manifest pins
the Internet Archive files; a changed file needs review before counting.
"""
import hashlib
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from urllib.request import urlopen


def compare(folder):
    totals = {}
    for line in Path(__file__).with_name('sources.txt').read_text().splitlines():
        digest, filename = line.split()
        path = folder / filename
        item = path.stem
        if not path.exists():
            url = f'https://archive.org/download/{item}/{item}_djvu.txt'
            with urlopen(url, timeout=90) as response:
                path.write_bytes(response.read())
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError(f'Unexpected OCR version: {item}')
        words = raw.decode('utf-8').lower().split()
        positions = [i for i, word in enumerate(words) if word.strip('.,;:') == 'caps']
        if item in ('warofrebellion012302rootrich', 'warofrebellion012502rootrich'):
            group = 'additional controls'
        elif item.startswith('warofrebellion'):
            group = 'initial search'
        else:
            group = 'known reprints'
        counts = totals.setdefault(group, [0, 0, 0, 0, 0, 0, 0])
        counts[0] += 1
        counts[1] += len(words)
        counts[2] += len(positions)
        print(item, len(words), 'tokens;', len(positions), 'caps')
        for col, radius in enumerate((65, 130, 260, 520), 3):
            for i in positions:
                context = ' '.join(words[max(0, i-radius):i+radius+1])
                if ('this side' in context and 'same point' in context
                        and ('demonstration' in context or 'diversion' in context)):
                    counts[col] += 1
                    if radius == 130:
                        print('  Zero-based token', i, context)
    print('Group: files, tokens, caps, hits at +/- 65, 130, 260, 520 tokens')
    for name, values in totals.items():
        print(name, *values)


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        compare(Path(sys.argv[1] if len(sys.argv) > 1 else tmp))
