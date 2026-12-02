# Daily Slippage Watch
*Updated: 2026-12-02 23:42 UTC*

Tracks **stop P&L** (position loss vs entry) vs **execution slippage** (fill vs limit). Target: stops near -0.5% trigger when no overnight gap.

| Day | Stops | Mean stop | Overshoot vs -0.5% | Within -1% | SELL slip | Status |
|-----|-------|-----------|---------------------|------------|-----------|--------|
| 2026-12-02 | 3 | -0.63% | -0.13pp | 3/3 | -0.0283% | **OK** |
| 2026-11-30 | 2 | -0.70% | -0.20pp | 2/2 | -0.0283% | **OK** |
| 2026-11-27 | 3 | -0.56% | -0.06pp | 3/3 | -0.0283% | **OK** |
| 2026-11-25 | 1 | -0.50% | +0.00pp | 1/1 | -0.0283% | **OK** |
| 2026-11-24 | 2 | -2.91% | -2.41pp | 1/2 | -0.0283% | **ALERT** |
| 2026-11-23 | 5 | -1.13% | -0.63pp | 3/5 | -0.0283% | **WATCH** |
| 2026-11-20 | 4 | -0.67% | -0.17pp | 4/4 | -0.0283% | **OK** |
| 2026-11-19 | 4 | -1.15% | -0.65pp | 2/4 | -0.0283% | **WATCH** |

## Today (2026-12-02) detail

- Stop count: **3**
- Mean stop P&L: **-0.63%** (overshoot -0.13pp)
- Within -1.0%: 3/3
- Worst: AME -0.8%, SNDK -0.6%, DAL -0.5%
- Stop execution methods:
  - `market_urgent_full`: 3

## Historical baseline (all logs)
- Stop samples: 573
- Mean stop P&L: -1.27%
- Mean overshoot: -0.77pp

**Alert** if overshoot < -0.8pp or mean stop < -1.2%. **OK** if overshoot > -0.5pp and mean stop > -0.9%.
