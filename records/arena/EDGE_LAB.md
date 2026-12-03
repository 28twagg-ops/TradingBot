# Edge lab — evidence, not activity

Updated: 2026-12-03T16:41:42.840911+00:00

All generation marks (including retired): 22; summed virtual P&L: $-50.56
Active marks: 10; virtual P&L: $-0.53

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
| state.json:S01 | -1.39 | 0.31 | 2 |
| state.json:S02 | +0.00 | 0.00 | 0 |
| state.json:S03 | +0.00 | 0.00 | 0 |
| state.json:S04 | +1.12 | 1.75 | 15 |
| state.json:S05 | +0.77 | 0.16 | 1 |
| state.json:S06 | +0.00 | 0.00 | 0 |
| state.json:S07 | +0.00 | 0.00 | 0 |
| state.json:S08 | +0.00 | 0.00 | 0 |
| state.json:S09 | +0.00 | 0.00 | 0 |
| state.json:S10 | +0.00 | 0.00 | 0 |

## Fixed-pair historical proxies

Equal-dollar long/short, not beta-neutral. 25 bp each side, 8% annual short borrow; stress doubles trading costs. No actual shorts or broker fills.
Cash and exposure-matched long basket benchmarks; no optimization, no untouched holdout.

| Pair | Status | Validation % | Long benchmark % | Stress % | Closed trips |
|---|---|---:|---:|---:|---:|
| AAPL/MSFT | REJECT_OR_INSUFFICIENT | -0.85 | -2.87 | -1.1 | 1 |
| SPY/QQQ | REJECT_OR_INSUFFICIENT | 0.56 | 0.43 | 0.05 | 2 |
| BTC-USD/ETH-USD | REJECT_OR_INSUFFICIENT | -0.68 | -3.23 | -1.92 | 5 |

## Separate prospective pair trials

Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.

| Pair | Status | Equity | Long basket | Completed trips |
|---|---|---:|---:|---:|
| AAPL/MSFT | FORWARD_INDICATIVE_ONLY | 100.0 | 99.75 | 0 |
| SPY/QQQ | FORWARD_INDICATIVE_ONLY | 100.0 | 99.75 | 0 |
| BTC-USD/ETH-USD | FORWARD_INDICATIVE_ONLY | 100.0 | 96.48 | 0 |

No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.
