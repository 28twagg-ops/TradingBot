# Edge lab — evidence, not activity

Updated: 2026-12-31T01:09:54.180942+00:00

All generation marks (including retired): 28; summed virtual P&L: $-72.44
Active marks: 10; virtual P&L: $5.04

## Current books: FIFO realized loss attribution

| Book / worker | Net P&L | Allocated fees | Closed slices |
|---|---:|---:|---:|
| ai_state.json:S01 | +0.00 | 0.00 | 0 |
| ai_state.json:S02 | +0.00 | 0.00 | 0 |
| ai_state.json:S03 | +0.00 | 0.00 | 0 |
| ai_state.json:S04 | +0.00 | 0.00 | 0 |
| ai_state.json:S05 | +0.00 | 0.00 | 0 |
| ai_state.json:S06 | +0.00 | 0.00 | 0 |
| ai_state.json:S07 | +0.00 | 0.00 | 0 |
| ai_state.json:S08 | +0.00 | 0.00 | 0 |
| ai_state.json:S09 | +0.00 | 0.00 | 0 |
| ai_state.json:S10 | +0.00 | 0.00 | 0 |
| state.json:S01 | -1.17 | 0.62 | 10 |
| state.json:S02 | -0.59 | 1.28 | 11 |
| state.json:S03 | +3.11 | 0.98 | 8 |
| state.json:S04 | +4.59 | 2.25 | 20 |
| state.json:S05 | -1.59 | 1.24 | 16 |
| state.json:S06 | -0.59 | 1.28 | 11 |
| state.json:S07 | -0.69 | 0.16 | 1 |
| state.json:S08 | +0.62 | 0.38 | 3 |
| state.json:S09 | +0.60 | 1.29 | 11 |
| state.json:S10 | -0.25 | 1.43 | 10 |

## Fixed-pair historical proxies

Equal-dollar long/short, not beta-neutral. 25 bp each side, 8% annual short borrow; stress doubles trading costs. No actual shorts or broker fills.
Cash and exposure-matched long basket benchmarks; no optimization, no untouched holdout.

| Pair | Status | Validation % | Long benchmark % | Stress % | Closed trips |
|---|---|---:|---:|---:|---:|
| AAPL/MSFT | REJECT_OR_INSUFFICIENT | -0.32 | 3.12 | -0.58 | 1 |
| SPY/QQQ | REJECT_OR_INSUFFICIENT | -0.25 | 2.14 | -0.51 | 1 |
| BTC-USD/ETH-USD | REJECT_OR_INSUFFICIENT | -0.62 | 6.28 | -2.12 | 6 |

## Separate prospective pair trials

Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.

| Pair | Status | Equity | Long basket | Completed trips |
|---|---|---:|---:|---:|
| AAPL/MSFT | STALE_OR_INCOMPLETE_DATA | — | — | — |
| SPY/QQQ | STALE_OR_INCOMPLETE_DATA | — | — | — |
| BTC-USD/ETH-USD | FORWARD_INDICATIVE_ONLY | 96.03 | 95.33 | 5 |

No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.
