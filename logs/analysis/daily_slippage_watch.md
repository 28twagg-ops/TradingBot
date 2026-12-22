# Daily Slippage Watch
*Updated: 2026-12-22 22:08 UTC*

Tracks **stop P&L** (position loss vs entry) vs **execution slippage** (fill vs limit). Target: stops near -0.5% trigger when no overnight gap.

| Day | Stops | Mean stop | Overshoot vs -0.5% | Within -1% | SELL slip | Status |
|-----|-------|-----------|---------------------|------------|-----------|--------|
| 2026-12-22 | 2 | -0.55% | -0.05pp | 2/2 | -0.0278% | **OK** |
| 2026-12-17 | 3 | -0.73% | -0.23pp | 2/3 | -0.0278% | **OK** |
| 2026-12-16 | 2 | -1.31% | -0.81pp | 1/2 | -0.0278% | **ALERT** |
| 2026-12-15 | 3 | -0.62% | -0.12pp | 3/3 | -0.0278% | **OK** |
| 2026-12-14 | 2 | -0.76% | -0.26pp | 2/2 | -0.0278% | **OK** |
| 2026-12-11 | 1 | -0.63% | -0.13pp | 1/1 | -0.0278% | **OK** |
| 2026-12-10 | 1 | -0.71% | -0.21pp | 1/1 | -0.0278% | **OK** |
| 2026-12-09 | 2 | -0.61% | -0.12pp | 2/2 | -0.0278% | **OK** |

## Today (2026-12-22) detail

- Stop count: **2**
- Mean stop P&L: **-0.55%** (overshoot -0.05pp)
- Within -1.0%: 2/2
- Worst: CL -0.6%, EMR -0.5%
- Stop execution methods:
  - `market_urgent_full`: 2

## Historical baseline (all logs)
- Stop samples: 598
- Mean stop P&L: -1.25%
- Mean overshoot: -0.75pp

**Alert** if overshoot < -0.8pp or mean stop < -1.2%. **OK** if overshoot > -0.5pp and mean stop > -0.9%.
