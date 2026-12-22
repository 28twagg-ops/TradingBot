# Edge lab — evidence, not activity

Updated: 2026-12-22T16:00:22.736614+00:00

All generation marks (including retired): 26; summed virtual P&L: $-68.20
Active marks: 10; virtual P&L: $4.08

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
| state.json:S01 | +0.00 | 0.00 | 0 |
| state.json:S02 | +0.78 | 0.86 | 6 |
| state.json:S03 | +2.30 | 0.40 | 3 |
| state.json:S04 | +3.88 | 2.15 | 19 |
| state.json:S05 | -0.01 | 0.53 | 7 |
| state.json:S06 | +0.78 | 0.86 | 6 |
| state.json:S07 | -3.93 | 1.15 | 14 |
| state.json:S08 | +0.00 | 0.00 | 0 |
| state.json:S09 | +1.30 | 0.31 | 3 |
| state.json:S10 | +0.78 | 0.86 | 6 |

## Fixed-pair historical proxies

Equal-dollar long/short, not beta-neutral. 25 bp each side, 8% annual short borrow; stress doubles trading costs. No actual shorts or broker fills.
Cash and exposure-matched long basket benchmarks; no optimization, no untouched holdout.

| Pair | Status | Validation % | Long benchmark % | Stress % | Closed trips |
|---|---|---:|---:|---:|---:|
| AAPL/MSFT | REJECT_OR_INSUFFICIENT | -0.24 | -0.16 | -0.49 | 1 |
| SPY/QQQ | REJECT_OR_INSUFFICIENT | -0.7 | 1.16 | -0.95 | 1 |
| BTC-USD/ETH-USD | REJECT_OR_INSUFFICIENT | -1.46 | -1.62 | -3.17 | 7 |

## Separate prospective pair trials

Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.

| Pair | Status | Equity | Long basket | Completed trips |
|---|---|---:|---:|---:|
| AAPL/MSFT | FORWARD_INDICATIVE_ONLY | 99.13 | 99.38 | 1 |
| SPY/QQQ | FORWARD_INDICATIVE_ONLY | 100.06 | 99.28 | 0 |
| BTC-USD/ETH-USD | FORWARD_INDICATIVE_ONLY | 96.95 | 90.63 | 3 |

No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.
