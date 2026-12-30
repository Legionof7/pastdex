---
id: vicksburg-bottle-1863-001
name: "Vicksburg bottle dispatch, 4 July 1863 CE"
short_description: "Kirby Smith described the plan in the Vicksburg bottle, but did he send the message?"
claim: "The unsigned dispatch shares four details with Edmund Kirby Smith’s account to Joseph E. Johnston on 4 July 1863. A staff request for an unsigned draft helps explain why two versions may survive, but neither identifies the bottle’s sender."
claim_type: new interpretation
kind: event
topic: power
subjects: [American (North American), Letters (correspondence), Letter books, Military records, Civil wars]
categories: [documents, text-analysis]
status: candidate
vouched_by: null
location: none
location_reason: "A catalogued museum object and military correspondence. No new physical site is identified."
provenance: documented
provenance_note: "The American Civil War Museum holds the vial and note. William A. Smith of Walker’s staff said a returning scout brought him the dispatch after the fall of Vicksburg. The predecessor museum recorded his gift in 1896, according to Catherine Wright. Its 1905 catalogue lists Virginia exhibit 107. No excavation is involved. The courier and route are unknown. The US National Archives holds the department’s wartime letterbook in Record Group 109."
human_remains: false
exposes_living_people: false
tested_on: "No new reading of the bottle. After observing the parallel we tested a phrase search against two further printings of the letter and two additional correspondence volumes. No independent human reviewer has checked this comparison."
discoverer: "JZ (@Legionof7)"
discovered_date: "2026-12-29"
viewer: table
viewer_data:
  table:
    columns: [Question, Bottle to Pemberton, Smith to Johnston]
    rows:
      - [Relief, No help from this side, No aid from this side]
      - [Attack, Tell Johnston when to hit the same point, Both forces at the same point]
      - [Response, Inform me for a diversion, On word from Pemberton draw troops away]
      - [Percussion caps, Sent some, Arranging supply]
      - [Breaking out, No explicit instruction, Cut through enemy lines]
      - [Johnston dispatch, Says one follows, No such enclosure identified]
    caption: "Paraphrases of the museum text and Smith’s July 4 letter. The last two rows show differences. The letterbook says Smith would try to write; another version says he already had."
coords: {lat_deg: null, lon_deg: null, uncertainty_m: null}
observed_dates: ["2026-12-29", "2026-12-30"]
identifiers:
  - "American Civil War Museum 0985.13.00458"
  - "Confederate Museum, Virginia exhibit 107 (1905)"
  - "National Archives NAID 18221235, RG 109, Chapter II, Volume 70, entries 412 and 458"
reproduce:
  command: python3 findings/code/vicksburg-bottle-1863-001/compare.py
  files:
    - path: findings/code/vicksburg-bottle-1863-001/evidence.md
      label: "Manuscript links, readings, controls and search limits"
    - path: findings/code/vicksburg-bottle-1863-001/compare.py
      label: "Search the published correspondence (Python 3)"
    - path: findings/code/vicksburg-bottle-1863-001/sources.txt
      label: "Internet Archive text identifiers and SHA-256 checksums"
  data_inputs: "Internet Archive _djvu.txt files identified in sources.txt. The script downloads about 33 MB. The letterbook and museum record require separate visual checks described in evidence.md."
credit:
  observed_by: "William A. Smith donated the vial. Catherine M. Wright documented its history and published the reading by David W. Gaddy and John Hunter."
  measured_by: "AI-assisted comparison of English texts and page images using Amp, with Python for the counts."
  found_by: "JZ (@Legionof7), with Amp. No independent specialist review."
data:
  source: "American Civil War Museum, US National Archives, War of the Rebellion: Official Records series I, and D. S. Freeman’s A Calendar of Confederate Papers."
  release: "Scans and catalogues consulted 29–30 December 2026 UTC. Versions in sources.txt."
  license: "Historical US texts in the public domain in the US. Modern museum text and images remain with their rights holders; linked only. Original commentary and table CC BY 4.0; code MIT."
  usage_rules: "No museum or archival images bundled. Consult each repository before reusing images."
known_check:
  date: "2026-12-30"
  sources:
    - "Pastdex index, ACWM catalogue and lesson, Wright (2011), Confederate Museum catalogue (1905), Freeman (1908), Parks (1954), National Archives RG 109"
    - "Internet Archive OCR, OpenAlex and Crossref metadata; web searches in English, German, French, Spanish and Russian"
  result: "Earlier accounts discuss the dispatch or Smith’s relief effort. We found no earlier comparison connecting the bottle to both July 4 versions and the July 9 request. Priority remains open: incomplete book and journal access, no inspection of the signed original, UNC letterbook or museum accession file."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary
An unsigned note sealed in a bottle never reached John Pemberton, the besieged commander at Vicksburg. On the day the city surrendered, Confederate general Edmund Kirby Smith described much the same plan in a letter to another general, but copies disagree about whether he had already written to Pemberton.

## Introduction
A scout reportedly brought a tiny bottle back to Captain William A. Smith of General John G. Walker’s staff. The [1905 catalogue](https://www.loc.gov/resource/gdcmassbookdig.catalogueofconfe00conf_0/?sp=40) names Joseph Johnston as sender, but the note speaks of Johnston in the third person. The [American Civil War Museum](https://acwm.pastperfectonline.com/webobject/B3DAA2AE-0FCA-4A1B-A82D-354697181154) now favors Walker.

## Methods
We compared the [museum’s published reading](https://acwm.org/wp-content/uploads/magazine_message_in_a_bottle_article.pdf) with Kirby Smith’s letter to Johnston from Monroe, Louisiana, on 4 July 1863. We checked the department’s handwritten copies of outgoing mail against printed editions and looked for earlier uses of the same language. We also searched military correspondence for the combination of words after noticing the parallel.

## Results
Both texts rule out help from across the river, call for an attack at the same point, offer a diversion on receiving word and discuss percussion caps for firearms. The [letterbook copy on page 236](https://catalog.archives.gov/medialz/dc-metro/rg-109/596501-confederate-record-books/chapter-02-volume-070-index/chapter-2-volume-70-index-0100.jpg) says “I shall endeavor to communicate to him.” The [supplementary printing](https://archive.org/details/cu31924077725954/page/504/mode/1up) and [Freeman’s catalogue of a signed letter](https://archive.org/details/calconfedpapers00freerich/page/395/mode/1up) say “I have written him.” These are versions of one letter.

On [9 July](https://catalog.archives.gov/medialz/dc-metro/rg-109/596501-confederate-record-books/chapter-02-volume-070-index/chapter-2-volume-70-index-0090.jpg), Smith’s staff reported that his outgoing letters from Monroe had not reached headquarters. They asked for an unsigned rough draft addressed to Johnston. The request gives no date for the draft and does not establish which version the clerk copied.

## Discussion
Kirby Smith may have supplied the instructions even if Walker sent the bottle. Smith [reported on 10 July](https://archive.org/details/warofrebellion012202rootrich/page/913/mode/1up) that he arranged contact with Pemberton at Walker’s headquarters. But [Johnston had proposed attacking the same point](https://archive.org/details/warofrebellion012403rootrich/page/963/mode/1up) weeks earlier, and the bottle omits Smith’s explicit instruction to break through the lines. A separate message carrying a shared plan remains possible. A retained copy addressed to Pemberton matching the note could distinguish these possibilities.
