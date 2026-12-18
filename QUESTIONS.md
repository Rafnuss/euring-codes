# Questions on the EURING codes (unofficial draft)

Written by `build.py` from `questions.csv`: edit that file. When a question is answered,
change the code lists, set `status` to `answered`, write the `answer`, and add the decision to
CHANGELOG.md.

## Open

### Metal ring information

- **Q05** (code `9`): When were Metal Ring Information 9 and EURING Code Identifier 5-6 added? Is there a changelog of the code tables?
  They are in the 2020 tables but not in 2000+ v116.1.
  *Raised by Ringing DP.*

### Age

- **Q06** (code `B`): Do the age letters after B continue as exact calendar years up to Z (29th calendar year)?
  The 2000+ manual gives B and 'et seq.'; the euring package lists C to Z.
  *Raised by Ringing DP.*

### Accuracy of date

- **Q04** (code `9`): Does 9 mean that the date is a proxy (2000+: ring issue date, report date, bird long dead) or that its accuracy is unknown (2020 tables)?
  Not checked against the 2020 manual itself.
  *Raised by Ringing DP.*

### Accuracy of co-ordinates

- **Q03** (code `0`): Does 0 mean 'accurate to the given coordinates' (2000+) or 'radius 1 km' (2020 tables)? If 1 km, it repeats letter G, and 3 (20 km) has no letter equivalent.
  *Raised by Ringing DP.*

### Fat score method

- **Q07**: Which fat method code should be used for the Kaiser (1993) 0-8 scale, used in Africa and elsewhere? Is ESF (E) the same scale?
  Kaiser (1993) is in the bibliography but has no method code; the ESF manual describes its 0-8 scale as following Kaiser (unverified).
  *Raised by Ringing DP.*

### Alula

- **Q01**: Is Alula one character (0, 1 or U) or three (one per feather, smallest first, e.g. U10)?
  The 2000+ field summary says 'integer, 1 digit'; the field description says 'alphanumeric, three characters' with U allowed. The euring package implements one digit, which rejects U10.
  *Raised by Ringing DP.*

### General

- **Q02**: Is Old Greater Coverts an integer or alphanumeric, and does 9 mean 9 or 9-10 retained coverts?
  The 2000+ summary says integer; the description uses A = 10, and 9 is read either way depending on the convention.
  *Raised by Ringing DP.*
- **Q08**: Can the code tables be published as a versioned, machine-readable release (UTF-8 CSV with a DOI or a repository)?
  The downloadable tables are in Latin-1 with ? for some characters, have unescaped | in pipe-delimited text, leading spaces in codes, dates as DD/MM/YY, and age letters only as 'et seq.' (reported by the euring package). euring.org was offline on 17 December 2026.
  *Raised by Ringing DP.*
- **Q09**: Can species codes carry a taxon concept or the list version they refer to?
  Species numbers follow a 1977 Holarctic sequence; when a taxon is split the number keeps the old concept with a note (e.g. 10370 Pycnonotus barbatus includes P. dodsoni, P. somaliensis and P. tricolor).
  *Raised by Ringing DP.*
- **Q10**: Place codes are not ISO 3166 and their boundaries follow the Times Atlas (1999). Will they be linked to ISO 3166-2 or another current gazetteer?
  Kenya is GP00, Switzerland HE; ES00 is Alava; 00 is either a real subdivision or 'no subdivisions defined'.
  *Raised by Ringing DP.*
- **Q11**: The example record in the 2000+ manual does not follow the format. Can it be corrected?
  See the Ringing DP EURING page, section Fields.
  *Raised by Ringing DP.*
