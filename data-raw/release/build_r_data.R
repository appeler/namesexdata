args <- commandArgs(trailingOnly = TRUE)
stopifnot(length(args) == 2L)
name_sex_counts <- read.csv(
  args[1L], encoding = "UTF-8", na.strings = "", comment.char = "",
  colClasses = c("character", "character", "integer", "character", "character",
                 rep("integer", 5L)), stringsAsFactors = FALSE
)
stopifnot(
  !anyDuplicated(name_sex_counts[c("source", "election_year", "first_name")]),
  all(name_sex_counts$female_male_total == name_sex_counts$female + name_sex_counts$male),
  identical(is.na(name_sex_counts$total), name_sex_counts$country == "IN")
)
save(name_sex_counts, file = args[2L], version = 2, compress = "xz")
copy <- new.env()
load(args[2L], envir = copy)
stopifnot(identical(name_sex_counts, copy$name_sex_counts))
