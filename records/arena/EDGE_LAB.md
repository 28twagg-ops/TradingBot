# Edge lab — evidence, not activity

Updated: 2026-12-07T15:29:46.211716+00:00

All generation marks (including retired): 22; summed virtual P&L: $-46.93
Active marks: 10; virtual P&L: $3.10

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
| state.json:S01 | -1.48 | 0.47 | 3 |
| state.json:S02 | +1.57 | 0.26 | 2 |
| state.json:S03 | -1.53 | 0.11 | 3 |
| state.json:S04 | +2.96 | 1.91 | 17 |
| state.json:S05 | -0.62 | 0.39 | 4 |
| state.json:S06 | +1.57 | 0.26 | 2 |
| state.json:S07 | -0.06 | 0.10 | 1 |
| state.json:S08 | +0.00 | 0.00 | 0 |
| state.json:S09 | -0.06 | 0.10 | 1 |
| state.json:S10 | +1.57 | 0.26 | 2 |

## Fixed-pair historical proxies

Equal-dollar long/short, not beta-neutral. 25 bp each side, 8% annual short borrow; stress doubles trading costs. No actual shorts or broker fills.
Cash and exposure-matched long basket benchmarks; no optimization, no untouched holdout.

| Pair | Status | Validation % | Long benchmark % | Stress % | Closed trips |
|---|---|---:|---:|---:|---:|
| AAPL/MSFT | REJECT_OR_INSUFFICIENT | -1.13 | -3.3 | -1.62 | 2 |
| SPY/QQQ | REJECT_OR_INSUFFICIENT | 0.12 | -0.22 | -0.38 | 2 |
| BTC-USD/ETH-USD | REJECT_OR_INSUFFICIENT | -0.61 | -8.61 | -1.84 | 5 |

## Separate prospective pair trials

Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.

| Pair | Status | Equity | Long basket | Completed trips |
|---|---|---:|---:|---:|
| AAPL/MSFT | STALE_OR_INCOMPLETE_DATA | — | — | — |
| SPY/QQQ | STALE_OR_INCOMPLETE_DATA | — | — | — |
| BTC-USD/ETH-USD | FORWARD_INDICATIVE_ONLY | 99.04 | 90.77 | 1 |

No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.
