#!/usr/bin/env python3
"""
Rebuild scripts/subject_terms.json from the Getty Art & Architecture Thesaurus (AAT).

  python3 scripts/build_subject_terms.py

Then copy the new file to lib/subjectTerms.json in pastdex-web. It downloads the terms from Getty, which takes
about a minute. The AAT is (c) J. Paul Getty Trust, ODC-By 1.0.
"""
from __future__ import annotations

import collections
import csv
import datetime
import io
import json
import pathlib
import re
import ssl
import sys
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

OUT = pathlib.Path(__file__).resolve().with_name("subject_terms.json")
SPARQL = "https://data.getty.edu/vocab/sparql"
AAT = "http://vocab.getty.edu/aat/"

# The parts of the AAT that fit Pastdex. Everything below each one is included.
BRANCHES = {
    "300015646": "styles, periods and cultures",
    "300026029": "information forms, such as scripts, inscriptions and manuscripts",
    "300400520": "literary and performing arts works",
    "300179869": "visual works",
    "300037221": "exchange media, such as coins",
    "300411913": "languages and writing systems",
    "300263371": "language-related concepts",
    "300055980": "religions and religious concepts",
    "300054135": "disciplines",
    "300069084": "events",
    "300185712": "object genres",
    "300010358": "materials",
    "300045611": "containers",
    "300036743": "weapons",
    "300209261": "costume and jewelry",
    "300207851": "measuring devices",
    "300041619": "sound devices",
    "300028877": "seals",
    "300122283": "scientific instruments",
    "300404590": "writing equipment",
    "300037592": "lamps",
}

PREFIXES = """PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX crm: <http://www.cidoc-crm.org/cidoc-crm/>
"""
QUERIES = {
    "broader": "SELECT DISTINCT ?s ?o WHERE { ?s skos:broader ?o . %s }",
    "label": "SELECT DISTINCT ?s ?o WHERE { ?s skos:broader ?b . %s GRAPH ?s { ?s rdfs:label ?o } }",
    "alt": 'SELECT DISTINCT ?s ?o WHERE { ?s skos:broader ?b . %s ?s crm:P1_is_identified_by ?t . '
           'FILTER(STRENDS(STR(?t),"-en")) ?t crm:P190_has_symbolic_content ?o }',
}


def fetch(job: tuple[str, int]) -> tuple[str, list[tuple[str, str]]]:
    """One tenth of the terms, chosen by the last digit of the ID."""
    kind, digit = job
    part = f'FILTER(STRSTARTS(STR(?s),"{AAT}3") && STRENDS(STR(?s),"{digit}"))'
    url = SPARQL + "?" + urllib.parse.urlencode({"query": PREFIXES + QUERIES[kind] % part})
    req = urllib.request.Request(url, headers={"Accept": "text/csv", "User-Agent": "subject-terms-builder"})
    try:
        import certifi
        context = ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        context = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=120, context=context) as res:
        rows = list(csv.reader(io.StringIO(res.read().decode("utf-8"))))[1:]
    return kind, [(s.removeprefix(AAT), o.removeprefix(AAT)) for s, o in rows]


def is_heading(name: str) -> bool:
    """Getty's organizing headings, such as `<scripts by form>`, which are not meant to be used as terms."""
    return name.startswith("<") or "(hierarchy name" in name or "alphabetical list" in name


def main() -> int:
    data: dict[str, dict[str, set[str]]] = {kind: collections.defaultdict(set) for kind in QUERIES}
    with ThreadPoolExecutor(4) as pool:
        for kind, rows in pool.map(fetch, [(kind, d) for kind in QUERIES for d in range(10)]):
            for s, o in rows:
                data[kind][s].add(o)
    broader, labels, alts = data["broader"], data["label"], data["alt"]

    # A term comes with and without its qualifier, such as "Akkadian" and "Akkadian (language)". Keep the full one.
    names = {i: max(sorted(found), key=len) for i, found in labels.items()}
    children = collections.defaultdict(set)
    for s, parents in broader.items():
        for p in parents:
            children[p].add(s)
    keep: set[str] = set()
    empty = []
    for root in BRANCHES:
        found, todo = {root}, [root]
        while todo:
            for c in children[todo.pop()] - found:
                found.add(c)
                todo.append(c)
        if len(found) < 5:
            empty.append(root)
        keep |= found
    keep = {i for i in keep if i in names and not is_heading(names[i])}

    merged: dict[str, str] = {}

    def parents_of(i: str) -> list[str]:
        """The nearest broader terms that are kept, skipping over headings."""
        out: set[str] = set()
        seen, todo = {i}, [i]
        while todo:
            for p in broader.get(todo.pop(), set()) - seen:
                seen.add(p)
                p = merged.get(p, p)
                if p in keep:
                    out.add(p)
                else:
                    todo.append(p)
        return sorted(out)

    # Getty lists a few terms twice, with the same name and the same broader term. Keep the older one.
    first: dict[tuple, str] = {}
    twins = {i: first.setdefault((names[i].casefold(), tuple(parents_of(i))), i) for i in sorted(keep)}
    merged.update({i: one for i, one in twins.items() if one != i})
    keep -= set(merged)

    shown = {i: names[i][0].upper() + names[i][1:] for i in keep}
    count = collections.Counter(n.casefold() for n in shown.values())
    # A few names are used twice. Those get their broader term added.
    for i in keep:
        if count[shown[i].casefold()] > 1:
            above = parents_of(i)
            shown[i] = f"{shown[i]} [{shown[above[0]]}]" if above else f"{shown[i]} [{i}]"
    # Any that still match get their Getty ID.
    count = collections.Counter(n.casefold() for n in shown.values())
    shown = {i: f"{n} [{i}]" if count[n.casefold()] > 1 else n for i, n in shown.items()}
    clash = [n for n, c in collections.Counter(n.casefold() for n in shown.values()).items() if c > 1]

    terms: dict[str, list] = {}
    for i in sorted(keep):
        plain = re.sub(r" \([^)]*\)$", "", shown[i]).casefold()
        # Leave out inverted forms such as "seals, cylinder".
        other = sorted({a for a in alts.get(i, set()) if "," not in a and a.casefold() not in (shown[i].casefold(), plain)})
        terms[i] = [shown[i], parents_of(i), *([other] if other else [])]
    if len(terms) < 15000 or empty or clash:
        print(f"Refusing to write: {len(terms)} terms, empty branches {empty}, repeated names {clash[:5]}", file=sys.stderr)
        return 1
    lines = ",\n".join(f"{json.dumps(k)}:{json.dumps(terms[k], ensure_ascii=False, separators=(',', ':'))}" for k in terms)
    meta = {
        "title": "Art & Architecture Thesaurus (AAT), selected English terms",
        "source": "https://www.getty.edu/research/tools/vocabularies/aat/",
        "license": "ODC-By 1.0, https://opendatacommons.org/licenses/by/1-0/",
        "credit": "This contains information from the Art & Architecture Thesaurus (AAT) which is made available "
                  "under the ODC Attribution License.",
        "changes": "Selected branches, with English names and broader terms only. Organizing headings are left out.",
        "retrieved": datetime.date.today().isoformat(),
    }
    OUT.write_text(json.dumps(meta, indent=1, ensure_ascii=False)[:-2] + ',\n "terms": {\n' + lines + "\n}}\n", encoding="utf-8")
    json.loads(OUT.read_text(encoding="utf-8"))
    print(f"{len(terms)} terms")
    return 0


if __name__ == "__main__":
    sys.exit(main())
