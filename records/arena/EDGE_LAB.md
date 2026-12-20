# Edge lab — evidence, not activity

Updated: 2026-12-20T08:17:55.616849+00:00

All generation marks (including retired): 25; summed virtual P&L: $-58.11
Active marks: 10; virtual P&L: $10.27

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
| state.json:S02 | +2.10 | 0.70 | 5 |
| state.json:S03 | +2.90 | 0.24 | 2 |
| state.json:S04 | +4.76 | 1.99 | 18 |
| state.json:S05 | +0.49 | 0.42 | 5 |
| state.json:S06 | +2.10 | 0.70 | 5 |
| state.json:S07 | -3.36 | 1.05 | 12 |
| state.json:S08 | +0.00 | 0.00 | 0 |
| state.json:S09 | +1.40 | 0.26 | 2 |
| state.json:S10 | +2.10 | 0.70 | 5 |

## Fixed-pair historical proxies

Equal-dollar long/short, not beta-neutral. 25 bp each side, 8% annual short borrow; stress doubles trading costs. No actual shorts or broker fills.
Cash and exposure-matched long basket benchmarks; no optimization, no untouched holdout.

| Pair | Status | Validation % | Long benchmark % | Stress % | Closed trips |
|---|---|---:|---:|---:|---:|
| AAPL/MSFT | REJECT_OR_INSUFFICIENT | -0.18 | -2.17 | -0.44 | 1 |
| SPY/QQQ | REJECT_OR_INSUFFICIENT | -0.87 | 1.12 | -1.12 | 1 |
| BTC-USD/ETH-USD | REJECT_OR_INSUFFICIENT | -1.16 | 1.58 | -2.39 | 5 |

## Separate prospective pair trials

Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.

| Pair | Status | Equity | Long basket | Completed trips |
|---|---|---:|---:|---:|
| AAPL/MSFT | STALE_OR_INCOMPLETE_DATA | — | — | — |
| SPY/QQQ | STALE_OR_INCOMPLETE_DATA | — | — | — |
| BTC-USD/ETH-USD | FORWARD_INDICATIVE_ONLY | 97.42 | 92.23 | 2 |

No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.
