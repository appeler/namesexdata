## International Name Sex Data
[![Build Status](https://travis-ci.org/appeler/namesexdata.svg?branch=master)](https://travis-ci.org/appeler/namesexdata)
[![Appveyor Build status](https://ci.appveyor.com/api/projects/status/pxxj91y3ngw42wt2?svg=true)](https://ci.appveyor.com/project/appeler/namesexdata)
[![CRAN_Status_Badge](http://www.r-pkg.org/badges/version/namesexdata)](http://cran.r-project.org/package=namesexdata)
![](http://cranlogs.r-pkg.org/badges/grand-total/namesexdata)

The datasets in this package support the [namesex](https://github.com/soodoku/namesex) package. The [namesex](https://github.com/soodoku/namesex) package provides validated ML models to estimate sex of the person based on first name using the data in this package.  

### The package contains the following datasets:

* [Indian Politician Data](https://github.com/soodoku/indian-politician-bios)  
* [Brazilian Politician Data](https://github.com/lukesonnet/brazilNames)
* [Swedish Politician Data](https://github.com/soodoku/namesexdata/tree/master/data-raw/se)
* [Indian Names Google Photo and Clarifai Data](https://github.com/soodoku/clarifai_gender)

### Installation

To get the current development version from GitHub:

```r
# install.packages("devtools")
devtools::install_github("appeler/namesexdata")
```

### Privacy

The raw Brazilian candidate files in `data-raw/br/data/rawData/` are archived
TSE (Tribunal Superior Eleitoral) exports. Their direct identifiers — CPF,
título eleitoral, and e-mail — have been blanked, here and throughout the
repository's history. The package uses only first name and sex; the blanked
columns were never read, and the shipped datasets are unchanged. To request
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
