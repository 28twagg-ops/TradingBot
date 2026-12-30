# Daily Slippage Watch
*Updated: 2026-12-30 20:08 UTC*

Tracks **stop P&L** (position loss vs entry) vs **execution slippage** (fill vs limit). Target: stops near -0.5% trigger when no overnight gap.

| Day | Stops | Mean stop | Overshoot vs -0.5% | Within -1% | SELL slip | Status |
|-----|-------|-----------|---------------------|------------|-----------|--------|
| 2026-12-30 | 3 | -0.64% | -0.14pp | 3/3 | -0.0280% | **OK** |
| 2026-12-22 | 2 | -0.55% | -0.05pp | 2/2 | -0.0280% | **OK** |
| 2026-12-17 | 3 | -0.73% | -0.23pp | 2/3 | -0.0280% | **OK** |

## Today (2026-12-30) detail

- Stop count: **3**
- Mean stop P&L: **-0.64%** (overshoot -0.14pp)
- Within -1.0%: 3/3
- Worst: CHD -0.7%, ARES -0.7%, ALLE -0.5%
- Stop execution methods:
  - `market_urgent_full`: 3

## Historical baseline (all logs)
- Stop samples: 601
- Mean stop P&L: -1.25%
- Mean overshoot: -0.75pp

**Alert** if overshoot < -0.8pp or mean stop < -1.2%. **OK** if overshoot > -0.5pp and mean stop > -0.9%.
