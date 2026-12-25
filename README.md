# Youth startups and creators 2026–2027

[![tests](https://github.com/lunganlungpg/youth-startups-creators/actions/workflows/tests.yml/badge.svg)](https://github.com/lunganlungpg/youth-startups-creators/actions/workflows/tests.yml)

Side jobs, small software firms, creators and startup ideas of young people in 2026–2027, in India and the world, and what they really earn.

![Left: income curve of US creators. Right: the top 10% of creators receive 62% of brand payments, and a lognormal model gives 64%](figures/creator_income.svg)

*The first version of this text said that the median creator earns US$3,000 a year. The income bands in the same text give about US$10,500. The US$3,000 turned out to be per campaign.*

## In short

| figure | check |
| --- | --- |
| 48.7% of US creators earn less than US$10,000 a year, 5.7% more than US$100,000 | confirmed |
| The top 10% of creators receive 62% of brand payments | confirmed |
| The median brand payment is US$3,000 per campaign | corrected |
| 58% of Indian workers have or look for a second job, 40% worldwide | confirmed |
| 70% of small software firms earn less than US$1,000 a month | not checked |

Of the 17 figures in [`data/claims.csv`](data/claims.csv), 8 were confirmed, 1 was corrected and 8 were not checked.

## Read

- **[Text](docs/survey.md)**: the full text with 21 sources
- **[Methods](docs/methods.md)**: the mathematics, step by step
- **[Corrections](docs/corrections.md)**: what was changed and why
- **[Interactive page](docs/index.html)**: search the figures and try the two calculators (download the file and open it in a browser)

## Use the code

Python 3.11 or later, no other packages needed.

```bash
git clone https://github.com/lunganlungpg/youth-startups-creators.git
cd youth-startups-creators
pip install -e .
```

```python
import youthstartups as ys

pay = ys.SkewedIncome.from_median_mean(3000, 11400)
print(f"top 10% receive {pay.top_share(0.1):.0%}")

year = ys.SkewedIncome.from_shares(10_000, 0.487, 100_000, 0.943)
print(f"median creator: about {year.median:,.0f} dollars a year")

print(ys.customers_needed(4200, 29), "customers at 29 dollars,", ys.customers_needed(4200, 199), "at 199")
print(ys.visitors_needed(0.02), "visitors to see a first sale if 2% buy")
```

```text
top 10% receive 64%
median creator: about 10,476 dollars a year
145 customers at 29 dollars, 22 at 199
149 visitors to see a first sale if 2% buy
```

| file | contents |
| --- | --- |
| [`income.py`](src/youthstartups/income.py) | lognormal incomes, share of the top 10% |
| [`business.py`](src/youthstartups/business.py) | customers needed, value of a customer, first sale |
| [`claims.py`](src/youthstartups/claims.py) | reads the table of figures |

The same functions exist in [R](R/functions.R) and [Kotlin](kotlin/src/main/kotlin/youthstartups). All are tested against [the same values](results/reference.csv).

```mermaid
flowchart LR
    T[Text] --> C[data/claims.csv]
    C --> P[Python package]
    P --> K[results/checks.csv]
    P --> F[figures]
    P --> W[docs/index.html]
    P --> V[results/reference.csv]
    V --> R[R]
    V --> J[Kotlin]
```

## Reproduce

```bash
pip install -r requirements.txt && pip install -e ".[dev]"
python scripts/make_results.py    # results and page data
python scripts/make_figures.py
pytest
Rscript R/check.R                 # base R only
cd kotlin && ./gradlew test run   # Java 17 or later
```

To add a figure, add a line to `data/claims.csv` and run the first two scripts again.

## Good to know

This is a desk survey: nobody was interviewed for it. Many figures come from companies with something to sell, and 8 key figures were not checked. Nothing here is financial or medical advice.

## Citation and licence

Cite with [`CITATION.cff`](CITATION.cff). Released under the [MIT licence](LICENSE). The figures quoted belong to the sources named next to them.
