# Edge lab — evidence, not activity

Updated: 2026-12-29T21:20:30.856890+00:00

All generation marks (including retired): 28; summed virtual P&L: $-71.67
Active marks: 10; virtual P&L: $5.80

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
| state.json:S01 | -0.90 | 0.60 | 9 |
| state.json:S02 | +0.16 | 1.20 | 10 |
| state.json:S03 | +3.23 | 0.88 | 7 |
| state.json:S04 | +4.59 | 2.25 | 20 |
| state.json:S05 | -1.29 | 1.20 | 15 |
| state.json:S06 | +0.16 | 1.20 | 10 |
| state.json:S07 | +0.00 | 0.00 | 0 |
| state.json:S08 | +0.30 | 0.16 | 1 |
| state.json:S09 | +1.29 | 1.13 | 10 |
| state.json:S10 | -0.25 | 1.43 | 10 |

## Fixed-pair historical proxies

Equal-dollar long/short, not beta-neutral. 25 bp each side, 8% annual short borrow; stress doubles trading costs. No actual shorts or broker fills.
Cash and exposure-matched long basket benchmarks; no optimization, no untouched holdout.

| Pair | Status | Validation % | Long benchmark % | Stress % | Closed trips |
|---|---|---:|---:|---:|---:|
| AAPL/MSFT | REJECT_OR_INSUFFICIENT | -0.32 | 2.95 | -0.58 | 1 |
| SPY/QQQ | REJECT_OR_INSUFFICIENT | -0.38 | 3.05 | -0.64 | 1 |
| BTC-USD/ETH-USD | REJECT_OR_INSUFFICIENT | -1.02 | 0.96 | -2.51 | 6 |

## Separate prospective pair trials

Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.

| Pair | Status | Equity | Long basket | Completed trips |
|---|---|---:|---:|---:|
| AAPL/MSFT | FORWARD_INDICATIVE_ONLY | 99.13 | 99.28 | 1 |
| SPY/QQQ | FORWARD_INDICATIVE_ONLY | 100.06 | 99.74 | 1 |
| BTC-USD/ETH-USD | FORWARD_INDICATIVE_ONLY | 96.12 | 92.55 | 5 |

No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.
