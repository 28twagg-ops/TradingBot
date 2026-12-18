# Edge lab — evidence, not activity

Updated: 2026-12-18T19:02:49.563495+00:00

All generation marks (including retired): 25; summed virtual P&L: $-66.20
Active marks: 10; virtual P&L: $2.19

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
| state.json:S03 | +2.90 | 0.24 | 2 |
| state.json:S04 | +4.76 | 1.99 | 18 |
| state.json:S05 | +0.13 | 0.25 | 2 |
| state.json:S06 | +0.28 | 0.54 | 4 |
| state.json:S07 | -3.72 | 0.88 | 9 |
| state.json:S08 | +0.00 | 0.00 | 0 |
| state.json:S09 | +0.00 | 0.00 | 0 |
| state.json:S10 | +0.28 | 0.54 | 4 |

## Fixed-pair historical proxies

Equal-dollar long/short, not beta-neutral. 25 bp each side, 8% annual short borrow; stress doubles trading costs. No actual shorts or broker fills.
Cash and exposure-matched long basket benchmarks; no optimization, no untouched holdout.

| Pair | Status | Validation % | Long benchmark % | Stress % | Closed trips |
|---|---|---:|---:|---:|---:|
| AAPL/MSFT | REJECT_OR_INSUFFICIENT | 0.06 | -2.39 | -0.19 | 1 |
| SPY/QQQ | REJECT_OR_INSUFFICIENT | -0.83 | 1.0 | -1.08 | 1 |
| BTC-USD/ETH-USD | REJECT_OR_INSUFFICIENT | -0.79 | -2.65 | -2.26 | 6 |

## Separate prospective pair trials

Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.

| Pair | Status | Equity | Long basket | Completed trips |
|---|---|---:|---:|---:|
| AAPL/MSFT | FORWARD_INDICATIVE_ONLY | 99.13 | 98.17 | 1 |
| SPY/QQQ | FORWARD_INDICATIVE_ONLY | 99.75 | 99.45 | 0 |
| BTC-USD/ETH-USD | FORWARD_INDICATIVE_ONLY | 97.86 | 91.03 | 2 |

No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.
