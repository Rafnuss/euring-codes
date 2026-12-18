# EURING codes (unofficial draft)

The code tables of the EURING Exchange Code, versions 2000+ and 2020, as CSV and
[SKOS](https://www.w3.org/TR/skos-reference/), with the differences between the versions
and the open questions about them.

**This is not a EURING publication.** It is a demonstration of how the EURING code tables
could be published as a versioned, machine-readable release, made while building
[Ringing DP](https://github.com/Rafnuss/Ringing-DP). It is not reviewed or endorsed by
EURING. The authoritative tables are in the EURING Exchange Code and on
<https://www.euring.org/data-and-codes/euring-codes>. If EURING publishes its own
machine-readable tables, this repository will point to them and be archived, or handed over.

Labels and definitions are short paraphrases, with the document each code comes from; see
the manuals for the full wording.

## What is here

| File | Content |
|---|---|
| [`codes/<list>.csv`](codes) | one code table per file, one row per code (32 tables) |
| [`lists.csv`](lists.csv) | the tables, with the EURING field each one fills |
| [`documents.csv`](documents.csv) | the EURING documents the codes come from |
| [`questions.csv`](questions.csv), read as [`QUESTIONS.md`](QUESTIONS.md) | inconsistencies and open questions |
| [`CHANGELOG.md`](CHANGELOG.md) | changes and decisions |
| [`skos/euring-codes.ttl`](skos) | the same tables as SKOS concept schemes |
| `datapackage.json` | Frictionless description of the CSV files |

Not here:

- **Species and place codes**: EURING publishes them as files (species codes May 2024, place
  codes July 2023) on its code page; use those.
- **Numeric fields** without a code table (ring number, brood size, pullus age, measurements).
- **Translations** to other standards: Ringing DP's `translations/euring_2020` gives the Ringing
  DP value of each code here.

## Columns of a code table

| Column | Content |
|---|---|
| `notation` | the code |
| `prefLabel` | short name |
| `definition` | what the code means |
| `scopeNote` | warnings, differences between versions |
| `status` | `accepted` (in a EURING document), `proposed`, or `deprecated` |
| `proposed_by` | for a proposed code, who proposed it |
| `euring_2000plus`, `euring_2020` | the label in that version; empty = not in it |

The layout, the `build.py` script and the GitHub check are the same as in
[afring-codes](https://github.com/Rafnuss/afring-codes); see its README for how the SKOS file
is built and how to change something.

## Sources

Accessed 2026-12-17. See `documents.csv`.

- EURING (2020). *The EURING Exchange Code 2020* and its on-line code tables.
  <https://euring.org/files/documents/E2020ExchangeCodeV201.pdf>
- du Feu, C.R., Clark, J.A., Fiedler, W., Baillie, S.R. & Laesser, J. (2016). *EURING Exchange
  Code 2000+*, v116.1. <https://www.aranzadi.eus/fileadmin/docs/anillamiento/Euring_Code_2000+.pdf>
- `euring` Python package (D. Verheul, BSD-3), used to check the 2020 tables:
  <https://github.com/observation/euring>

## Licence

To be agreed with EURING.
