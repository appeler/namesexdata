library(namesexdata)
d <- name_sex_counts
ind <- d$source == "naampy_rolls"
stopifnot(
  nrow(d) == 211732L,
  !anyDuplicated(d[c("source", "election_year", "first_name")]),
  all(d$female >= 0L), all(d$male >= 0L),
  all(d$female_male_total == d$female + d$male),
  all(d$total[!ind] == d$female_male_total[!ind] + d$unknown[!ind]),
  identical(is.na(d$total), ind), identical(is.na(d$unknown), ind),
  identical(is.na(d$election_year), ind),
  all(d$female_male_total[ind] >= 1000L),
  sum(d$total[d$country == "BR"]) == 1758374L,
  sum(d$unknown[d$country == "BR"]) == 545L,
  sum(d$total[d$country == "SE"]) == 198542L,
  sum(d$female_male_total[ind]) == 475541789L
)
priya <- subset(d, country == "IN" & first_name == "priya")
stopifnot(nrow(priya) == 1L, priya$female == 41097L, priya$male == 544L)
dag <- subset(d, country == "SE" & first_name == "Dag")
stopifnot(nrow(dag) == 1L, dag$male == 197L)
