# Daily Slippage Watch
*Updated: 2026-12-04 23:37 UTC*

Tracks **stop P&L** (position loss vs entry) vs **execution slippage** (fill vs limit). Target: stops near -0.5% trigger when no overnight gap.

| Day | Stops | Mean stop | Overshoot vs -0.5% | Within -1% | SELL slip | Status |
|-----|-------|-----------|---------------------|------------|-----------|--------|
| 2026-12-04 | 3 | -2.19% | -1.69pp | 1/3 | -0.0282% | **ALERT** |
| 2026-12-03 | 1 | -0.62% | -0.12pp | 1/1 | -0.0282% | **OK** |
| 2026-12-02 | 3 | -0.63% | -0.13pp | 3/3 | -0.0282% | **OK** |
| 2026-11-30 | 2 | -0.70% | -0.20pp | 2/2 | -0.0282% | **OK** |
| 2026-11-27 | 3 | -0.56% | -0.06pp | 3/3 | -0.0282% | **OK** |
| 2026-11-25 | 1 | -0.50% | +0.00pp | 1/1 | -0.0282% | **OK** |
| 2026-11-24 | 2 | -2.91% | -2.41pp | 1/2 | -0.0282% | **ALERT** |
| 2026-11-23 | 5 | -1.13% | -0.63pp | 3/5 | -0.0282% | **WATCH** |

## Today (2026-12-04) detail

- Stop count: **3**
- Mean stop P&L: **-2.19%** (overshoot -1.69pp)
- Within -1.0%: 1/3
- Worst: HOOD -3.1%, SNDK -3.0%, IDCC -0.5%
- Stop execution methods:
  - `market_urgent_full`: 3

## Historical baseline (all logs)
- Stop samples: 577
- Mean stop P&L: -1.27%
- Mean overshoot: -0.77pp

**Alert** if overshoot < -0.8pp or mean stop < -1.2%. **OK** if overshoot > -0.5pp and mean stop > -0.9%.
