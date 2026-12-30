# Who supplied the instructions in the Vicksburg vial?

The proposed link is between a plan and a surviving dispatch. The name of the officer who ordered it, the person who wrote it down and the officer whose staff handled it need not be the same. No source below explicitly identifies the vial as the message Kirby Smith described.

## Start with the object

The [American Civil War Museum, Vial 0985.13.00458](https://acwm.pastperfectonline.com/webobject/B3DAA2AE-0FCA-4A1B-A82D-354697181154) says “It is believed written/sent by Maj. Gen. John G. Walker”. Its [teaching material](https://acwm.org/learn/educator-resources/vicksburg) states Walker sent it. The photograph shows a separate paper, cork and vial. This comparison uses the museum’s published text, not a new reading of the paper. It starts with July 4, without a year in the published reading. The attribution to 1863 rests on the documented siege context.

[Catherine M. Wright, “Message in a Bottle”, Winter 2011, pp. 4–7](https://acwm.org/wp-content/uploads/magazine_message_in_a_bottle_article.pdf) quotes the 1896 ledger, credits David W. Gaddy and John Hunter, and notes editorial corrections. The [1905 printed catalogue, p. 30, Virginia no. 107](https://www.loc.gov/resource/gdcmassbookdig.catalogueofconfe00conf_0/?sp=40) confirms the early Johnston attribution and return to William A. Smith of Walker’s division. These accounts may derive from the same donor. William A. Smith was not Edmund Kirby Smith. Johnston could have supplied the additional dispatch referred to in the last sentence without writing the covering message. We have not identified that enclosure.

## Read the outgoing letterbook in copying order

[National Archives, Record Group 109, Chapter II, vol. 70, NAID 18221235](https://catalog.archives.gov/id/18221235), Letters Sent, Department of the Trans-Mississippi. Page numbers are handwritten-volume pagination, not image numbers. Short readings below are AI-assisted, with line breaks joined. Check the images, particularly the faint names. No specialist has reviewed them.

* [Image 90, pp. 216–217, entry 412](https://catalog.archives.gov/medialz/dc-metro/rg-109/596501-confederate-record-books/chapter-02-volume-070-index/chapter-2-volume-70-index-0090.jpg): Shreveport, 9 July 1863. Start at the bottom left, continue at the top right. W. R. Boggs reports that letters mailed by Smith at Monroe had not arrived at Shreveport. He asks for “a rough draft of a letter to Genl Johnston” left in the recipient’s office and adds “It is without signature.” This concerns mail to headquarters, not delivery to Pemberton. The request neither dates the draft nor says it was retrieved.
* [Image 96, p. 228](https://catalog.archives.gov/medialz/dc-metro/rg-109/596501-confederate-record-books/chapter-02-volume-070-index/chapter-2-volume-70-index-0096.jpg): Smith to Samuel Cooper, final paragraphs. Compare [Official Records, series I, XXII, part 2, p. 913](https://archive.org/details/warofrebellion012202rootrich/page/913/mode/1up), dated 10 July. Smith says he arranged communication with Pemberton and supply of caps at Walker’s headquarters in Delhi. This explains a possible route, not who dispatched the scout.
* [Image 99, p. 235](https://catalog.archives.gov/medialz/dc-metro/rg-109/596501-confederate-record-books/chapter-02-volume-070-index/chapter-2-volume-70-index-0099.jpg) and [image 100, p. 236](https://catalog.archives.gov/medialz/dc-metro/rg-109/596501-confederate-record-books/chapter-02-volume-070-index/chapter-2-volume-70-index-0100.jpg): consecutive Monroe letters dated 4 July, first to Cooper about cotton, then to Johnston about Vicksburg. The latter is entry 458. It follows the 9 July request in the book. Copy order cannot establish composition order. A survey of pp. 198–261, largely at reduced resolution, located no corresponding copy addressed to Pemberton. This is not a full transcription or a claim of absence.

## Compare the same passage in four places

Read from the supply of caps through the proposed diversion. The final column gives a second wording check. Ellipses mark omissions.

| Witness | Contact with Pemberton | Proposed diversion |
|---|---|---|
| Letterbook p. 236 | “I shall endeavor to communicate to him” | “make a demonstration” |
| [Official Records I, XXII, part 2, p. 904](https://archive.org/details/warofrebellion012202rootrich/page/904/mode/1up) | “I shall endeavor to communicate to him” | “make a demonstration” |
| [Official Records I, LII, part 2, pp. 504–505](https://archive.org/details/cu31924077725954/page/504/mode/1up) | “I have written him” | “make some demonstration” |
| [Douglas Southall Freeman, A Calendar of Confederate Papers (1908), pp. 395–396](https://archive.org/details/calconfedpapers00freerich/page/395/mode/1up) | “I have written him” | “make some demonstration” |

Freeman marks the Johnston letter “A. L. S. Fla.”, a signed letter in the Florida collection. The [1905 Florida list, p. 252, framed item 3](https://www.loc.gov/resource/gdcmassbookdig.catalogueofconfe00conf_0/?sp=262) describes an undated-in-the-list loan with the same correspondents. It might be another letter. We did not locate the signed original. The staff’s request makes a draft and a sent version plausible, but a clerk’s change, editing, or separate communications remain possible. The four witnesses represent one letter, not four corroborating accounts.

## What argues against a unique attribution?

* [14 June, Johnston to Pemberton, I, XXIV, part 3, p. 963](https://archive.org/details/warofrebellion012403rootrich/page/963/mode/1up): “at the same point of his line” predates the bottle. Johnston also requests a reply. The plan was already circulating.
* [29 June, Smith to Hébert, I, XXVI, part 2, p. 97](https://archive.org/details/warofrebellion012602rootrich/page/97/mode/1up): Smith sends percussion caps to Monroe and leaves onward delivery to Walker. Both officers could speak about sending caps. No record here proves that a particular shipment arrived.
* The bottle says some caps had gone, whereas Smith describes arrangements. The note does not explicitly tell Pemberton to cut his way out. Smith’s letter names Walker’s communication as an enclosure, whereas the bottle refers to one from Johnston. The letters have different recipients. Neither the shared plan nor the difference in enclosures settles identity.

## Repeat the exploratory search

Run `python3 findings/code/vicksburg-bottle-1863-001/compare.py` from the repository root. It retrieves the Internet Archive machine text for each identifier in `sources.txt`, checks its digest and prints matching passages. To use an existing download, pass a directory containing the listed `.txt` files. The manuscript checks above are separate.

We selected terms after reading p. 904. Search each whitespace-delimited occurrence of `caps` (lowercase, stripping periods, commas, semicolons and colons at either end). Within 130 tokens on each side require the strings `this side`, `same point` and either `demonstration` or `diversion`. Count matching windows, not independent documents. The code also prints narrower and wider checks.

| Corpus | Tokens | Caps | Matching windows at 65 / 130 / 260 / 520 tokens each way |
|---|---:|---:|---|
| Initial: I, XXII parts 1–2, XXIV parts 1–3, XXVI parts 1–2 | 3,405,081 | 89 | 0 / 1 / 1 / 1 |
| Known repeats: I, LII part 2 and Freeman | 633,482 | 23 | 0 / 2 / 2 / 2 |
| Additional controls: I, XXIII part 2 and XXV part 2 | 899,972 | 3 | 0 / 0 / 0 / 0 |

The extra volumes were selected before checking their results. Only three windows qualified for testing there, all in XXV. The positive checks recover known versions of the same passage. A short window misses even those. OCR errors, word breaks, paraphrases and windows spanning letters can change the results. This is a retrieval check, not a probability of authorship or a test of originality.

## Prior work and limits, 30 December 2026 UTC

[Parks, General Edmund Kirby Smith (1954), pp. 275–277](https://archive.org/details/general-edmund-kirby-smith) discusses caps, Walker and the July 4 report. Wright discusses Walker’s objections to relief. Neither passage makes the comparison proposed here. Searches included the museum number, “Bottled Dispatch”, “medicine phial”, “Kirby Smith”, “Pemberton”, “expect no aid from this side” and “throwing in a supply of caps”. No prior comparison surfaced in the material checked. Non-English coverage was limited. Metadata searches do not cover the full text of journals.

The [UNC Kirby-Smith papers, collection 00404](https://finding-aids.lib.unc.edu/catalog/00404) list an official letterbook for 1863–65. We could not inspect it or determine whether it duplicates the National Archives volume. The Virginia Museum of History & Culture catalogue needs a manual search. We did not inspect the original accession ledger, all of Lowe’s or Bearss’s works, or subscription-only scholarship. No curator was contacted. A matching retained dispatch, forwarding instruction, or dated draft would be more informative than further phrase counts.
