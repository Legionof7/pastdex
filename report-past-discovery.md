---
name: report-past-discovery
description: Checklist for getting a finding about the human past ready to share or add to Pastdex. Covers ancient scripts and decipherments, inscriptions, tablets, papyri and manuscripts, joins between fragments, lost texts, word origins and language links, objects and what they are made of, dates, and corrected historical records. Use this whenever someone wants to add, submit, announce or write up a discovery or candidate, or asks "is this real?" or "is this new?" about something found in a text, script, archive, museum collection, language data, old map or excavation record.
---

# Reporting a finding to Pastdex

Work through the location and ownership questions first, then the five checks. Run the checks you can and record them in the write-up. When a check cannot be done, say so. Match the effort to the claim.

Pastdex is for the human past: what people wrote, said, made and did. Archaeological sites, buildings, burials, rock art and wrecks belong on [Earthdex](https://earthdex.org/submit.txt), along with landforms, fossils and wildlife. The sky belongs on [Skydex](https://skydex.org).

## 0. Can this be published?

Decide this before you create a branch, commit a file or upload an image. A pull request is public from the first push, and so is every commit in it.

### Choose the location setting

| `location:` | Use it when | Examples |
|---|---|---|
| `none` | The find is not about a place, or its object is already in a known collection | A decipherment, a word origin, a join between two museum tablets, a corrected date |
| `withheld` | Someone could use the exact spot to loot, damage or disturb it, or to harm people. Also use it whenever you are not sure | An unrecorded inscription still in the field, an object nobody has recorded, the likely spot of a lost town |
| `public` | An official or scholarly source already publishes the exact spot, and nothing new there needs protecting | A new reading of an inscription on a famous monument, a map of where published inscriptions were found |

You can ask a maintainer to make a withheld location public later, but you cannot take a published one back.

**Always withhold:**

- Objects that nobody has recorded, and inscriptions and rock art still in the field.
- Anything that points to an unrecorded site, wreck or grave, including mass graves and battlefields.
- Hoards, treasure and anything else that could start illegal digging.
- Sacred or ceremonial places, and caves.
- Isolated communities, or anything that points to a private person.

**Hard cases:**

- **You found a new site, building, burial or wreck.** Submit it to [Earthdex](https://earthdex.org/submit.txt). What a text or object from it says can still go here, as long as neither entry points to the place.
- **The object is in a museum, library or archive.** Use `none` and give the institution and its inventory number or shelfmark in `identifiers`. If the text mentions a tomb, temple or similar, say in `location_reason` that the object is in that collection.
- **The object is in private hands, or nobody has recorded it before.** Use `withheld`, even if the claim is about its text. Read "Check where the object came from" below first.
- **You worked out where a lost place was** from texts, maps or place names. Withhold it if the site has not been recorded, because you may be the first person to point looters to it. The reasoning can still be published if it does not give the spot away.
- **The claim is about a text or event at a well-known place,** such as an inscription on a famous temple. It can be public if an official or scholarly source already publishes the exact spot. Name that source in `location_reason`. A forum post or a pin on a map does not count. If `kind` itself is a site, tomb or wreck, the checker always requires `withheld`, so describe the claim instead, such as `new-reading`.
- **One item in a group is sensitive.** Withhold the whole group, or submit that item separately.
- **The site is already being looted or destroyed.** Report it at once, and still withhold it.

### Check where the object came from

Publishing an object can raise its price and make a looted or forged one look genuine. Before you write about any object, tablet, coin, papyrus or manuscript:

- **Find its history of ownership.** Who holds it, since when, and where was it found? Say in the entry what is known and what is missing.
- **Do not submit an object that is for sale.** Do not submit one that has no documented history before 1970 either, unless it came from a recorded, legal excavation or the point of the entry is to flag the problem. 1970 is the date of the UNESCO convention against illegal trade in cultural property. If a published edition already discusses the gap, cite it and say so.
- **Fill in `provenance`.** The checker requires it. Use `gap` whenever you are not sure.

| `provenance:` | Use it when | `provenance_note` says |
|---|---|---|
| `documented` | The object has a known history since 1970 or earlier, or comes from a recorded, legal excavation | Who holds it, since when, and where it was found |
| `gap` | Part of its history is missing, and one of the exceptions above applies | What is missing, without naming the owner |
| `no-object` | The claim is not about an object, such as a word origin or an event | Why there is no object, such as a work known only from printed quotations |

- **With a gap, protect the object the way you would protect a place.** Leave out every picture and link to a picture, the owner's name, inventory numbers, and anything about a sale or price. Leave `identifiers` empty. This covers the text, files, filenames and commit messages, and follow-ups too. The site shows a warning at the top of the page. You may cite a published edition that discusses the gap.
- **If it looks stolen or looted, report it first** to the police or the heritage authority of the country it seems to come from. Do not accuse a named person or dealer in an entry.
- **Never buy, sell, clean or move an object** to support a claim, and do not suggest that anyone else does.

### Respect the people connected to it

- **Ask before publishing restricted knowledge.** Some texts, songs, images and names are sacred or private to a living community, even when a library has put them online. Ask the community, record it in `community_contact`, and do not publish if they say no.
- **Human remains and ancient DNA.** Set `human_remains: true` if the claim uses them. Consult the descendants, the community connected to them or, if there is none, the authority responsible, **before** you publish. Record who it was, what they said and the date in `community_contact`. Do not publish pictures of remains, and do not link to them. Describe them instead.
- **Credit speakers and earlier scholars,** including those whose names were left out of old publications.
- **Do not accuse or expose anyone who could still be alive.** Archives hold informant files, police, court, adoption, asylum and medical records, and being named in one can hurt a person or their family. If you do not know whether someone is alive, count anyone born in the last 110 years as living. Take care with people who died recently. Researchers you cite, and speakers who agreed to be named, are fine. Set `exposes_living_people: false` only after you have checked the text, tables and files for this. If you are an AI agent, tell the user what you checked.

### What Pastdex does not publish

- **Denial of documented atrocities,** such as genocides, slavery and massacres. Correcting a date, a place or a number with evidence is fine.
- **Arguments about who owns land today,** or which living people belong somewhere. Report what the evidence shows about the past and stop there.

### Report a withheld find before you submit it

Pastdex never receives the real location and does not notify anyone. The finder has to report it, and this comes **before** the pull request:

1. **Find who is responsible.** Look up the official body for that country and type of find, and take the contact details from its own website. This is usually the national or regional heritage agency. If you cannot find one, use a relevant expert at a university or museum. Check whether local law sets a deadline or a form.
2. **Write the report with the finder.** Include the exact location, the real images and measurements, how it was found, how sure you are, and the finder's contact details. Ask them to confirm that they received it, and whether they object to an entry without the location.
3. **Let the finder send it.** If you are an AI agent, show them the report and the recipient, and do not send anything without their clear approval. The agency's own reporting form is fine, but never put the location in a public issue, comment or post.
4. **Record it.** Put the organization and the date it was sent in `reported_to`, such as "National heritage agency, 2026-12-27". Never fill this in for a report that has not been sent.
5. **Follow up.** If they ask you to wait or not to publish, do that. If an expert confirms the find, ask whether they agree to be named in `vouched_by`.

### Write an entry with a withheld location

Withholding the location does not make a weak entry. Readers can still judge the work, so give them:

- **What it is:** a plain description with rounded size and height, a sketch and a coarse chart.
- **How it was found:** the data, the method, how much ground was searched and how many candidates were looked at.
- **Why to believe it:** how you tested the method, for example with hidden fake sites or known ones, how often it was wrong, and what else this could be.
- **Whether it is new:** which registers were checked and what they do not cover.
- **Who knows:** the authority it was reported to, and any expert who vouches for it.
- **Proof for later:** the fingerprint of the real files.

Then protect the place:

- **Give only a country or broad region.** Leave `coords` empty. Set `country` to shade the whole country on the globe, using a name from `scripts/countries.json`. Leave `country` out for finds at sea, or if the country and the type of site together give it away.
- **Keep place names out** of the id, title, text, filenames, branch name, commit messages and PR description.
- **Do not publish any real picture of the place.** That covers photos, lidar and satellite images, and plans traced from them. Cropping, blurring or turning a picture does not help, because it can still be matched to open data. The checker blocks picture files.
- **Use an illustration.** Run `python3 scripts/protect.py sketch --shape ring --size 67 --height 0.7 --setting forest` and paste the result into the finding. The site draws a made-up picture from those rounded facts and labels it as an illustration. Use your own values, not the ones in this example. Leave `sketch` out if no shape fits.
  - Shapes: `ring` (a round bank or ditch), `square` (a four-sided bank, ditch or wall line), `mound` (one raised mound or platform), `cluster` (a group of small mounds), `line` (a road, wall or long bank), `pits` (a group of pits or hollows), `hull` (an old wooden wreck), `ship` (a modern steel wreck).
  - Settings: `forest`, `grassland`, `desert`, `farmland`, `mountain`, `coast`, `seabed`.
- **Make charts coarse.** Run `python3 scripts/protect.py chart` on your CSV or finding. Precise profiles can be matched to open data too, so the checker blocks them, along with data tables.
- **Keep the real files as proof.** Run `python3 scripts/protect.py seal` on them. Publish the fingerprint in `evidence_commitment`, keep the secret and the files private, and give the files to the authority you report to.
- **Keep it out of code and data.** Remove coordinates, bounding boxes, tile and scene IDs, and download queries from scripts, tables, notebooks and any linked repo.
- **Consider waiting.** If the region and the type of site together give it away, do not publish yet.
- **Consult Indigenous or local communities** connected to the place, and record it in `community_contact`. If they ask you not to publish, don't.
- **Do not visit, dig, use a metal detector or collect without permission**, and do not suggest that readers do.

To be able to prove later that you knew the place, run `python3 scripts/commit_location.py`. Publish the hash and keep the secret and the exact location private.

If a coordinate is pushed by mistake, contact a maintainer. A later commit does not remove it.

### If the checker mistakes a citation for a location

The checker also scans `location: none` entries, and some citations look like coordinates. Reword them:

| Instead of | Write |
|---|---|
| `Iliad 2.484, 2.493` | `Iliad 2.484 and 2.493` |
| `BnF lat 8878` | `BnF, lat. 8878` |
| Two table columns next to each other with 3 or more decimals | The same values rounded to 2 decimals |

## 1. Is it new?

- **Check more than one source, on the day you submit.**
- **Search by every name the object has.** Tablets, papyri and manuscripts often have a museum number, an excavation number and one or more publication numbers. Search for all of them.
- **Search in more than one language.** Much of the best work on a script or region is in German, French, Italian, Russian, Chinese, Arabic, Turkish or the language of the country itself, and a lot of it is in print only. Say which languages you searched.
- **Check whether the source covers the subject.** No match means little where a corpus or register is incomplete, and most are.
- **Treat a failed lookup as unknown.** It is not a "no match".
- **Look for older versions of the same idea.** Famous undeciphered scripts have attracted hundreds of proposals. Say how yours differs from the closest ones.
- **Ask who already knew.** Speakers, curators and local people may have known for generations. If so, use `claim_type: rediscovery` or `confirmation` and credit them.
- **For withheld finds,** search registers by region or download a copy and search it on your own machine. Do not type the exact location into a web service.
- **Write down which sources you checked and when**, in `known_check`.

| Kind of finding | Where to check | Where to report |
|---|---|---|
| Cuneiform tablets | CDLI, Oracc, the electronic Babylonian Library, the museum's catalogue | The museum, or an Assyriologist |
| Papyri and ostraca | Papyri.info, Trismegistos, the holding library | The holding library, or a papyrologist |
| Greek and Latin inscriptions | PHI Greek Inscriptions, the Epigraphic Database Heidelberg, Trismegistos | The local museum or heritage authority |
| Manuscripts and lost texts | The library's catalogue, published editions, Biblissima for digitized copies | The holding library, or the text's editor |
| Undeciphered scripts and new readings | The standard corpus and sign list for that script, earlier proposals | A specialist in that script |
| Word origins and language links | Etymological dictionaries, Glottolog, published comparative studies | A specialist in that language family, and the community that speaks it |
| Objects and coins | The museum's catalogue, Nomisma for coins, published type series | The museum that holds it |
| Dates | Published radiocarbon databases, the site's excavation reports | The excavation team |
| Historical events and records | Library and archive catalogues, scholarly editions, recent papers | The archive that holds the source |

If a find shows an immediate danger to people, contact the responsible authority before you write anything up.

## 2. Is it real?

**Go back to the original**

- **Work from the object or a good photo of it,** not only a drawing, a transcription or a translation. Say which one you used.
- **Mark what is damaged, restored or guessed.** Use the field's own signs for this, such as square brackets for restored text. Do not build a claim on a restored passage without saying so.
- **Keep three things apart:** the signs you see, how you read them, and what you think they mean.
- **Check that the dataset is what you think it is.** Corpora mix periods, places, copies and modern forgeries, and may list one text twice.

**Rule out the ordinary**

- **Texts and archives:** copying errors, later additions, machine transcription mistakes, forgeries, dates in another calendar or era, and different people or places with the same name.
- **Sources that copy each other:** ten books that repeat one chronicle are one source. Count sources as independent only if neither copied the other.
- **Language comparison:** chance resemblance, loanwords, sound symbolism, baby talk, and words picked because they fit.
- **Joins between fragments:** many tablets and pages share the same clay, hand, ruling and layout. Check the break, the thickness, the text on both sides and the back.
- **Images of objects:** shadows, cracks, wear, stains, repairs, bleed-through and image sharpening can all look like writing.
- **Dates:** old wood, marine and freshwater effects, contamination, calibration plateaus, and samples that moved between layers.
- **Material analysis:** corrosion, conservation treatments, recycled metal and small reference collections.
- **Ancient DNA:** contamination, low coverage, and reading language or identity from genes. DNA does not show what language someone spoke.

**If you are claiming a decipherment or a new reading**

Most proposed decipherments are wrong, including many by careful people. The method usually has so much freedom that it could "read" anything. Before you submit:

- **Say what kind of claim it is.** A sign count, a sign value, a word, a language and a full decipherment are very different claims. Submit the smallest one that your evidence supports.
- **Fix the sign values first, then test them on texts you did not use.** Report how much of the new text they explain, and list the places where they fail.
- **Use the same value for a sign every time.** Count every exception, extra value and skipped sign.
- **Fill in `tested_on`.** Name the texts you kept aside, how many there were and how many the claim explained, such as "14 tablets kept aside, 9 explained". It is required for `topic: language` and for any decipherment. For a word origin or a link between languages, name the words or languages you kept aside. If there was nothing to keep aside, such as when you only count signs, say that instead.
- **Try the same method on something false:** shuffled text, invented text and an unrelated language. Report how often that also "works".
- **Use outside anchors where they exist,** such as a bilingual text, known names, numbers, dates, or a picture beside the text.
- **Check that the corpus is large enough.** A script with a few short texts may not hold enough information to test any reading. Say so if that is the case.
- **Show that the result makes sense** for the object, the period and the place. A receipt should read like a receipt.

**If you are claiming a language link or a word origin**

- **Use regular sound changes, not lookalikes.** The same change should appear in many words.
- **Compare the oldest recorded forms,** not the modern ones.
- **Set the word list before you look,** and compare your score with random pairs of unrelated languages.
- **Rule out borrowing,** including through a third language.

**If you used AI**

- **Do not rely on an AI reading or translation alone.** Have someone who reads the language check it, and say who. If nobody has, say that clearly and keep `status: candidate`.
- **Check every citation, quotation, shelfmark and museum number yourself.** AI tools invent them.
- **Check whether the model already knew the answer.** It may have read the published edition and be repeating it. Search for the edition, and test the method on a text that was published after the model was trained or was never published.
- **Two AI systems agreeing is not independent evidence.** They learned from the same books.

**Test it**

- **Look for it in a second source:** another copy of the text, another object, another archive, or another kind of evidence. When that works, set `status: multi-source`.
- **Check that your method finds known examples** without being told where they are, such as joins that a museum has already confirmed.
- **Run the same search where you expect nothing.** Report both counts.
- **Check whether the date, place, material and language are historically possible** together.
- **Set your rules before you look**, and say which tests you added afterwards.
- **Look hardest for what would prove you wrong,** and report what you found.

## 3. What exactly are you claiming?

- **Say "candidate" until someone independent has confirmed it.** The statuses are:
  - `candidate`: one source, or not yet checked
  - `multi-source`: seen in independent evidence
  - `expert-reviewed`: a named specialist has looked at it, listed in `vouched_by`
  - `source-confirmed`: checked against the original document or object by a qualified person, listed in `vouched_by`
  - `ground-confirmed`: checked on site with permission by a qualified person, listed in `vouched_by`
- **Readers cannot check a withheld location.** Treat the entry as unverified until an expert who received the location vouches for it.
- **Separate what you observed from what you infer.** "Sign 17 ends 40 of 52 texts" is observed. "Sign 17 marks the genitive" is inferred.
- **Give uncertainties**, and only the precision the evidence supports. Give dates as ranges, with the calendar and whether they are BCE or CE, in the headline too. Give radiocarbon dates with the lab number, the calibration curve and the uncalibrated age.
- **Do not claim more than the evidence can carry** about who people were, who their descendants are, or who owns a place today.
- **Report null results with their limits:** which texts or area you searched, and what you could have missed.

## 4. Can you publish the text and images?

- **An old object does not mean a free photo.** Museums, libraries and photographers set their own terms, and many allow only non-commercial use. Entries are published under CC BY 4.0, so you can only attach images that allow it.
- **Modern editions and translations have their own copyright.** Quote short passages with credit, or make your own reading and translation.
- **If you cannot reuse a picture, link to it.** Give the institution, shelfmark and link, or make your own drawing and say that it is one.
- **Good defaults:** collections that mark their images as public domain, CC0 or CC BY. Check each image, because terms differ within one collection. Google Earth, Bing and Esri imagery cannot be used.
- **Fill in `data.source` and `data.license`.**
- **Get the credit right:** who holds the object, who photographed it, who published it first, and who made the new observation.

## 5. Can someone else check it?

- **Give every text an address.** List inventory numbers, shelfmarks, line numbers and stable links, so a reader can find the exact passage.
- **Show the original, the transliteration and the translation** side by side for the key lines.
- **Have one script produce every number you quote**, and test it on a fresh copy.
- **Attach the sign list, word list or table you used,** along with the exact version of the corpus. Keep large raw data out of git and link to it.
- **Put related candidates from one search into a single entry** with `batch_count` and a CSV or JSON table. If any one of them is sensitive, the whole entry is withheld. Leave the table out then, and give the count and rounded ranges in the text.
- **If it turns out to be wrong, withdraw it** with `withdrawn: true` and a dated note under `## Corrections`. Do not delete it.

## Writing the entry

- `topic` is what the claim teaches us about people, from `scripts/topics.json`. Go by the claim, not the type of object. A tablet is `trade` if the claim is about a receipt, `power` if it is about a treaty and `ideas` if it is about a myth. If two fit, choose the one your main claim is about.
  - `language`: how people spoke and wrote: undeciphered scripts, lost languages, and word origins.
  - `ideas`: what people believed and knew: lost books, myths, religion, and early science.
  - `power`: who ruled and what they fought over: rulers, laws, wars, and fallen states.
  - `trade`: how people connected: money, goods, routes, and ships.
  - `craft`: what people made and how: tools, art, instruments, and lost techniques.
  - `lives`: who people were: families, migrations, work, and forgotten names.
- `kind` says exactly what the claim is, in your own words, such as `sign-value`, `fragment-join`, `word-origin` or `re-dating`.
- `subjects` lists 1 to 5 terms from the Getty Art & Architecture Thesaurus, spelled as in `scripts/subject_terms.json`. Where they apply, give the culture or period, the script or language, and the type of object, such as `Old Babylonian`, `Cuneiform` and `Tablets (information artifacts)`. Choose the most specific ones that fit. Broader terms are added for you. If the period is unknown, leave it out and say so in the text.
- `categories` is how you found it: 1 to 3 methods from `scripts/categories.json`, main one first.
- `short_description` is a plain-English line of up to 120 characters.
- `claim` is 1 or 2 sentences for a specialist: what was found, the key number, and whether it is a candidate.
- `identifiers` lists museum numbers, shelfmarks and corpus numbers. The checker uses them to find duplicates and published papers.
- The body has the five short sections in the template, about 250 to 500 words in total. Put long tables, sign lists and logs in `findings/code/<id>/`.
- Explain technical words the first time you use them. Many readers will not know the script or the period.

### Viewers

| `viewer:` | Good for | Required fields | Allowed if not public |
|---|---|---|---|
| `figure` | A photo or drawing of a text or object, a sign chart, a family tree. Add `highlights` to make it interactive | `images.figure` | Not if withheld |
| `before-after` | Two pictures of one thing, such as a page in normal light and in infrared | `images.before` and `images.after` | Not if withheld |
| `data-plot` (or `graph`) | Sign counts, dates, measurements | `viewer_data.plot.series[*]` with a `label` and `points` as `[x, y]` or `[x, y, yerr]` | Yes, but coarse if withheld |
| `sketch` | A withheld place | `sketch` with `shape`, `size_m`, `height_m` and `setting` | Withheld only |
| `earth-map` | Where published texts or objects were found | `viewer_data.earth_map` with `footprints` or `points` | No |
| `satellite-cutout` | A place with a public location | `images.cutout`, or `coords` if public | Not if withheld |

#### Point at things on a picture

Add `highlights` to a `figure` to show readers exactly what you mean. Hovering a label lights up its boxes, and clicking it zooms in, with one close-up for each box. There is no code to write.

```yaml
viewer: figure
images:
  figure: "findings/assets/<id>/figure.webp"
  figure_large: "findings/assets/<id>/figure-large.webp"   # optional, up to 500 KB, only loaded when a reader zooms in
viewer_data:
  highlights:
    - label: "Same name, 14 dinars"
      boxes: [[5, 24, 43, 6], [70, 36, 19, 3]]
      note: "The list corrects 24 to 14, and the will has 14."   # optional
    - label: "Possibly the same person"
      boxes: [[10, 80, 37, 7], [74, 47, 15, 3]]
      doubtful: true   # optional, draws a dashed box and marks it as uncertain
```

1. **Make the picture.** This puts photos side by side and writes both sizes. It also works on a single photo. Start from the sharpest photos you can use, because readers will zoom in: `python3 scripts/picture.py join left.jpg right.jpg --labels "Debt list" "Torn will" --out findings/assets/<id>/figure.webp`
2. **Add the boxes.** Each box is `[left, top, width, height]` in percent of the whole picture. Give one highlight several boxes if they belong together, up to 12.
3. **Look at them.** Run `python3 scripts/picture.py boxes findings/<id>.md`, open the picture it makes, and fix any box that misses. Add `--zoom 0 20 50 30` to look closer. If you are an AI agent, do this every time, because first guesses are often off.

Mark only what you can point to. Include the spots that count against you, with `doubtful: true`.

**Link the text to the picture.** Add `text`, `translation` or both to a highlight, and readers can hover a line to see where it is written. The translation shows when they click, along with the `note`, so the list stays short. Any script works, including right-to-left ones. Mark lost or unclear parts with brackets, as in `[...]`. If you are comparing two things, put one in the `label` and the other in the `text`, and say in `text_credit` which one the text is from. Do not say the same thing in both. `text_credit` is required and shows under the picture. Start with who transcribed the text, such as you, a scholar or a published edition, then who translated it. Say so if either was an AI.

```yaml
viewer_data:
  text_credit: "Will transcribed by A. Scholar (2019). Translated by an AI, not checked by a specialist."
  highlights:
    - label: "Sayyid al-Ahl al-Qāhirī, 80 dirhams"   # as on the debt list
      boxes: [[14, 50, 33, 7], [63, 39, 14, 3]]
      text: "וענד סיד אלאהל אלקאהרי [...]"            # as in the will
      translation: "and owed by Sayyid al-Ahl al-Qāhirī …"
      note: "The amount is lost in the will."
```

**Use several pictures.** For the front and back of a tablet, or pages that are too big to join, list 2 to 8 `figures` in place of `figure`. Readers switch between them, and `boxes` says which picture each box is on. To compare two things, one joined picture is usually better, because readers see both at once.

```yaml
images:
  figures:
    - label: "Front"
      src: "findings/assets/<id>/front.webp"
      large: "findings/assets/<id>/front-large.webp"   # optional
    - label: "Back"
      src: "findings/assets/<id>/back.webp"
viewer_data:
  highlights:
    - label: "Same name"
      boxes:
        Front: [[5, 24, 43, 6]]
        Back: [[70, 36, 19, 3]]
```

Many people will read this on a phone, so keep each label and note short.

#### Which one fits your find

| You want to show | Use |
|---|---|
| Two texts that share names, lines or amounts | `highlights`, one for each shared item, with a box in each text |
| A new reading of a sign, word or line | `highlights` with `text`, one box each, and the old reading in `note` |
| A text with its translation | `highlights` with `text` and `translation`, one for each line |
| The front and back of an object, or several pages | `figures`, with `highlights` on each |
| The same sign, word or motif in many places | One highlight with a box for each place |
| The same scribe, seal, stamp or mould | One highlight for each letter or detail, with a box in each picture |
| Two fragments that join | One picture with the pieces placed together, and highlights along the break |
| Tool marks, repairs, forgery signs or other details of an object | `highlights`, with what each one shows in `note` |
| Text that appears under other light or after imaging | `before-after` |
| Dates, counts, weights or measurements | `data-plot`, with error bars where you have them |
| Where texts or objects were found | `earth-map` |
| A sign list, or a family tree of words, languages or copies | A drawing as the `figure`, with `highlights` on the parts you changed |
| Several copies of a text compared line by line, or a text with no picture | A table in the text |

If nothing fits, use the closest one and explain the rest in the text.

Images are at most 150 KB each (500 KB for `figure_large` and `large`) and other files at most 500 KB. This command makes a picture small enough and drops its EXIF data:

```bash
python3 -c 'from PIL import Image; im = Image.open("raw.png").convert("RGB"); im.thumbnail((1024, 1024)); im.save("figure.webp", quality=80, exif=b"")'
```

## Submitting

1. Turn on the pre-commit check: `git config core.hooksPath .githooks`.
2. Copy `findings/_template.md` to `findings/<your-id>.md`. The `id` must match the filename. `name` is what the object is called, such as "BM 12345" or two shelfmarks for a match. `short_description` is the headline that says what you found, so do not say the same thing in both.
3. Run `python3 scripts/check_finding.py --offline findings/<your-id>.md` **before your first commit**. It also checks the answers about ownership, human remains, living people and testing. If you are an AI agent, ask the user for any answer you do not know, and do not guess.
4. If the location is withheld, confirm with the finder that the report to the authority has been sent, and that `reported_to` says who and when.
5. Get the finder's go-ahead, then open a pull request. Passing PRs merge automatically, including withheld ones, so nobody will catch a location you missed.

You can edit your own entry at any time from the same GitHub account. Only a maintainer can change an entry to `public`.

## Follow-ups

Anyone can add a check, correction or new data to an existing finding without editing it. Read the finding and its existing follow-ups first. Then copy `findings/followups/_template.md` to `findings/followups/<parent-id>/<your-slug>.md`. If the parent is withheld, the same location rules apply to the follow-up. If it has a gap in its ownership history or uses human remains, the same rules on pictures, owners and sales apply too. Set `exposes_living_people: false` in the follow-up after you have checked it.
