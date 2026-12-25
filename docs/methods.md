# Methods

How the numbers were tested, with the assumptions behind each formula. The code is in [`src/youthstartups`](../src/youthstartups). The interactive page uses the same formulas.

1. [Skewed incomes](#1-skewed-incomes)
2. [Who gets the money?](#2-who-gets-the-money)
3. [Price and customers](#3-price-and-customers)
4. [Will anyone buy?](#4-will-anyone-buy)
5. [Limits](#5-limits)

## 1. Skewed incomes

Incomes are often close to **lognormal**: $`\ln X`$ is normal with mean $`\mu`$ and standard deviation $`\sigma`$. Two known facts fix the two numbers. From a median $`m`$ and an average $`a > m`$:

```math
\mu = \ln m, \qquad \sigma = \sqrt{2 \ln (a/m)}.
```

From two shares, $`P(X < x_1) = p_1`$ and $`P(X < x_2) = p_2`$, with $`z_i = \Phi^{-1}(p_i)`$:

```math
\sigma = \frac{\ln x_2 - \ln x_1}{z_2 - z_1}, \qquad \mu = \ln x_1 - \sigma z_1.
```

## 2. Who gets the money?

The top fraction $`q`$ of people receives the share

```math
\Phi\!\left( \sigma - \Phi^{-1}(1 - q) \right)
```

of all money.

![Income curve, and shares of the top 10% and top 1%](../figures/creator_income.svg)

*Left: a curve through two reported points, not data on single creators. Right: the model knows only the median (US$3,000) and the average (US$11,400) of brand payments. It gives 64% for the top 10% (reported: 62%) and 24% for the top 1% (reported: 21%).*

The model describes the middle of the distribution. Very high incomes usually follow a heavier tail, so it should not be used for the top 0.1%.

## 3. Price and customers

For a price $`p`$ a month, a gross margin $`m`$ and a constant chance $`c`$ that a customer leaves in a given month:

- customers needed for a monthly revenue $`M`$: $`\lceil M/p \rceil`$
- expected gross profit from one customer: $`p \, m \, (1 + (1-c) + (1-c)^2 + \dots) = p \, m / c`$
- months until the cost $`C`$ of winning a customer is earned back: $`C / (p \, m)`$

![Customers needed for US$4,200 a month](../figures/customers.svg)

*US$4,200 a month is the median of profitable small software firms, according to a company that sells services to them. 70% of all small software firms earn less than US$1,000.*

## 4. Will anyone buy?

If a share $`r`$ of visitors buys, the chance that none of $`n`$ visitors buys is $`(1-r)^n`$. To see at least one sale with 95% certainty, one needs

```math
n = \left\lceil \frac{\ln 0.05}{\ln (1-r)} \right\rceil
```

visitors: 149 if 2% buy. If 149 people came and nobody bought, the true share is probably below 2%. This is a cheap test before building the product.

## 5. Limits

- This is a **desk survey**. It collects what others published. Nobody was interviewed for it.
- Many figures come from companies that sell something related. The source is always named.
- Most reports do not publish their data, so weights, question wording and response rates could not be looked at.
- Firms that failed rarely answer surveys, so the figures on firms are probably too good.
- Nothing here is financial advice.
