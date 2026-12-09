# Edge lab — evidence, not activity

Updated: 2026-12-09T21:07:30.300385+00:00

All generation marks (including retired): 22; summed virtual P&L: $-47.82
Active marks: 10; virtual P&L: $2.20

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
| state.json:S01 | -1.97 | 0.56 | 4 |
| state.json:S02 | +0.93 | 0.38 | 3 |
| state.json:S03 | -0.32 | 0.23 | 5 |
| state.json:S04 | +4.76 | 1.99 | 18 |
| state.json:S05 | -0.75 | 0.61 | 6 |
| state.json:S06 | +0.93 | 0.38 | 3 |
| state.json:S07 | -0.02 | 0.31 | 3 |
| state.json:S08 | +0.00 | 0.00 | 0 |
| state.json:S09 | -0.02 | 0.31 | 3 |
| state.json:S10 | +0.93 | 0.38 | 3 |

## Fixed-pair historical proxies

Equal-dollar long/short, not beta-neutral. 25 bp each side, 8% annual short borrow; stress doubles trading costs. No actual shorts or broker fills.
Cash and exposure-matched long basket benchmarks; no optimization, no untouched holdout.

| Pair | Status | Validation % | Long benchmark % | Stress % | Closed trips |
|---|---|---:|---:|---:|---:|
| AAPL/MSFT | REJECT_OR_INSUFFICIENT | -0.26 | -2.67 | -0.76 | 2 |
| SPY/QQQ | REJECT_OR_INSUFFICIENT | 0.0 | 0.08 | 0.0 | 0 |
| BTC-USD/ETH-USD | REJECT_OR_INSUFFICIENT | -0.53 | -6.4 | -1.76 | 5 |

## Separate prospective pair trials

Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.

| Pair | Status | Equity | Long basket | Completed trips |
|---|---|---:|---:|---:|
| AAPL/MSFT | FORWARD_INDICATIVE_ONLY | 99.13 | 99.3 | 1 |
| SPY/QQQ | FORWARD_INDICATIVE_ONLY | 100.0 | 97.92 | 0 |
| BTC-USD/ETH-USD | FORWARD_INDICATIVE_ONLY | 99.04 | 93.04 | 1 |

No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.
