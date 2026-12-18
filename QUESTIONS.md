# Questions on the EURING codes (unofficial draft)

Written by `build.py` from `questions.csv`: edit that file. When a question is answered,
change the code lists, set `status` to `answered`, write the `answer`, and add the decision to
CHANGELOG.md. A question that will not be pursued is `closed`, with the reason in `answer`.

## Open

### General

- **Q08**: Can the code tables be published as a versioned, machine-readable release (UTF-8 CSV with a DOI or a repository)?
  The downloadable tables are in Latin-1 with ? for some characters, have unescaped | in pipe-delimited text, leading spaces in codes, dates as DD/MM/YY, and age letters only as 'et seq.' (reported by the euring package). euring.org was offline on 17 December 2026. EURING publishes PDFs (2020 ISBN 978-952-94-4399-4), species CSVs (releases Nov 2023 to Feb 2026, IOC 15.1.2) and a pipe-delimited place file (updated 14 Jul 2023), with no DOI or versioned repository (euring.org/data-and-codes/euring-codes, Wayback 20260515173453). The euring Python package (github.com/observation/euring, PyPI 26.4, Jan 2026) transcribes the tables, documents its fixes in docs/code_table_notes.rst and can dump them; not on Zenodo.
  *Raised by Ringing DP.*

## Answered

### Metal ring information

- **Q05** (code `9`): When were Metal Ring Information 9 and EURING Code Identifier 5-6 added? Is there a changelog of the code tables?
  They are in the 2020 tables but not in 2000+ v116.1. Metal Ring Information 9 (no information provided, e.g. colour ring read without the metal ring) was added in EURING Exchange Code 2020 v202 (13 Nov 2024), https://web.archive.org/web/20250126231935/http://euring.org/files/documents/E2020ExchangeCodeV202.pdf (p. 8; update history p. 60); not in v201. EURING Code Identifier 5 and 6 are in EURING Exchange Code 2020 v201 (31 Dec 2020), https://web.archive.org/web/20210507012845/https://euring.org/files/documents/E2020ExchangeCodeV201.pdf (p. 25), i.e. came with the 2020 code. No changelog of the code tables: history is in the manuals' update-history chapters, the 2000+ amendment PDFs (2010, 2012) and species release notes.
  *Raised by Ringing DP.*
  **Answer:** Metal Ring Information 9: 2020 v202 (13 Nov 2024). EURING Code Identifier 5 and 6: with the 2020 code (v201). There is no changelog of the code tables beyond the manuals' update histories.

### Age

