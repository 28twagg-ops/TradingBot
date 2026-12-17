# Edge lab — evidence, not activity

Updated: 2026-12-17T23:45:28.788752+00:00

All generation marks (including retired): 24; summed virtual P&L: $-63.67
Active marks: 10; virtual P&L: $-0.98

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
| state.json:S01 | -2.61 | 0.72 | 5 |
| state.json:S02 | +0.28 | 0.54 | 4 |
| state.json:S03 | +1.59 | 0.08 | 1 |
| state.json:S04 | +4.76 | 1.99 | 18 |
| state.json:S05 | +0.46 | 0.16 | 1 |
| state.json:S06 | +0.28 | 0.54 | 4 |
| state.json:S07 | -3.44 | 0.70 | 7 |
| state.json:S08 | +0.00 | 0.00 | 0 |
| state.json:S09 | -4.79 | 0.92 | 7 |
| state.json:S10 | +0.28 | 0.54 | 4 |

## Fixed-pair historical proxies

Equal-dollar long/short, not beta-neutral. 25 bp each side, 8% annual short borrow; stress doubles trading costs. No actual shorts or broker fills.
Cash and exposure-matched long basket benchmarks; no optimization, no untouched holdout.

| Pair | Status | Validation % | Long benchmark % | Stress % | Closed trips |
|---|---|---:|---:|---:|---:|
| AAPL/MSFT | REJECT_OR_INSUFFICIENT | -0.13 | -2.16 | -0.38 | 1 |
| SPY/QQQ | REJECT_OR_INSUFFICIENT | -0.75 | 0.69 | -1.01 | 1 |
| BTC-USD/ETH-USD | REJECT_OR_INSUFFICIENT | -0.29 | -0.35 | -2.02 | 7 |

## Separate prospective pair trials

Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.

| Pair | Status | Equity | Long basket | Completed trips |
|---|---|---:|---:|---:|
| AAPL/MSFT | STALE_OR_INCOMPLETE_DATA | — | — | — |
| SPY/QQQ | STALE_OR_INCOMPLETE_DATA | — | — | — |
| BTC-USD/ETH-USD | FORWARD_INDICATIVE_ONLY | 98.27 | 90.72 | 2 |

No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.
