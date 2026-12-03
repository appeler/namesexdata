# namesexdata

Observed first-name counts in Brazilian and Swedish election candidate records
and Indian electoral-roll registration records. The three sources cover
different populations. Select the source and, for candidates, the election
before calculating shares.

| Source | Rows | What the counts cover |
| --- | ---: | --- |
| Brazilian Superior Electoral Court (TSE) | 165,794 | 1,758,374 candidate records across nine elections, 1998–2014. Sex was unrecognized or missing on 545 records. |
| Swedish Election Authority (Valmyndigheten) | 5,357 | 198,542 candidate-list entries across three types of election in 2010. |
| Indian rolls, via Naampy | 40,581 | 475,541,789 female- and male-labeled registration records in the published common-name lookup. |

Download the [compressed UTF-8 CSV](https://raw.githubusercontent.com/appeler/namesexdata/c551021ad111886784bffe595f641f8ef399ff1d/release/name_sex_counts.csv.gz) or
[Parquet file](https://raw.githubusercontent.com/appeler/namesexdata/c551021ad111886784bffe595f641f8ef399ff1d/release/name_sex_counts.parquet). The [source cards and
dictionary](https://appeler.github.io/namesexdata/sources.html) describe the units, missing values, matching
rules, source terms and rebuild command. Cite the version and commit you use.

For the Brazilian lookup and spelling model, see the [namesex reference](https://appeler.github.io/namesex/reference/).

## A worked example

For the exact released spelling `priya`, the Indian lookup contains 41,097
female and 544 male registration records. The female share among those
41,641 records is 98.69%. The source draws on electoral rolls from 31 states
and union territories and uses the first word of a multiword name. A person
listed as “Anita Priya” would count under `anita`. The number of people in
India called Priya is unknown from these data. Naampy omits third-gender
counts from its public lookup, so the all-label total is also unknown.

```r
# From a checkout: R CMD INSTALL .
d <- namesexdata::name_sex_counts
priya <- subset(d, source == "naampy_rolls" & first_name == "priya")
priya[c("female", "male", "female_male_total", "unknown", "total")]
#   female male female_male_total unknown total
#    41097  544             41641      NA    NA
with(priya, female / female_male_total)
```

## Other R datasets

`brazilian_pols` pools elections and includes historical spelling recodes used
by `namesex`. `indian_pols` is a separate MyNeta full-name dataset. It
deduplicates name strings and derives sex labels from a list of women. It
contributes no rows to the electoral-roll lookup.

### Privacy

The raw Brazilian candidate files in `data-raw/br/data/rawData/` are archived
TSE (Tribunal Superior Eleitoral) exports. Their direct identifiers — CPF,
título eleitoral, and e-mail — have been blanked, here and throughout the
repository's history. The package uses only first name and sex; the blanked
columns were never read, and the historical Brazilian lookup uses aggregate counts. To request
removal of other personal data, open an issue or e-mail the maintainer listed
in `DESCRIPTION`.

### License

Scripts are released under the [MIT License](https://opensource.org/licenses/MIT).

<!-- adjacent:start -->

## 🔗 Adjacent Repositories

- [appeler/graphic_names](https://github.com/appeler/graphic_names) — Infer the gender of person with a particular first name using Google image search and Clarifai
- [appeler/ethnicolor](https://github.com/appeler/ethnicolor) — Race and Ethnicity based on name using data from census, voter reg. files, etc.
- [appeler/naampy](https://github.com/appeler/naampy) — Infer Sociodemographic Characteristics from Names Using Indian Electoral Rolls
- [appeler/outkast](https://github.com/appeler/outkast) — Using data from over 140M+ Indians from the SECC 2011, we map last names to caste \(SC, ST, Other\)
- [appeler/ethnicolr](https://github.com/appeler/ethnicolr) — Canonical package for name-based race and ethnicity estimates using Census, voter-file, and Wikipedia/Wikidata models.

_Powered by [Adjacent](https://github.com/gojiplus/adjacent)_

<!-- adjacent:end -->
