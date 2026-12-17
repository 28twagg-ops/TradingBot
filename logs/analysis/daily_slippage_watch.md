# Daily Slippage Watch
*Updated: 2026-12-17 18:08 UTC*

Tracks **stop P&L** (position loss vs entry) vs **execution slippage** (fill vs limit). Target: stops near -0.5% trigger when no overnight gap.

| Day | Stops | Mean stop | Overshoot vs -0.5% | Within -1% | SELL slip | Status |
|-----|-------|-----------|---------------------|------------|-----------|--------|
| 2026-12-17 | 3 | -0.73% | -0.23pp | 2/3 | -0.0281% | **OK** |
| 2026-12-16 | 2 | -1.31% | -0.81pp | 1/2 | -0.0281% | **ALERT** |
| 2026-12-15 | 3 | -0.62% | -0.12pp | 3/3 | -0.0281% | **OK** |
| 2026-12-14 | 2 | -0.76% | -0.26pp | 2/2 | -0.0281% | **OK** |
| 2026-12-11 | 1 | -0.63% | -0.13pp | 1/1 | -0.0281% | **OK** |
| 2026-12-10 | 1 | -0.71% | -0.21pp | 1/1 | -0.0281% | **OK** |
| 2026-12-09 | 2 | -0.61% | -0.12pp | 2/2 | -0.0281% | **OK** |
| 2026-12-08 | 2 | -0.54% | -0.04pp | 2/2 | -0.0281% | **OK** |
| 2026-12-07 | 3 | -0.65% | -0.15pp | 3/3 | -0.0281% | **OK** |
| 2026-12-04 | 3 | -2.19% | -1.69pp | 1/3 | -0.0281% | **ALERT** |

## Today (2026-12-17) detail

- Stop count: **3**
- Mean stop P&L: **-0.73%** (overshoot -0.23pp)
- Within -1.0%: 2/3
- Worst: FICO -1.4%, CME -0.5%, MMM -0.3%
- Stop execution methods:
  - `market_urgent_full`: 2
  - `limit_fill_position_check_full`: 1

## Historical baseline (all logs)
- Stop samples: 596
- Mean stop P&L: -1.26%
- Mean overshoot: -0.76pp

**Alert** if overshoot < -0.8pp or mean stop < -1.2%. **OK** if overshoot > -0.5pp and mean stop > -0.9%.
