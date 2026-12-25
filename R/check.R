# Compare the R functions with results/reference.csv.
# Run from the root of the repository: Rscript R/check.R

source("R/functions.R")
functions <- list(
  top_share = function(m, a, q) top_share(income_from_median_mean(m, a), q),
  median_from_shares = function(...) exp(income_from_shares(...)$mu),
  customers_needed = customers_needed,
  lifetime_value = lifetime_value,
  payback_months = payback_months,
  visitors_needed = visitors_needed
)
ref <- read.csv("results/reference.csv")
stopifnot(setequal(unique(ref$`function.`), names(functions)))
for (i in seq_len(nrow(ref))) {
  args <- as.list(as.numeric(strsplit(ref$arguments[i], " ")[[1]]))
  got <- do.call(functions[[ref$`function.`[i]]], args)
  if (abs(got - ref$value[i]) > 1e-9 * max(1, abs(ref$value[i]))) {
    stop("row ", i, ": ", ref$`function.`[i], " gave ", got)
  }
}

cat("R agrees with all", nrow(ref), "reference values\n")
