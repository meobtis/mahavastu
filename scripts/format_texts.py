#!/usr/bin/env python3
"""Rewrite Marciniak's Mahāvastu as readable Markdown: python3 scripts/format_texts.py

Files still holding HTML tags are converted in place; converted files are left as they are. The
editor's italics and bold become Markdown, verse keeps its lines (two trailing spaces), and the
references to the pages of Senart's edition and the folios of the manuscripts are removed.
"""

from __future__ import annotations

import re

import layout
import readable
from layout import BOLD, ITALIC, OPEN, SHUT, plain

SUPERSCRIPT = str.maketrans({"y": "ʸ", "a": "ᵃ"})
# the lines under a section title that give its place in the manuscripts and in Senart's edition
PLACE = re.compile(r"^(?:(?:Sa|Na) \d+[rv]\d*[-–→].*|(?:Sa|Na) \d+[rv]\d*|Sen\.? I+ [\d.]+[-–][\d.]+)$")
MISSING = "(several cards are missing)"
REFERENCES = (
    r"\(Sen\. [\d.]+\)",
    r"\(\d+[rv]\d*(?:→\d+[rv]\d*)?\)",
    r"\(Sa \d+[rv]\d*(?:; Sen\. [\d.]+)?\)",
)


def convert(path, front, body, log) -> str:
    body = body.strip("\n")
    title_line, body = body.split("\n", 1)
    body = re.sub(r"\\([<>])", r"\1", body)
    body = re.sub(r"<sup>(.*?)</sup>", lambda m: m[1].translate(SUPERSCRIPT), body)
    for tag, style in (("i", ITALIC), ("b", BOLD)):
        body = body.replace(f"<{tag}>", OPEN[style]).replace(f"</{tag}>", SHUT[style])
    blocks, stanza = [], []

    def flush():
        nonlocal stanza
        if stanza:
            blocks.append(layout.verse(stanza))
        stanza = []

    for line in layout.balance(body.split("\n")):
        text = line.lstrip()
        quoted = False
        lead = re.match(r"^([-]*)>\s?", text)  # a line of verse is set as a quotation
        if lead:
            quoted = True
            text = lead[1] + text[lead.end():]
        broken = text.endswith("\\")
        text = text.rstrip("\\").strip()
        if text.startswith("## "):
            flush()
            blocks.append(layout.heading(2, text[3:]))
            continue
        if MISSING in plain(text) and re.match(r"(?:Sa|Na) ", plain(text)):
            text = layout.delete(text, r"[-–→]?\b\d+[rv][\d.]*[-–→]?", log, "manuscript and edition places of sections")
        elif PLACE.match(plain(text)):
            log.remove("manuscript and edition places of sections", text)
            continue
        for pattern in REFERENCES:
            text = layout.delete(text, pattern, log, "page and folio references")
        text = layout.tidy(text)
        if not text:
            if not broken:
                flush()
            continue
        if quoted or broken or stanza:
            stanza.append(text)
            if not broken:
                flush()
        else:
            blocks.append(layout.para(text))
    flush()
    front.rename("edition", "source_edition")
    front.replace("conventions", "(Sen. 12) page of Senart's edition; (115r) folio of ms. Sa. ", "")
    front.replace("conventions", " The lines under each section title give its place in Sa, Na and Senart.",
                  " ʸᵃ: letters printed raised.")
    front.replace("omitted", "with its section titles and references is given", "with its section titles is given")
    return layout.document(front, readable.escape(title_line[2:]), blocks)


if __name__ == "__main__":
    layout.run(convert, lambda front, body: "<i>" in body)
