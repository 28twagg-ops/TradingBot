# Edge lab — evidence, not activity

Updated: 2026-12-22T06:52:39.974657+00:00

All generation marks (including retired): 26; summed virtual P&L: $-68.69
Active marks: 10; virtual P&L: $3.59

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
| state.json:S03 | +2.90 | 0.24 | 2 |
| state.json:S04 | +4.76 | 1.99 | 18 |
| state.json:S05 | -0.20 | 0.50 | 6 |
| state.json:S06 | +0.78 | 0.86 | 6 |
| state.json:S07 | -4.06 | 1.13 | 13 |
| state.json:S08 | +0.00 | 0.00 | 0 |
| state.json:S09 | +1.30 | 0.31 | 3 |
| state.json:S10 | +0.78 | 0.86 | 6 |

## Fixed-pair historical proxies

Equal-dollar long/short, not beta-neutral. 25 bp each side, 8% annual short borrow; stress doubles trading costs. No actual shorts or broker fills.
Cash and exposure-matched long basket benchmarks; no optimization, no untouched holdout.

| Pair | Status | Validation % | Long benchmark % | Stress % | Closed trips |
|---|---|---:|---:|---:|---:|
| AAPL/MSFT | REJECT_OR_INSUFFICIENT | -0.25 | -0.89 | -0.5 | 1 |
| SPY/QQQ | REJECT_OR_INSUFFICIENT | -0.7 | 1.08 | -0.95 | 1 |
| BTC-USD/ETH-USD | REJECT_OR_INSUFFICIENT | -1.6 | -2.02 | -3.55 | 8 |

## Separate prospective pair trials

Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.

| Pair | Status | Equity | Long basket | Completed trips |
|---|---|---:|---:|---:|
| AAPL/MSFT | STALE_OR_INCOMPLETE_DATA | — | — | — |
| SPY/QQQ | STALE_OR_INCOMPLETE_DATA | — | — | — |
| BTC-USD/ETH-USD | FORWARD_INDICATIVE_ONLY | 97.1 | 90.15 | 3 |

No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.
