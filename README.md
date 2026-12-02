# mahavastu

The Sanskrit of Katarzyna Marciniak's new edition of the *Mahāvastu* (*The Mahāvastu: A New Edition*, Bibliotheca
Philologica et Philosophica Buddhica XIV; Tokyo: The International Research Institute for Advanced Buddhology, Soka
University), for the [MEOBTIS](https://meobtis.github.io) index of Buddhist texts in Sanskrit.

| File | Edition |
|---|---|
| [mahavastu-vol-2-marciniak-2020.md](texts/romanized/mahavastu-vol-2-marciniak-2020.md) | Vol. II (BPPB XIV, 2), 2020: 35 sections, from the birth of Gautama to Kuśa (I); Senart II |
| [mahavastu-vol-3-marciniak-2019.md](texts/romanized/mahavastu-vol-3-marciniak-2019.md) | Vol. III (BPPB XIV, 1), 2019: 47 sections, from Kuśa-jātaka II to the Arindama-jātaka and the final colophon; Senart III |

Only the Sanskrit is given, with the section titles. The introduction, apparatus and footnotes are not reproduced. Please
cite the printed volumes.

Italics mark letters supplied or replaced by the editor, and < > omitted parts of the text supplied. Punctuation and the
division into chapters and paragraphs are the editor's.

The text was taken from Markdown conversions of the PDFs' own text layer (no OCR) and checked page by page against the
12 pt text of the PDFs, to exclude the apparatus; it has not been proofread against the page images, apart from the
word spaces of `data/spaces.tsv`, which the text layer had lost where a footnote number or a lacuna stood between two
words and which the conversion restores. Words broken at a
printed line end are joined; hyphens the editor writes (sandhi consonants as in *ca-m-anuprāpta*, vowel hiatus, lists
of names and section titles) are kept.

## Markdown layout

The files are written to be read as they stand, in the same way in every MEOBTIS source repository:

- A title, headings for chapters and sections, one paragraph per line, and one verse line per line with a blank line
  between stanzas.
- Section and verse numbers are kept. Line numbers, printed page numbers and manuscript folio numbers are left out;
  cite from the printed edition or the source.
- Words divided at a line end are joined.
- Ordinary Markdown: signs in the text that Markdown would read as markup are escaped with a backslash.

## Conversion

    python3 scripts/format_texts.py

It needs Python 3 and no other package; `scripts/readable.py` holds the rules shared by the MEOBTIS source
repositories and `scripts/layout.py` the steps shared by this script and its siblings. The script converts a file that still holds HTML tags and leaves a converted one as it is, so a second
run changes nothing. It writes the editor's italics and bold as Markdown, sets verse with line breaks instead of
quotations, and removes the references to Senart's pages and the folios of the manuscripts, including the lines that
place each section. To run it again after changing a rule, restore the earlier files first
(`git checkout 00d30a9 -- texts`).
