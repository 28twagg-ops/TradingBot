# Edge lab — evidence, not activity

Updated: 2026-12-05T02:34:09.470157+00:00

All generation marks (including retired): 22; summed virtual P&L: $-56.26
Active marks: 10; virtual P&L: $-6.24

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
| state.json:S05 | -0.30 | 0.24 | 2 |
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
| AAPL/MSFT | REJECT_OR_INSUFFICIENT | -1.13 | -1.82 | -1.62 | 2 |
| SPY/QQQ | REJECT_OR_INSUFFICIENT | 0.67 | 2.75 | 0.15 | 2 |
| BTC-USD/ETH-USD | REJECT_OR_INSUFFICIENT | -2.21 | -12.39 | -3.66 | 6 |

## Separate prospective pair trials

Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.

| Pair | Status | Equity | Long basket | Completed trips |
|---|---|---:|---:|---:|
| AAPL/MSFT | STALE_OR_INCOMPLETE_DATA | — | — | — |
| SPY/QQQ | STALE_OR_INCOMPLETE_DATA | — | — | — |
| BTC-USD/ETH-USD | FORWARD_INDICATIVE_ONLY | 98.93 | 88.11 | 0 |

No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.
