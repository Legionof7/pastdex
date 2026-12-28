<img src="assets/pastdex.svg" alt="Pastdex logo" width="80" height="80">

# pastdex

An open, PR-first ledger for findings about the human past, such as readings of ancient scripts, joins between broken tablets, lost texts, word origins, archaeological sites and corrected historical records. It uses the same format as its sister projects, [Earthdex](https://github.com/WoshuaJolk/earthdex) for the Earth and [Skydex](https://github.com/macrogrants/skydex) for the sky, and it was split from Earthdex in December 2026.

Each finding is one Markdown file at `findings/<id>.md`, with optional images, code and follow-ups beside it.

## Locations

Every finding sets `location:` to one of three values.

- **`none`**: the find is not about a place, or its object is already in a known collection. Examples are a decipherment, a word origin, a join between two museum tablets and a corrected date. Every topic except `archaeology` can use it.
- **`withheld`**: the entry gives only a country or broad region. The finder keeps the exact location and gives it to the heritage authority or a relevant expert. Pastdex never receives or stores it.
- **`public`**: exact coordinates are part of the entry. Use it only if an official or scholarly source already publishes the exact spot.

`withheld` is required for unrecorded sites and objects, burials, rock art, caves, wrecks and hoards. Use it whenever you are unsure.

Objects that are for sale, or that may have been looted, do not belong here. [report-past-discovery.md](report-past-discovery.md) says how to check where an object came from.

**Everything in a pull request is public straight away, including its earlier commits.** Remove coordinates before you commit, not after. If you push one by mistake, tell a maintainer, because deleting it in a later commit leaves it in the history.

The checker looks for coordinates, grid references, map links, scene IDs and image metadata. Nobody reviews a finding before it is merged, and the checker cannot recognise a place name. Keeping those out is up to you.

Withheld findings cannot carry pictures, data tables or precise charts, because these can be matched to open data even when cropped or blurred. [scripts/protect.py](scripts/protect.py) makes the safe versions: an illustration drawn by the site, a coarse chart, and a fingerprint of the files you keep private.

## Topics, UNESCO terms and methods

| Field | Says | Values |
|---|---|---|
| `topic:` | What the claim is about | One of the six in [scripts/topics.json](scripts/topics.json) |
| `unesco:` | Official subject terms | 1 to 5 names from the [UNESCO Thesaurus](https://vocabularies.unesco.org/thesaurus), listed in [scripts/unesco_terms.json](scripts/unesco_terms.json) |
| `categories:` | How it was found | 1 to 3 methods from [scripts/categories.json](scripts/categories.json), main one first |
| `kind:` | Exactly what it is | Your own words |

The topics are:

| Topic | Covers |
|---|---|
| `scripts` | Undeciphered writing, sign values, and how writing systems work. |
| `texts` | Inscriptions, tablets, papyri, manuscripts, and lost works. |
| `languages` | Word origins, lost languages, and how languages are related. |
| `archaeology` | Settlements, tombs, earthworks, rock art, and wrecks. |
| `objects` | Tools, art, coins, and what they are made of. |
| `history` | Past events, dates, people, lost places, and corrected records. |

Choose the topic by what the claim is about, not the evidence used:

- How a writing system works is `scripts`. What one inscription or manuscript says is `texts`.
- A site or wreck is `archaeology`. A thing that people made is `objects`, unless the claim is about the text on it.
- Landforms, fossils, wildlife and change to the land belong on [Earthdex](https://earthdex.org).

The thesaurus has no term for some things, such as shipwrecks. Use the closest one and put the exact type in `kind:`.

## Adding a finding

1. Read [report-past-discovery.md](report-past-discovery.md).
2. Turn on the pre-commit check, once per clone:
   ```bash
   python3 -m pip install pyyaml certifi
   git config core.hooksPath .githooks
   ```
3. Copy [findings/_template.md](findings/_template.md) to `findings/<your-id>.md` and fill it in.
4. Run the checker, then open a pull request:
   ```bash
   python3 scripts/check_finding.py --offline findings/<your-id>.md   # file, location and duplicate checks
   python3 scripts/check_finding.py findings/<your-id>.md             # also looks for known places and published papers
   ```

For public locations, the second command sends the coordinates to Wikidata, Wikipedia and OpenStreetMap. For public finds and finds that are not about a place, it sends the first two `identifiers` to OpenAlex to look for published papers. Nothing about a withheld finding is sent anywhere.

## Maintainer setup

- Repository variable `PASTDEX_SITE_URL` and secret `PASTDEX_REVALIDATE_SECRET` turn on preview links and site refreshes. Both are optional.
- The auto-merge workflow merges passing PRs, including from first-time contributors and for withheld locations. The checker blocks coordinates in withheld findings.
- GitHub holds workflows from people who are new to GitHub. The `check-unchecked-prs` workflow checks those PRs from `main`, so they need no approval. Accounts under 7 days old can auto-merge 3 new findings a day.
- Run the tests with `python3 -m unittest discover tests` (Python 3.11 or later).

## License

- **Findings, follow-ups, data tables and figures:** [CC BY 4.0](LICENSE-CONTENT)
- **Scripts, analysis code and tooling:** [MIT License](LICENSE-CODE)
- **`scripts/unesco_terms.json`:** from the [UNESCO Thesaurus](https://vocabularies.unesco.org/thesaurus) by UNESCO, [CC BY-SA 3.0 IGO](https://creativecommons.org/licenses/by-sa/3.0/igo/). We kept the English labels and broader terms and converted them to JSON.

By submitting a pull request, you agree to license your content under CC BY 4.0 and your code under the MIT License, and you keep the copyright to your work.
