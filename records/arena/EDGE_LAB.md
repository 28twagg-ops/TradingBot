# Edge lab — evidence, not activity

Updated: 2026-12-23T02:26:37.834957+00:00

All generation marks (including retired): 26; summed virtual P&L: $-66.02
Active marks: 10; virtual P&L: $6.26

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
| state.json:S03 | +2.71 | 0.56 | 5 |
| state.json:S04 | +4.59 | 2.25 | 20 |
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
| AAPL/MSFT | REJECT_OR_INSUFFICIENT | -0.29 | 0.2 | -0.54 | 1 |
| SPY/QQQ | REJECT_OR_INSUFFICIENT | -0.7 | 1.59 | -0.95 | 1 |
| BTC-USD/ETH-USD | REJECT_OR_INSUFFICIENT | -1.41 | 0.7 | -3.12 | 7 |

## Separate prospective pair trials

Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.

| Pair | Status | Equity | Long basket | Completed trips |
|---|---|---:|---:|---:|
| AAPL/MSFT | STALE_OR_INCOMPLETE_DATA | — | — | — |
| SPY/QQQ | STALE_OR_INCOMPLETE_DATA | — | — | — |
| BTC-USD/ETH-USD | FORWARD_INDICATIVE_ONLY | 96.83 | 92.09 | 3 |

No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.
