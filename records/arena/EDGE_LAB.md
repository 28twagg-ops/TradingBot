# Edge lab — evidence, not activity

Updated: 2026-12-28T19:09:28.057738+00:00

All generation marks (including retired): 27; summed virtual P&L: $-69.01
Active marks: 10; virtual P&L: $3.27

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
| state.json:S01 | -0.69 | 0.55 | 8 |
| state.json:S02 | +0.16 | 1.20 | 10 |
| state.json:S03 | +2.93 | 0.72 | 6 |
| state.json:S04 | +4.59 | 2.25 | 20 |
| state.json:S05 | -0.65 | 1.07 | 14 |
| state.json:S06 | +0.16 | 1.20 | 10 |
| state.json:S07 | -4.53 | 1.66 | 21 |
| state.json:S08 | +0.00 | 0.00 | 0 |
| state.json:S09 | +2.05 | 0.97 | 9 |
| state.json:S10 | -0.25 | 1.43 | 10 |

## Fixed-pair historical proxies

Equal-dollar long/short, not beta-neutral. 25 bp each side, 8% annual short borrow; stress doubles trading costs. No actual shorts or broker fills.
Cash and exposure-matched long basket benchmarks; no optimization, no untouched holdout.

| Pair | Status | Validation % | Long benchmark % | Stress % | Closed trips |
|---|---|---:|---:|---:|---:|
| AAPL/MSFT | REJECT_OR_INSUFFICIENT | -0.32 | 2.59 | -0.58 | 1 |
| SPY/QQQ | REJECT_OR_INSUFFICIENT | -0.38 | 2.58 | -0.64 | 1 |
| BTC-USD/ETH-USD | REJECT_OR_INSUFFICIENT | -1.19 | 0.07 | -2.91 | 7 |

## Separate prospective pair trials

Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.

| Pair | Status | Equity | Long basket | Completed trips |
|---|---|---:|---:|---:|
| AAPL/MSFT | FORWARD_INDICATIVE_ONLY | 99.13 | 99.58 | 1 |
| SPY/QQQ | FORWARD_INDICATIVE_ONLY | 100.06 | 99.87 | 1 |
| BTC-USD/ETH-USD | FORWARD_INDICATIVE_ONLY | 96.12 | 92.86 | 5 |

No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.
