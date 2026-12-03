#' Brazilian Politician Dataset
#'
#' A dataset containing 76,542 Brazilian first names and how often each name
#' is used for male or female candidates in Brazil's 1998-2014 general and
#' municipal elections.
#'
#' @docType data
#' @keywords datasets
#' @name brazilian_pols
#' @source Brazilian Election Data,
#'   \url{http://www.tse.jus.br/hotSites/pesquisas-eleitorais/candidatos.html}
#'
#' @format A data frame with 76542 observations and 8 variables
#' @author Luke Sonnet
"brazilian_pols"

#' Indian Politician Dataset
#'
#' Legacy MyNeta table deduplicated by full-name string. The upstream
#' pipeline labels candidates from membership in its list of women.
#'
#' @docType data
#' @keywords datasets
#' @name indian_pols
#' @source MyNeta,
#'   \url{http://www.myneta.info/}
#' @format A data frame with 86,051 rows and two columns, politician_name and gender.
#' @author Gaurav Sood
"indian_pols"

#' First-name counts by electoral source
#'
#' One row per source spelling and election year in Brazil and Sweden,
#' and per published normalized spelling in the pooled Naampy Indian rolls.
#' Counts represent candidate or registration records. Repeat appearances
#' are possible. India includes only published names with at least 1,000
#' female and male records combined.
#' @format A data frame with 211,732 rows and ten columns:
#' \describe{
#'   \item{source}{Character. Source identifier.}
#'   \item{country}{Character. BR, SE, or IN.}
#'   \item{election_year}{Integer. Election year for candidates, NA for India.}
#'   \item{first_name}{Character. First token of the candidate name or the
#'     published Naampy lookup spelling.}
#'   \item{name_key}{Character. Trimmed, case-folded, NFC-normalized first name.
#'     Multiple observed spellings may share a key.}
#'   \item{female, male}{Integer. Records with each source label.}
#'   \item{female_male_total}{Integer. Sum of female and male counts.
#'     Use this denominator for the share among these labels.}
#'   \item{unknown}{Integer. Records without a recognized label in the
#'     candidate files. NA for India because other labels are unpublished.}
#'   \item{total}{Integer. All candidate records, including unknown.
#'     NA for India.}
#' }
#' @source Tribunal Superior Eleitoral (Brazil), Valmyndigheten (Sweden),
#' and Naampy's pooled lookup from Harvard Dataverse, DOI 10.7910/DVN/WZGJBM.
#' @examples
#' priya <- subset(name_sex_counts, country == "IN" & first_name == "priya")
#' with(priya, female / female_male_total)
"name_sex_counts"
