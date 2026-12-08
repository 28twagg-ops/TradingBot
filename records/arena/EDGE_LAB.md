# Edge lab — evidence, not activity

Updated: 2026-12-08T05:07:56.009596+00:00

All generation marks (including retired): 22; summed virtual P&L: $-48.73
Active marks: 10; virtual P&L: $1.30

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
| state.json:S03 | -1.53 | 0.11 | 3 |
| state.json:S04 | +2.96 | 1.91 | 17 |
| state.json:S05 | -0.92 | 0.45 | 5 |
| state.json:S06 | +0.93 | 0.38 | 3 |
| state.json:S07 | -0.18 | 0.15 | 2 |
| state.json:S08 | +0.00 | 0.00 | 0 |
| state.json:S09 | -0.18 | 0.15 | 2 |
| state.json:S10 | +0.93 | 0.38 | 3 |

## Fixed-pair historical proxies

Equal-dollar long/short, not beta-neutral. 25 bp each side, 8% annual short borrow; stress doubles trading costs. No actual shorts or broker fills.
Cash and exposure-matched long basket benchmarks; no optimization, no untouched holdout.

| Pair | Status | Validation % | Long benchmark % | Stress % | Closed trips |
|---|---|---:|---:|---:|---:|
| AAPL/MSFT | REJECT_OR_INSUFFICIENT | -0.94 | -2.32 | -1.43 | 2 |
| SPY/QQQ | REJECT_OR_INSUFFICIENT | 0.42 | -0.7 | 0.16 | 1 |
| BTC-USD/ETH-USD | REJECT_OR_INSUFFICIENT | -0.64 | -8.13 | -1.86 | 5 |

## Separate prospective pair trials

Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.

| Pair | Status | Equity | Long basket | Completed trips |
|---|---|---:|---:|---:|
| AAPL/MSFT | STALE_OR_INCOMPLETE_DATA | — | — | — |
| SPY/QQQ | STALE_OR_INCOMPLETE_DATA | — | — | — |
| BTC-USD/ETH-USD | FORWARD_INDICATIVE_ONLY | 99.04 | 90.98 | 1 |

No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.