- **Q06** (code `B`): Do the age letters after B continue as exact calendar years up to Z (29th calendar year)?
  The 2000+ manual gives B and 'et seq.'; the euring package lists C to Z. Not as listed here: the manuals give only 'C, D, E, F, G, H onwards et seq.' (EURING Exchange Code 2020 v201 (31 Dec 2020), https://web.archive.org/web/20210507012845/https://euring.org/files/documents/E2020ExchangeCodeV201.pdf and EURING Exchange Code 2020 v202 (13 Nov 2024), https://web.archive.org/web/20250126231935/http://euring.org/files/documents/E2020ExchangeCodeV202.pdf, p. 14; 2000+ 2000+ v116.1 p. 14 lists C-L skipping I). The same page says odd codes mean the year is known and even codes mean 'after', adding 2 per year, which would make C = after 5th year and D = 6th year, not C-Z = 6th-29th years. Birds are unlikely to be aged above G or H (same page).
  *Raised by Ringing DP.*
  **Answer:** No: the odd/even rule continues, so C = after 5th calendar year, D = 6th, E = after 6th, F = 7th, G = after 7th, H = 8th. The manuals name letters only to H, then 'et seq.'. The table here is corrected and stops at H.

### Accuracy of date

- **Q04** (code `9`): Does 9 mean that the date is a proxy (2000+: ring issue date, report date, bird long dead) or that its accuracy is unknown (2020 tables)?
  Not checked against the 2020 manual itself. Changed in v202: EURING Exchange Code 2020 v201 (31 Dec 2020), https://web.archive.org/web/20210507012845/https://euring.org/files/documents/E2020ExchangeCodeV201.pdf (p. 18) keeps the proxy meaning; EURING Exchange Code 2020 v202 (13 Nov 2024), https://web.archive.org/web/20250126231935/http://euring.org/files/documents/E2020ExchangeCodeV202.pdf (p. 18) defines 9 as accuracy unknown (unrecorded, or report date known but not find date) and lists it as a clarification in the update history (p. 60).
  *Raised by Ringing DP.*
  **Answer:** Accuracy unknown, from 2020 v202 (13 Nov 2024, p. 18); 2000+ and 2020 v201 used it for proxy dates.

### Accuracy of co-ordinates

- **Q03** (code `0`): Does 0 mean 'accurate to the given coordinates' (2000+) or 'radius 1 km' (2020 tables)? If 1 km, it repeats letter G, and 3 (20 km) has no letter equivalent.
  Both: 2020 defines 0 as accurate to the given co-ordinates, within a 1 km radius (EURING Exchange Code 2020 v201 (31 Dec 2020), https://web.archive.org/web/20210507012845/https://euring.org/files/documents/E2020ExchangeCodeV201.pdf and EURING Exchange Code 2020 v202 (13 Nov 2024), https://web.archive.org/web/20250126231935/http://euring.org/files/documents/E2020ExchangeCodeV202.pdf, p. 22), although the update history (v202 p. 60) says 0 is unchanged. Letters run A-M and Z (N-Y unassigned); for unknown accuracy use 9 or Z (v202 p. 22).
  *Raised by Ringing DP.*
  **Answer:** In 2020, 0 means accurate to the given co-ordinates, within a radius of 1 km, the same as G; 3 has no letter (2020 v201/v202, p. 22).

### Fat score method

- **Q07**: Which fat method code should be used for the Kaiser (1993) 0-8 scale, used in Africa and elsewhere? Is ESF (E) the same scale?
  Kaiser (1993) is in the bibliography but has no method code; the ESF manual describes its 0-8 scale as following Kaiser (unverified). The ESF scale is the Kaiser (1993) 0-8 scale (Bairlein (1995) Manual of Field Methods, ESF, rev. ed., pp. 15-17, http://ifv-vogelwarte.de/fileadmin/resources/Beringerzentrale/esf_manual.pdf), so E covers Kaiser; but no EURING manual says so: Kaiser is only in its bibliography, and the E descriptions follow the BTO Ringers' Manual (EURING Exchange Code 2020 v202 (13 Nov 2024), https://web.archive.org/web/20250126231935/http://euring.org/files/documents/E2020ExchangeCodeV202.pdf pp. 30-31).
  *Raised by Ringing DP.*
  **Answer:** Use E (ESF): the ESF scale is the Kaiser (1993) 0-8 scale. The EURING manual itself does not say so.

### Alula

- **Q01**: Is Alula one character (0, 1 or U) or three (one per feather, smallest first, e.g. U10)?
  The 2000+ field summary says 'integer, 1 digit'; the field description says 'alphanumeric, three characters' with U allowed. The euring package implements one digit, which rejects U10. Three characters, smallest feather first; for species with more than three, the three outermost. Summary and description agree in EURING Exchange Code 2020 v201 (31 Dec 2020), https://web.archive.org/web/20210507012845/https://euring.org/files/documents/E2020ExchangeCodeV201.pdf and EURING Exchange Code 2020 v202 (13 Nov 2024), https://web.archive.org/web/20250126231935/http://euring.org/files/documents/E2020ExchangeCodeV202.pdf (pp. 4-5, 33). The one-digit summary is an error of 2000+ v116.1 (p. 4); EURING Exchange Code 2000+ v117 (Jan 2018), https://web.archive.org/web/20211018212635/https://euring.org/files/documents/E2000PLUSExchangeCodeV117.pdf swaps the Alula and Old Greater Coverts rows. Three characters since v112 (2010; 2000+ v116.1 update history, p. 66).
  *Raised by Ringing DP.*
  **Answer:** Three characters, smallest feather first (e.g. U10), in both 2000+ and 2020; the one-digit summary in 2000+ v116.1 is an error (2020 v202, p. 33).

### General

- **Q02**: Is Old Greater Coverts an integer or alphanumeric, and does 9 mean 9 or 9-10 retained coverts?
  The 2000+ summary says integer; the description uses A = 10, and 9 is read either way depending on the convention. Alphanumeric, one character, A = 10; amended in v116 (2000+ v116.1 p. 70). 9 means 9 or 10 retained coverts by convention; 9 and A both mean all nine conventional coverts were retained. EURING Exchange Code 2020 v202 (13 Nov 2024), https://web.archive.org/web/20250126231935/http://euring.org/files/documents/E2020ExchangeCodeV202.pdf, p. 33.
  *Raised by Ringing DP.*
  **Answer:** Alphanumeric, one character, with A = 10; 9 may mean 9 or 10 retained coverts depending on the convention (2020 v202, p. 33).
- **Q11**: The example record in the 2000+ manual does not follow the format. Can it be corrected?
  See the Ringing DP EURING page, section Fields. Corrected in EURING Exchange Code 2000+ v117 (Jan 2018), https://web.archive.org/web/20211018212635/https://euring.org/files/documents/E2000PLUSExchangeCodeV117.pdf and kept in EURING Exchange Code 2020 v201 (31 Dec 2020), https://web.archive.org/web/20210507012845/https://euring.org/files/documents/E2020ExchangeCodeV201.pdf and EURING Exchange Code 2020 v202 (13 Nov 2024), https://web.archive.org/web/20250126231935/http://euring.org/files/documents/E2020ExchangeCodeV202.pdf (p. 5): a 60-field 2000+ record, with the text citing its date. There is still no 2020-format example.
  *Raised by Ringing DP.*
  **Answer:** Yes: corrected in 2000+ v117 (2018) and in the 2020 manual (p. 5).

## Closed without a decision

### General

- **Q09**: Can species codes carry a taxon concept or the list version they refer to?
  Species numbers follow a 1977 Holarctic sequence; when a taxon is split the number keeps the old concept with a note (e.g. 10370 Pycnonotus barbatus includes P. dodsoni, P. somaliensis and P. tricolor). Partly addressed: EURING now follows IOC; a split keeps the old code for the old concept, and concept changes are noted with set wording ('Includes', 'Excludes'); EURING Code Identifier 6 means current species coding (EURING Exchange Code 2020 v202 (13 Nov 2024), https://web.archive.org/web/20250126231935/http://euring.org/files/documents/E2020ExchangeCodeV202.pdf ch. 11, pp. 62-63; EURING Species Codes May 2024 Release Notes). The list version is only in file names and release notes.
  *Raised by Ringing DP.*
  **Why closed:** Partly done and not likely to go further: EURING follows IOC, notes concept changes ('Includes', 'Excludes') and gives the list version in its release notes.
- **Q10**: Place codes are not ISO 3166 and their boundaries follow the Times Atlas (1999). Will they be linked to ISO 3166-2 or another current gazetteer?
  Kenya is GP00, Switzerland HE; ES00 is Alava; 00 is either a real subdivision or 'no subdivisions defined'. The country code is the ISO 3166-1 code only 'in many cases'; boundaries follow the Times Atlas (1999) with later changes from official sources (EURING Exchange Code 2020 v202 (13 Nov 2024), https://web.archive.org/web/20250126231935/http://euring.org/files/documents/E2020ExchangeCodeV202.pdf p. 20). No ISO 3166-2 mapping is published. The manual says the first two characters are always letters, but the table has codes such as -D00 and +A00 (euring package issue #109).
  *Raised by Ringing DP.*
  **Why closed:** Not likely to change, and not needed here: Ringing DP uses ISO country codes, not place codes.
