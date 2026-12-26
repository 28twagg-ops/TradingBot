# Edge lab — evidence, not activity

Updated: 2026-12-26T06:00:03.369877+00:00

All generation marks (including retired): 26; summed virtual P&L: $-64.81
Active marks: 10; virtual P&L: $7.48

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
| state.json:S01 | -0.27 | 0.37 | 5 |
| state.json:S02 | +0.61 | 1.11 | 9 |
| state.json:S03 | +2.71 | 0.56 | 5 |
| state.json:S04 | +4.59 | 2.25 | 20 |
| state.json:S05 | -0.26 | 0.88 | 11 |
| state.json:S06 | +0.61 | 1.11 | 9 |
| state.json:S07 | -4.17 | 1.48 | 18 |
| state.json:S08 | +0.00 | 0.00 | 0 |
| state.json:S09 | +2.65 | 0.72 | 7 |
| state.json:S10 | +0.50 | 1.27 | 9 |

## Fixed-pair historical proxies

Equal-dollar long/short, not beta-neutral. 25 bp each side, 8% annual short borrow; stress doubles trading costs. No actual shorts or broker fills.
Cash and exposure-matched long basket benchmarks; no optimization, no untouched holdout.

| Pair | Status | Validation % | Long benchmark % | Stress % | Closed trips |
|---|---|---:|---:|---:|---:|
| AAPL/MSFT | REJECT_OR_INSUFFICIENT | -0.32 | 1.6 | -0.58 | 1 |
| SPY/QQQ | REJECT_OR_INSUFFICIENT | -0.7 | 2.6 | -0.95 | 1 |
| BTC-USD/ETH-USD | REJECT_OR_INSUFFICIENT | -2.12 | 3.77 | -3.35 | 5 |

## Separate prospective pair trials

Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.

| Pair | Status | Equity | Long basket | Completed trips |
|---|---|---:|---:|---:|
| AAPL/MSFT | STALE_OR_INCOMPLETE_DATA | — | — | — |
| SPY/QQQ | STALE_OR_INCOMPLETE_DATA | — | — | — |
| BTC-USD/ETH-USD | FORWARD_INDICATIVE_ONLY | 96.12 | 93.42 | 5 |

No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.
