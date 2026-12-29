"""
Pastdex's own rules, on top of the location rules it shares with Earthdex. Every entry has to say:

  provenance              where the object came from: documented, gap or no-object
  human_remains           whether the claim uses human remains or ancient DNA
  exposes_living_people   must be false
  tested_on               for claims about a script: the texts that were kept aside to test it

An entry with an ownership gap or human remains cannot have pictures. One with a gap cannot have sale details or
inventory numbers either, because publishing a looted object can raise its price. Messages never repeat the text they found.
"""
from __future__ import annotations

import pathlib
import re
from typing import Any

PROVENANCE = ("documented", "gap", "no-object")
PICTURE_EXTS = {".webp", ".jpg", ".jpeg", ".png", ".svg", ".gif", ".avif", ".tif", ".tiff", ".pdf"}
PICTURE_FIELDS = ("cutout", "cutouts", "figure", "figure_large", "figures", "before", "after")
PICTURE_RE = re.compile(
    r"!\[[^\]\n]*\]\(|!\[[^\]\n]*\]\[|<img\b|data:image/|https?://\S+\.(?:png|jpe?g|webp|gif|tiff?|svg|avif)\b", re.IGNORECASE)
SALE_RE = re.compile(
    r"\bauction(?:s|ed|eer|eers)?\b|\bsotheby|\bchristie['’]s\b|\bbonhams\b|\bebay\b|\bcatawiki\b|\bvcoins\b|\bfor sale\b"
    r"|\b(?:asking|hammer|sale|selling|estimated) price\b|\blot (?:no\.? ?|number ?|# ?)?\d+|[$€£] ?\d",
    re.IGNORECASE)
REMAINS_RE = re.compile(
    r"\bhuman (?:remains|bones?|teeth|tooth|tissue|hair)\b|\bskeletons?\b|\bskeletal\b|\bskulls?\b|\bcorpses?\b|\bmumm(?:y|ies|ified)\b"
    r"|\bcremat(?:ed|ion|ions)\b|\bancient (?:dna|genomes?)\b|\badna\b|\btoi moko\b|\bshrunken heads?\b",
    re.IGNORECASE)
SCRIPT_CLAIM_RE = re.compile(r"\b(?:un)?decipher\w*|\b(?:sign|phonetic|sound)[ _-]values?\b", re.IGNORECASE)
PLACEHOLDERS = {"", "none", "null", "n/a", "na", "tbd", "todo", "unknown", "yes", "no", "true", "false"}
MIN_ANSWER = 20


def _text(meta: dict[str, Any], *keys: str) -> str:
    parts = []
    for key in keys:
        value = meta.get(key)
        parts += map(str, value) if isinstance(value, list) else [str(value or "")]
    return " ".join(parts).replace("_", " ")


def _answered(meta: dict[str, Any], key: str) -> bool:
    text = str(meta.get(key) or "").strip()
    return text.casefold() not in PLACEHOLDERS and len(text) >= MIN_ANSWER


def why_no_pictures(meta: dict[str, Any] | None) -> str | None:
    meta = meta or {}
    if meta.get("provenance") not in ("documented", "no-object"):
        return "an object with a gap in its ownership history"
    if meta.get("human_remains") is not False:
        return "human remains"
    return None


def check_provenance(meta: dict[str, Any]) -> list[str]:
    value = meta.get("provenance")
    if value not in PROVENANCE:
        return ["`provenance` must be `documented`, `gap` or `no-object` (use `gap` when unsure)"]
    errs: list[str] = []
    if value == "no-object":
        if meta.get("topic") == "objects":
            errs.append("`provenance: no-object` cannot be used with `topic: objects`")
        if meta.get("topic") == "texts" and not _answered(meta, "provenance_note"):
            errs.append("`provenance_note` must say why there is no object behind this text, such as a work known only from printed quotations")
        return errs
    if not _answered(meta, "provenance_note"):
        errs.append("`provenance_note` must say " + (
            "who holds the object, since when, and where it was found" if value == "documented" else
            "what is missing from the object's ownership history, without naming the owner"))
    if value == "gap":
        if meta.get("identifiers"):
            errs.append("`identifiers` must be empty when `provenance: gap`, because an inventory number can lead to the owner")
        if str(meta.get("viewer") or "") in {"figure", "before-after"}:
            errs.append("`provenance: gap` cannot use a picture viewer. Use `viewer: data-plot`")
    return errs


