# EURING codes (unofficial draft)

The code tables of the EURING Exchange Code, the format European ringing schemes use to
exchange their records, versions 2000+ and 2020, as simple tables.

**This is not a EURING publication.** It shows how the EURING code tables could be published
in a form that is easy to read and to use in software. It has not been reviewed or endorsed
by EURING. The official tables are in the EURING Exchange Code manuals and on
<https://www.euring.org/data-and-codes/euring-codes>. If EURING publishes its own
machine-readable tables, this repository will point to them.

Labels and definitions are short paraphrases; see the manuals for the full wording.

## The code tables

Click a table to see it.

| List | EURING field |
|---|---|
| [Ringing scheme](codes/ringing_scheme.csv) | Ringing Scheme |
| [Primary identification method](codes/primary_identification_method.csv) | Primary Identification Method |
| [Metal ring information](codes/metal_ring_information.csv) | Metal Ring Information |
| [Verification of the metal ring](codes/verification_of_metal_ring.csv) | Verification of the Metal Ring |
| [Other marks: type](codes/other_marks_type.csv) | Other Marks Information (1st character) |
| [Other marks: state](codes/other_marks_state.csv) | Other Marks Information (2nd character) |
| [Other marks: special values](codes/other_marks_special.csv) | Other Marks Information |
| [Manipulated](codes/manipulated.csv) | Manipulated |
| [Moved before the encounter](codes/moved_before.csv) | Moved Before the Encounter |
| [Catching method](codes/catching_method.csv) | Catching Method |
| [Catching lures](codes/catching_lures.csv) | Catching Lures |
| [Sex](codes/sex.csv) | Sex Mentioned, Sex Concluded |
| [Sexing method](codes/sexing_method.csv) | Sexing Method |
| [Age](codes/age.csv) | Age Mentioned, Age Concluded |
| [Status](codes/status.csv) | Status |
| [Accuracy of pullus age](codes/accuracy_of_pullus_age.csv) | Accuracy of Pullus Age |
| [Accuracy of date](codes/accuracy_of_date.csv) | Accuracy of Date |
| [Accuracy of co-ordinates](codes/accuracy_of_coordinates.csv) | Accuracy of Co-ordinates |
| [Condition](codes/condition.csv) | Condition |
| [Circumstances](codes/circumstances.csv) | Circumstances |
| [Circumstances presumed](codes/circumstances_presumed.csv) | Circumstances Presumed |
| [EURING code identifier](codes/euring_code_identifier.csv) | EURING Code Identifier |
| [State of wing point](codes/state_of_wing_point.csv) | State of Wing Point |
| [Bill method](codes/bill_method.csv) | Bill Method |
| [Tarsus method](codes/tarsus_method.csv) | Tarsus Method |
| [Fat score method](codes/fat_score_method.csv) | Fat Score Method |
| [Pectoral muscle](codes/pectoral_muscle.csv) | Pectoral Muscle |
| [Brood patch](codes/brood_patch.csv) | Brood Patch |
| [Moult](codes/moult.csv) | Moult |
| [Plumage code](codes/plumage_code.csv) | Plumage Code |
| [Primary moult score](codes/primary_moult.csv) | Primary Moult |
| [Alula](codes/alula.csv) | Alula |
| [Carpal covert](codes/carpal_covert.csv) | Carpal Covert |

Ringing schemes come from EURING's on-line table, as copied in the
[`euring` Python package](https://github.com/observation/euring) 26.4. Rows without a usable
code are left out, `NAW` (listed there for the USA and for Canada) is one row, and place
names are in English.

Not here: species and place codes (EURING publishes them as files on its code page),
fields without a code table (ring number, brood size, measurements), and translations to
other standards (in [Ringing DP](https://github.com/Rafnuss/Ringing-DP)).

## How to read a table

| Column | What it means |
|---|---|
| `code` | the code |
| `label` | a short name |
| `definition` | what the code means |
| `note` | warnings and differences between versions |
| `status` | `accepted`, `proposed` or `deprecated` |
| `proposed_by` | for a proposed code, who suggested it |
| `euring_2000plus`, `euring_2020` | the label in that version; empty means the code is not in it |

The documents:

| Column | Document |
|---|---|
| `euring_2000plus` | [EURING Exchange Code 2000+, version 116.1 (du Feu et al. 2016)](https://www.aranzadi.eus/fileadmin/docs/anillamiento/Euring_Code_2000+.pdf) |
| `euring_2020` | [EURING Exchange Code 2020, version 202 (13 November 2024), and its on-line code tables](https://web.archive.org/web/20250126231935/http://euring.org/files/documents/E2020ExchangeCodeV202.pdf) |

## Questions

Inconsistencies found in the manuals and tables are kept as
[issues](https://github.com/Rafnuss/euring-codes/issues?q=is%3Aissue+label%3Aquestion), with
the answer when the manuals give one.

## For software

The tables are plain CSV files. `build.py` also writes two files from them:

- `datapackage.json` describes the CSV files as a [Frictionless](https://frictionlessdata.io)
  data package, so tools can read and validate them.
- `skos/euring-codes.ttl` has the same tables as [SKOS](https://www.w3.org/TR/skos-reference/),
  the W3C standard for publishing code lists and vocabularies as linked data, so each code
  has a stable web address (IRI) other datasets can point to. Each table is a
  `skos:ConceptScheme` and each row a `skos:Concept`: `code` becomes `skos:notation`, `label`
  `skos:prefLabel`, `definition` `skos:definition`, `note` `skos:scopeNote`, and the label in
  each manual a `skos:altLabel`. The codes found in one version form a `skos:Collection`.

What you edit: the files in `codes/`, `lists.csv` (one row per table: label, definition, the
EURING field it belongs to) `datapackage.json` (name, title, description and `id`, the base IRI of the SKOS file; the build
rewrites only its resources) and this README (the table of documents is read by the build). After editing, run `python build.py`. It checks the CSV files (required
columns, no repeated code, valid `status`), rewrites `datapackage.json`, the SKOS file and the
table of code tables above, and stops with a message if something is wrong. The GitHub check
runs `python build.py --check`, which fails if a written file is out of date, then validates
the data package and the SKOS file.

The `euring` Python package (<https://github.com/observation/euring>, BSD-3) was used to check
the 2020 tables. The same layout is used in
[afring-codes](https://github.com/Rafnuss/afring-codes).

## Licence

To be agreed with EURING.
