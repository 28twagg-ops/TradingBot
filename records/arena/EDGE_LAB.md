# Edge lab — evidence, not activity

Updated: 2027-01-02T06:22:26.331844+00:00

All generation marks (including retired): 31; summed virtual P&L: $-89.96
Active marks: 10; virtual P&L: $-6.22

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
| state.json:S01 | -2.63 | 0.79 | 13 |
| state.json:S02 | +0.00 | 0.00 | 0 |
| state.json:S03 | +3.11 | 0.98 | 8 |
| state.json:S04 | +4.59 | 2.25 | 20 |
| state.json:S05 | -4.22 | 1.66 | 20 |
| state.json:S06 | +0.00 | 0.00 | 0 |
| state.json:S07 | -2.81 | 0.41 | 3 |
| state.json:S08 | +0.62 | 0.38 | 3 |
| state.json:S09 | -1.55 | 1.54 | 13 |
| state.json:S10 | +0.00 | 0.00 | 0 |

## Fixed-pair historical proxies

Equal-dollar long/short, not beta-neutral. 25 bp each side, 8% annual short borrow; stress doubles trading costs. No actual shorts or broker fills.
Cash and exposure-matched long basket benchmarks; no optimization, no untouched holdout.

| Pair | Status | Validation % | Long benchmark % | Stress % | Closed trips |
|---|---|---:|---:|---:|---:|
| AAPL/MSFT | REJECT_OR_INSUFFICIENT | -0.01 | 1.36 | -0.26 | 1 |
| SPY/QQQ | REJECT_OR_INSUFFICIENT | 0.05 | -0.3 | -0.2 | 1 |
| BTC-USD/ETH-USD | REJECT_OR_INSUFFICIENT | -0.47 | -1.78 | -1.95 | 6 |

## Separate prospective pair trials

Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.

| Pair | Status | Equity | Long basket | Completed trips |
|---|---|---:|---:|---:|
| AAPL/MSFT | STALE_OR_INCOMPLETE_DATA | — | — | — |
| SPY/QQQ | STALE_OR_INCOMPLETE_DATA | — | — | — |
| BTC-USD/ETH-USD | FORWARD_INDICATIVE_ONLY | 95.98 | 91.97 | 6 |

No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.