def check_people(meta: dict[str, Any]) -> list[str]:
    if meta.get("exposes_living_people") is not False:
        return [
            "`exposes_living_people` must be `false`. Entries cannot accuse or give private facts about anyone who could still "
            "be alive. Remove those parts, check again, and then set it"
        ]
    return []


def check_remains(meta: dict[str, Any]) -> list[str]:
    value = meta.get("human_remains")
    if not isinstance(value, bool):
        return ["`human_remains` must be `true` or `false`"]
    if value:
        errs = []
        if not _answered(meta, "community_contact") or not re.search(r"\d{4}-\d{2}-\d{2}", str(meta.get("community_contact"))):
            errs.append("`human_remains: true` needs `community_contact`: the community or authority you consulted, what they said, "
                        "and the date as YYYY-MM-DD")
        if str(meta.get("viewer") or "") in {"figure", "before-after"}:
            errs.append("`human_remains: true` cannot use a picture viewer. Use `viewer: data-plot`")
        return errs
    described = _text(meta, "name", "kind", "short_description", "claim", "subjects")
    if REMAINS_RE.search(described) and not _answered(meta, "human_remains_note"):
        return ["the description mentions human remains or ancient DNA. Set `human_remains: true`, or say in "
                "`human_remains_note` why the claim does not use any"]
    return []


def check_tested_on(meta: dict[str, Any]) -> list[str]:
    is_script = meta.get("topic") == "scripts" or SCRIPT_CLAIM_RE.search(_text(meta, "name", "kind", "short_description", "claim"))
    if is_script and not _answered(meta, "tested_on"):
        return ["`tested_on` must name the texts you kept aside to test this claim, and how many of them it explained. If you do "
                "not claim any reading, say that instead"]
    return []


def check_entry(meta: dict[str, Any]) -> list[str]:
    return [*check_provenance(meta), *check_people(meta), *check_remains(meta), *check_tested_on(meta)]


def scan_file(path: pathlib.Path, shown_as: str, page: dict[str, Any] | None, own: dict[str, Any] | None) -> list[str]:
    """Check one file of an entry: its page, a follow-up or an attachment. `page` is the entry's own frontmatter."""
    errs: list[str] = []
    reason = why_no_pictures(page)
    gap = (page or {}).get("provenance") not in ("documented", "no-object")
    if path.suffix.lower() in PICTURE_EXTS:
        return [f"`{shown_as}`: pictures cannot be attached to an entry about {reason}"] if reason else []
    if not reason:
        return []
    own = own or {}
    images = own.get("images") if isinstance(own.get("images"), dict) else {}
    vdata = own.get("viewer_data") if isinstance(own.get("viewer_data"), dict) else {}
    if any(images.get(k) or vdata.get(f"{k}_image") for k in PICTURE_FIELDS) or vdata.get("cutout_images"):
        errs.append(f"`{shown_as}`: an entry about {reason} cannot use pictures. Leave `images` empty")
    for n, line in enumerate(path.read_bytes().decode("utf-8", errors="replace").splitlines(), 1):
        if PICTURE_RE.search(line):
            errs.append(f"`{shown_as}` line {n}: an entry about {reason} cannot show or link to a picture")
        if gap and SALE_RE.search(line):
            errs.append(f"`{shown_as}` line {n}: looks like sale details, which cannot be published for {reason}")
    return errs
