# Daily Slippage Watch
*Updated: 2026-12-09 21:57 UTC*

Tracks **stop P&L** (position loss vs entry) vs **execution slippage** (fill vs limit). Target: stops near -0.5% trigger when no overnight gap.

| Day | Stops | Mean stop | Overshoot vs -0.5% | Within -1% | SELL slip | Status |
|-----|-------|-----------|---------------------|------------|-----------|--------|
| 2026-12-09 | 2 | -0.61% | -0.12pp | 2/2 | -0.0281% | **OK** |
| 2026-12-08 | 2 | -0.54% | -0.04pp | 2/2 | -0.0281% | **OK** |
| 2026-12-07 | 3 | -0.65% | -0.15pp | 3/3 | -0.0281% | **OK** |
| 2026-12-04 | 3 | -2.19% | -1.69pp | 1/3 | -0.0281% | **ALERT** |
| 2026-12-03 | 1 | -0.62% | -0.12pp | 1/1 | -0.0281% | **OK** |
| 2026-12-02 | 3 | -0.63% | -0.13pp | 3/3 | -0.0281% | **OK** |
| 2026-11-30 | 2 | -0.70% | -0.20pp | 2/2 | -0.0281% | **OK** |
| 2026-11-27 | 3 | -0.56% | -0.06pp | 3/3 | -0.0281% | **OK** |

## Today (2026-12-09) detail

- Stop count: **2**
- Mean stop P&L: **-0.61%** (overshoot -0.12pp)
- Within -1.0%: 2/2
- Worst: XYZ -0.7%, AMCR -0.6%
- Stop execution methods:
  - `market_urgent_full`: 2

## Historical baseline (all logs)
- Stop samples: 584
- Mean stop P&L: -1.27%
- Mean overshoot: -0.77pp

**Alert** if overshoot < -0.8pp or mean stop < -1.2%. **OK** if overshoot > -0.5pp and mean stop > -0.9%.
