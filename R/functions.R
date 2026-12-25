# The same functions as the Python package, in base R.

# Lognormal incomes: a list with mu and sigma
income_from_shares <- function(x1, below1, x2, below2) {
  z <- qnorm(c(below1, below2))
  sigma <- log(x2 / x1) / diff(z)
  list(mu = log(x1) - sigma * z[1], sigma = sigma)
}

income_from_median_mean <- function(median, mean) {
  stopifnot(0 < median, median < mean)
  list(mu = log(median), sigma = sqrt(2 * log(mean / median)))
}

top_share <- function(income, q) pnorm(income$sigma - qnorm(1 - q))

customers_needed <- function(monthly_revenue, price) ceiling(monthly_revenue / price - 1e-9)

lifetime_value <- function(price, gross_margin, monthly_churn) price * gross_margin / monthly_churn

payback_months <- function(acquisition_cost, price, gross_margin) {
  acquisition_cost / (price * gross_margin)
}

# Visitors needed to see at least one sale with this certainty
visitors_needed <- function(rate, certainty = 0.95) {
  ceiling(log(1 - certainty) / log(1 - rate) - 1e-9)
}
