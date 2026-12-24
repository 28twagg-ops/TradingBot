# Edge lab — evidence, not activity

Updated: 2026-12-24T23:02:27.630288+00:00

All generation marks (including retired): 26; summed virtual P&L: $-64.42
Active marks: 10; virtual P&L: $7.86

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
| state.json:S01 | +0.12 | 0.25 | 3 |
| state.json:S02 | +0.34 | 1.01 | 8 |
| state.json:S03 | +2.71 | 0.56 | 5 |
| state.json:S04 | +4.59 | 2.25 | 20 |
| state.json:S05 | +0.13 | 0.80 | 10 |
| state.json:S06 | +0.34 | 1.01 | 8 |
| state.json:S07 | -3.80 | 1.40 | 17 |
| state.json:S08 | +0.00 | 0.00 | 0 |
| state.json:S09 | +2.58 | 0.53 | 5 |
| state.json:S10 | +0.06 | 1.11 | 8 |

## Fixed-pair historical proxies

Equal-dollar long/short, not beta-neutral. 25 bp each side, 8% annual short borrow; stress doubles trading costs. No actual shorts or broker fills.
Cash and exposure-matched long basket benchmarks; no optimization, no untouched holdout.

| Pair | Status | Validation % | Long benchmark % | Stress % | Closed trips |
|---|---|---:|---:|---:|---:|
| AAPL/MSFT | REJECT_OR_INSUFFICIENT | -0.32 | 1.93 | -0.58 | 1 |
| SPY/QQQ | REJECT_OR_INSUFFICIENT | -0.7 | 2.03 | -0.95 | 1 |
| BTC-USD/ETH-USD | REJECT_OR_INSUFFICIENT | -2.09 | 5.21 | -3.8 | 7 |

## Separate prospective pair trials

Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.

| Pair | Status | Equity | Long basket | Completed trips |
|---|---|---:|---:|---:|
| AAPL/MSFT | STALE_OR_INCOMPLETE_DATA | — | — | — |
| SPY/QQQ | STALE_OR_INCOMPLETE_DATA | — | — | — |
| BTC-USD/ETH-USD | FORWARD_INDICATIVE_ONLY | 96.13 | 93.04 | 4 |

No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.
