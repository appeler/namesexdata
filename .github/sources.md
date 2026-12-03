# Source guide for first-name counts

One row represents a source spelling within an election for Brazilian and
Swedish candidates, or one published Indian roll spelling pooled over states
and birth years. A record can represent a repeat appearance. Each file
contains the same 211,732 rows. The R object is installed as
`namesexdata::name_sex_counts`.

## Dictionary and joins

| Column | Type | Meaning |
| --- | --- | --- |
| source | text | `tse_candidates`, `val_candidate_lists`, or `naampy_rolls`. |
| country | text | BR, SE or IN. Each source covers one country. |
| election_year | integer, nullable | Candidate election year. Always missing in the pooled Indian table. |
| first_name | text | Spelling of the first token in the candidate source, or normalized spelling supplied by Naampy. |
| name_key | text | Trim surrounding whitespace, Unicode case-fold, then normalize to NFC. Retains accents and punctuation. |
| female, male | integers | Counts of records with the respective source label. Zero is an observed count within this row. |
| female_male_total | integer | Female plus male. Divide female by this count for the female share among records with either label. When zero, leave the share missing. |
| unknown | integer, nullable | Candidate records without a recognized female or male label. Missing for India. |
| total | integer, nullable | All candidate records for the spelling and election, including unknown. Missing for India. |

The unique key is (source, election_year, first_name), with a single pooled
period for India. When joining on name_key, first select a source and period
and sum counts across colliding spellings. Sum counts before taking a share.
An unmatched name has no published observation. In CSV a blank numeric field
denotes missing. Read name fields as literal UTF-8 text.

For example, the 2010 Swedish file has 119 female entries for `Ann-Sofie`
and one for `Ann-sofie`. Joining a single input row to the spelling table
on `ann-sofie` would return it twice. The following base R example makes
one row per key first. `match()` then preserves the order and length of the
input, including repeated and unmatched keys.

```r
se <- subset(namesexdata::name_sex_counts, source == "val_candidate_lists" &
             election_year == 2010L)
counts <- aggregate(cbind(female, male, female_male_total) ~ name_key, se, sum)
keys <- c("ann-sofie", "dag", "ann-sofie", "absent-example")
rows <- counts[match(keys, counts$name_key), ]
data.frame(name_key = keys, female = rows$female, male = rows$male)
#          name_key female male
#         ann-sofie    120    0
#               dag      0  197
#         ann-sofie    120    0
#    absent-example     NA   NA
```

Across the Swedish file, 31 keys each have two recorded spellings. In Brazil,
50 name-and-election rows have only unknown labels. For example, the 1998
row for `OSMARIANA` has one candidate and zero female or male labels. The
female share for that row is undefined.

## Brazil

Tribunal Superior Eleitoral candidate exports for elections every two years
from 1998 through 2014. Read the 245 archived Latin-1 files, take the token
before the first space in the candidate-name field, retain its spelling, and
count the recorded sex label. Some rows shift the position of the label.
The first recognized label in the demographic fields resolves those shifts.
The historical pooled R lookup applies additional spelling recodes. Credit TSE
when reusing the counts. [TSE source and attribution terms](https://dadosabertos.tse.jus.br/dataset/candidatos-2014)

## Sweden

Valmyndigheten's 2010 parliamentary, county and municipal list files contain
candidate records on their first lines. Read all three files as Latin-1 and
count K as female and M as male. A candidate can occur on multiple lists.
The historical CSV skipped the first entry of each file. The correction adds
one male entry each for Leif, Dag and Josef. Credit Valmyndigheten.
[Archived election data](https://www.val.se/valresultat-och-statistik/statistik-och-data/radata-fran-val-2002-2022/) · [Source terms](https://www.val.se/valresultat-och-statistik/statistik-och-data/om-var-oppna-data)

## India

Naampy's public exact lookup aggregates electoral-roll registrations across
31 states and union territories and all represented birth years. Its released
Latin-script keys have at least 1,000 female and male records combined.
The upstream national lookup retains neither geography nor birth year.
The historical preparation took the first whitespace-delimited token of a
multitoken elector name. For example, Priya in second position does not
contribute to the first-name key `priya`. The number of such cases cannot be
recovered from this aggregate. [Upstream first-name extraction](https://github.com/appeler/naampy/blob/master/model_training/data/03_prepare_in_rolls_dataset.ipynb)

Other labels are unavailable by name. The all-label count and unknown count
therefore remain missing. Distinct spellings count separately. MyNeta and
model predictions do not enter this table.

The source transport is Harvard Dataverse version 3.2, file 4965695, CC0.
At preparation we independently summed its 10,226,249 rows by spelling and
reconciled the female and male counts for all 40,581 released names.
[Dataverse source](https://doi.org/10.7910/DVN/WZGJBM) · [Pinned lookup and manifest](https://huggingface.co/gojiberries/naampy/tree/72d5ec16d3ede38e3627504a108b69ffd114c813)

## Rebuilding and citing

To verify existing files from the repository root, run
`python3 data-raw/release/verify_files.py`. It checks the SHA-256 digest
of each download and the R dataset against this version's manifest.

From the repository root run `python3 data-raw/release/build_counts.py`.
The build uses Python 3.10 or later, PyArrow (tested with 23.0.1), curl and
base R. For an offline build pass `--india-parquet PATH` to the same command.
The script validates the input snapshots, country and Brazilian election
totals, and output round trips. The input checksums for Brazil and Sweden
hash sorted lists of SHA-256 digests and relative paths for the source files.
Source data are in the repository at commit
`4e6824c` for Brazil and Sweden. The Indian artifact revision and output file
checksums are in [the release manifest](https://github.com/appeler/namesexdata/blob/c551021/release/manifest.json). The R file lives in
[the package data directory](https://github.com/appeler/namesexdata/tree/c551021/data).

Cite Gaurav Sood and Luke Sonnet, *namesexdata: First Names and Recorded Sex in
Electoral Data*, version 0.2.0, along with the Git commit and the relevant
source above. From R use `citation("namesexdata")`.
