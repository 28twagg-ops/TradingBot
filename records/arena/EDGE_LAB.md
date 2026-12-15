# Edge lab — evidence, not activity

Updated: 2026-12-15T11:33:39.171060+00:00

All generation marks (including retired): 22; summed virtual P&L: $-64.28
Active marks: 10; virtual P&L: $-14.26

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
| state.json:S03 | -1.13 | 0.40 | 8 |
| state.json:S04 | +4.76 | 1.99 | 18 |
| state.json:S05 | -3.33 | 0.96 | 9 |
| state.json:S06 | +0.28 | 0.54 | 4 |
| state.json:S07 | -1.83 | 0.55 | 5 |
| state.json:S08 | +0.00 | 0.00 | 0 |
| state.json:S09 | -2.41 | 0.62 | 5 |
| state.json:S10 | +0.28 | 0.54 | 4 |

## Fixed-pair historical proxies

Equal-dollar long/short, not beta-neutral. 25 bp each side, 8% annual short borrow; stress doubles trading costs. No actual shorts or broker fills.
Cash and exposure-matched long basket benchmarks; no optimization, no untouched holdout.

| Pair | Status | Validation % | Long benchmark % | Stress % | Closed trips |
|---|---|---:|---:|---:|---:|
| AAPL/MSFT | REJECT_OR_INSUFFICIENT | -0.39 | -4.02 | -0.64 | 1 |
| SPY/QQQ | REJECT_OR_INSUFFICIENT | -0.11 | -2.99 | -0.36 | 1 |
| BTC-USD/ETH-USD | REJECT_OR_INSUFFICIENT | 0.19 | -1.7 | -0.8 | 4 |

## Separate prospective pair trials

Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.

| Pair | Status | Equity | Long basket | Completed trips |
|---|---|---:|---:|---:|
| AAPL/MSFT | STALE_OR_INCOMPLETE_DATA | — | — | — |
| SPY/QQQ | STALE_OR_INCOMPLETE_DATA | — | — | — |
| BTC-USD/ETH-USD | FORWARD_INDICATIVE_ONLY | 99.09 | 89.28 | 1 |

No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.
