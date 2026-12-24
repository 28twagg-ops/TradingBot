# Edge lab — evidence, not activity

Updated: 2026-12-24T17:24:20.504537+00:00

All generation marks (including retired): 26; summed virtual P&L: $-57.72
Active marks: 10; virtual P&L: $14.56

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
| state.json:S01 | -0.18 | 0.15 | 2 |
| state.json:S02 | +0.75 | 0.95 | 7 |
| state.json:S03 | +2.71 | 0.56 | 5 |
| state.json:S04 | +4.59 | 2.25 | 20 |
| state.json:S05 | -0.21 | 0.69 | 9 |
| state.json:S06 | +0.75 | 0.95 | 7 |
| state.json:S07 | -4.11 | 1.30 | 16 |
| state.json:S08 | +0.00 | 0.00 | 0 |
| state.json:S09 | +2.39 | 0.48 | 4 |
| state.json:S10 | +0.74 | 1.01 | 7 |

## Fixed-pair historical proxies

Equal-dollar long/short, not beta-neutral. 25 bp each side, 8% annual short borrow; stress doubles trading costs. No actual shorts or broker fills.
Cash and exposure-matched long basket benchmarks; no optimization, no untouched holdout.

| Pair | Status | Validation % | Long benchmark % | Stress % | Closed trips |
|---|---|---:|---:|---:|---:|
| AAPL/MSFT | REJECT_OR_INSUFFICIENT | -0.33 | 1.46 | -0.58 | 1 |
| SPY/QQQ | REJECT_OR_INSUFFICIENT | -0.7 | 2.68 | -0.95 | 1 |
| BTC-USD/ETH-USD | REJECT_OR_INSUFFICIENT | -2.01 | 5.34 | -3.48 | 6 |

## Separate prospective pair trials

Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.

| Pair | Status | Equity | Long basket | Completed trips |
|---|---|---:|---:|---:|
| AAPL/MSFT | FORWARD_INDICATIVE_ONLY | 99.13 | 99.53 | 1 |
| SPY/QQQ | FORWARD_INDICATIVE_ONLY | 100.06 | 100.18 | 1 |
| BTC-USD/ETH-USD | FORWARD_INDICATIVE_ONLY | 96.37 | 94.03 | 4 |

No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.
