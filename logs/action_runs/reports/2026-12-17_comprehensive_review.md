# Daily Comprehensive Action Review - 2026-12-17

_Auto-generated from GitHub Actions run output. Each run appends a summary; full stdout is in linked per-run log files._
## Run 20261217T000155Z

- UTC timestamp: `20261217T000155Z`
- GitHub run: [#18787](https://github.com/28twagg-ops/TradingBot/actions/runs/49937000134)
- Run id: `49937000134`
- Live bot: exit=`0`, duration=`1s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`10s`
- Full logs: `logs/action_runs/20261217T000155Z_live_bot.log`, `logs/action_runs/20261217T000155Z_live_options.log`, `logs/action_runs/20261217T000155Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-16T19:01:59.634469-05:00","date":"2026-12-16","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":0.9,"phases_s":{"reconcile":0.34},"signals":0,"placed":0,"equity":982281.08,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":18,"filled_today":16,"unattributed_contracts":0,"top_signals":[],"github_run":"18787","github_run_id":"49937000134","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
00:01:55  INFO      Mode: ext_exits
00:01:56  INFO        Daily log -> logs/daily/2026-12-17.md
00:01:56  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (0 ledger rows)
00:01:56  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                         EXT_EXITS|
|  Time                                                         00:01 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.41|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit log~  stop-0.5% / 3d max  (midline skipped — close already final)|
+------------------------------------------------------------------------+
|  MMM  P&L -0.2%  $-0.06          HOLDING until 9:35am scan (Pullback50)|
|  FICO  P&L +0.1%  $+0.04        HOLDING until 9:35am scan (MomReversal)|
+========================================================================+

+========================================================================+
|                          EXTENDED HOURS SELLS                          |
+========================================================================+
|                                                                        |
|  No extended-hours sells this run.                                     |
|                                                                        |
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                         ext_exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-16T19:01:57.328355-05:00 share=25% ===
2026-12-16 19:01:57,328 INFO === options_live_micro LIVE 2026-12-16T19:01:57.328355-05:00 share=25% ===
Live account equity $219.41 cash $153.47 #225458845 options_level=3
2026-12-16 19:01:57,484 INFO Live account equity $219.41 cash $153.47 #225458845 options_level=3
Live micro done. open_options=0 lots=0
2026-12-16 19:01:57,617 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (257 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-16
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     5 | INFO |
| Total closed lots           |  3396 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2032 med=-33.3% | TAINTED n=2254 med=-44.4% | KEEP-only n=894 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.41 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T000715Z

- UTC timestamp: `20261217T000715Z`
- GitHub run: [#18788](https://github.com/28twagg-ops/TradingBot/actions/runs/49937834936)
- Run id: `49937834936`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`11s`
- Full logs: `logs/action_runs/20261217T000715Z_live_bot.log`, `logs/action_runs/20261217T000715Z_live_options.log`, `logs/action_runs/20261217T000715Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-16T19:07:21.136569-05:00","date":"2026-12-16","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":1.2,"phases_s":{"reconcile":0.64},"signals":0,"placed":0,"equity":982490.39,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":18,"filled_today":16,"unattributed_contracts":0,"top_signals":[],"github_run":"18788","github_run_id":"49937834936","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
00:07:16  INFO      Mode: ext_exits
00:07:18  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                         EXT_EXITS|
|  Time                                                         00:07 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.41|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit log~  stop-0.5% / 3d max  (midline skipped — close already final)|
+------------------------------------------------------------------------+
|  MMM  P&L -0.2%  $-0.06          HOLDING until 9:35am scan (Pullback50)|
|  FICO  P&L +0.1%  $+0.04        HOLDING until 9:35am scan (MomReversal)|
+========================================================================+

+========================================================================+
|                          EXTENDED HOURS SELLS                          |
+========================================================================+
|                                                                        |
|  No extended-hours sells this run.                                     |
|                                                                        |
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                         ext_exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-16T19:07:18.571672-05:00 share=25% ===
2026-12-16 19:07:18,571 INFO === options_live_micro LIVE 2026-12-16T19:07:18.571672-05:00 share=25% ===
Live account equity $219.41 cash $153.47 #225458845 options_level=3
2026-12-16 19:07:18,779 INFO Live account equity $219.41 cash $153.47 #225458845 options_level=3
Live micro done. open_options=0 lots=0
2026-12-16 19:07:18,981 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (257 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-16
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     5 | INFO |
| Total closed lots           |  3396 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2032 med=-33.3% | TAINTED n=2254 med=-44.4% | KEEP-only n=894 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.41 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T001200Z

- UTC timestamp: `20261217T001200Z`
- GitHub run: [#18789](https://github.com/28twagg-ops/TradingBot/actions/runs/49938664278)
- Run id: `49938664278`
- Live bot: exit=`0`, duration=`1s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`12s`
- Full logs: `logs/action_runs/20261217T001200Z_live_bot.log`, `logs/action_runs/20261217T001200Z_live_options.log`, `logs/action_runs/20261217T001200Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-16T19:12:04.258354-05:00","date":"2026-12-16","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":0.7,"phases_s":{"reconcile":0.09},"signals":0,"placed":0,"equity":982517.08,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":18,"filled_today":16,"unattributed_contracts":0,"top_signals":[],"github_run":"18789","github_run_id":"49938664278","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
00:12:01  INFO      Mode: ext_exits
00:12:01  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                         EXT_EXITS|
|  Time                                                         00:12 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.41|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit log~  stop-0.5% / 3d max  (midline skipped — close already final)|
+------------------------------------------------------------------------+
|  MMM  P&L -0.2%  $-0.06          HOLDING until 9:35am scan (Pullback50)|
|  FICO  P&L +0.1%  $+0.04        HOLDING until 9:35am scan (MomReversal)|
+========================================================================+

+========================================================================+
|                          EXTENDED HOURS SELLS                          |
+========================================================================+
|                                                                        |
|  No extended-hours sells this run.                                     |
|                                                                        |
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                         ext_exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-16T19:12:02.199397-05:00 share=25% ===
2026-12-16 19:12:02,199 INFO === options_live_micro LIVE 2026-12-16T19:12:02.199397-05:00 share=25% ===
Live account equity $219.41 cash $153.47 #225458845 options_level=3
2026-12-16 19:12:02,231 INFO Live account equity $219.41 cash $153.47 #225458845 options_level=3
Live micro done. open_options=0 lots=0
2026-12-16 19:12:02,257 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (257 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-16
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     5 | INFO |
| Total closed lots           |  3396 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2032 med=-33.3% | TAINTED n=2254 med=-44.4% | KEEP-only n=894 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.41 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T001647Z

- UTC timestamp: `20261217T001647Z`
- GitHub run: [#18790](https://github.com/28twagg-ops/TradingBot/actions/runs/49939481432)
- Run id: `49939481432`
- Live bot: exit=`0`, duration=`1s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`10s`
- Full logs: `logs/action_runs/20261217T001647Z_live_bot.log`, `logs/action_runs/20261217T001647Z_live_options.log`, `logs/action_runs/20261217T001647Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-16T19:16:51.183315-05:00","date":"2026-12-16","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":0.5,"phases_s":{"reconcile":0.09},"signals":0,"placed":0,"equity":982538.68,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":18,"filled_today":16,"unattributed_contracts":0,"top_signals":[],"github_run":"18790","github_run_id":"49939481432","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
00:16:48  INFO      Mode: ext_exits
00:16:48  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                         EXT_EXITS|
|  Time                                                         00:16 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.41|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit log~  stop-0.5% / 3d max  (midline skipped — close already final)|
+------------------------------------------------------------------------+
|  MMM  P&L -0.2%  $-0.06          HOLDING until 9:35am scan (Pullback50)|
|  FICO  P&L +0.1%  $+0.04        HOLDING until 9:35am scan (MomReversal)|
+========================================================================+

+========================================================================+
|                          EXTENDED HOURS SELLS                          |
+========================================================================+
|                                                                        |
|  No extended-hours sells this run.                                     |
|                                                                        |
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                         ext_exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-16T19:16:49.337170-05:00 share=25% ===
2026-12-16 19:16:49,337 INFO === options_live_micro LIVE 2026-12-16T19:16:49.337170-05:00 share=25% ===
Live account equity $219.41 cash $153.47 #225458845 options_level=3
2026-12-16 19:16:49,370 INFO Live account equity $219.41 cash $153.47 #225458845 options_level=3
Live micro done. open_options=0 lots=0
2026-12-16 19:16:49,395 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (257 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-16
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     5 | INFO |
| Total closed lots           |  3396 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2032 med=-33.3% | TAINTED n=2254 med=-44.4% | KEEP-only n=894 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.41 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T002218Z

- UTC timestamp: `20261217T002218Z`
- GitHub run: [#18791](https://github.com/28twagg-ops/TradingBot/actions/runs/49940288050)
- Run id: `49940288050`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`17s`
- Full logs: `logs/action_runs/20261217T002218Z_live_bot.log`, `logs/action_runs/20261217T002218Z_live_options.log`, `logs/action_runs/20261217T002218Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-16T19:22:24.522960-05:00","date":"2026-12-16","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":1.4,"phases_s":{"reconcile":0.52},"signals":0,"placed":0,"equity":982566.05,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":18,"filled_today":16,"unattributed_contracts":0,"top_signals":[],"github_run":"18791","github_run_id":"49940288050","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
00:22:18  INFO      Mode: ext_exits
00:22:20  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                         EXT_EXITS|
|  Time                                                         00:22 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.41|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit log~  stop-0.5% / 3d max  (midline skipped — close already final)|
+------------------------------------------------------------------------+
|  MMM  P&L -0.2%  $-0.06          HOLDING until 9:35am scan (Pullback50)|
|  FICO  P&L +0.1%  $+0.04        HOLDING until 9:35am scan (MomReversal)|
+========================================================================+

+========================================================================+
|                          EXTENDED HOURS SELLS                          |
+========================================================================+
|                                                                        |
|  No extended-hours sells this run.                                     |
|                                                                        |
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                         ext_exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-16T19:22:20.900394-05:00 share=25% ===
2026-12-16 19:22:20,900 INFO === options_live_micro LIVE 2026-12-16T19:22:20.900394-05:00 share=25% ===
Live account equity $219.41 cash $153.47 #225458845 options_level=3
2026-12-16 19:22:21,131 INFO Live account equity $219.41 cash $153.47 #225458845 options_level=3
Live micro done. open_options=0 lots=0
2026-12-16 19:22:21,341 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (257 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-16
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     5 | INFO |
| Total closed lots           |  3396 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2032 med=-33.3% | TAINTED n=2254 med=-44.4% | KEEP-only n=894 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.41 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T002653Z

- UTC timestamp: `20261217T002653Z`
- GitHub run: [#18792](https://github.com/28twagg-ops/TradingBot/actions/runs/49941086657)
- Run id: `49941086657`
- Live bot: exit=`0`, duration=`1s`
- Live options: exit=`0`, duration=`0s`
- Paper options: exit=`0`, duration=`13s`
- Full logs: `logs/action_runs/20261217T002653Z_live_bot.log`, `logs/action_runs/20261217T002653Z_live_options.log`, `logs/action_runs/20261217T002653Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-16T19:26:56.873499-05:00","date":"2026-12-16","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":0.7,"phases_s":{"reconcile":0.1},"signals":0,"placed":0,"equity":982507.7,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":18,"filled_today":16,"unattributed_contracts":0,"top_signals":[],"github_run":"18792","github_run_id":"49941086657","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
00:26:53  INFO      Mode: ext_exits
00:26:53  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                         EXT_EXITS|
|  Time                                                         00:26 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.41|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit log~  stop-0.5% / 3d max  (midline skipped — close already final)|
+------------------------------------------------------------------------+
|  MMM  P&L -0.2%  $-0.06          HOLDING until 9:35am scan (Pullback50)|
|  FICO  P&L +0.1%  $+0.04        HOLDING until 9:35am scan (MomReversal)|
+========================================================================+

+========================================================================+
|                          EXTENDED HOURS SELLS                          |
+========================================================================+
|                                                                        |
|  No extended-hours sells this run.                                     |
|                                                                        |
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                         ext_exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-16T19:26:54.624981-05:00 share=25% ===
2026-12-16 19:26:54,625 INFO === options_live_micro LIVE 2026-12-16T19:26:54.624981-05:00 share=25% ===
Live account equity $219.41 cash $153.47 #225458845 options_level=3
2026-12-16 19:26:54,669 INFO Live account equity $219.41 cash $153.47 #225458845 options_level=3
Live micro done. open_options=0 lots=0
2026-12-16 19:26:54,696 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (257 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-16
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     5 | INFO |
| Total closed lots           |  3396 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2032 med=-33.3% | TAINTED n=2254 med=-44.4% | KEEP-only n=894 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.41 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T003201Z

- UTC timestamp: `20261217T003201Z`
- GitHub run: [#18793](https://github.com/28twagg-ops/TradingBot/actions/runs/49941868723)
- Run id: `49941868723`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`0s`
- Paper options: exit=`0`, duration=`13s`
- Full logs: `logs/action_runs/20261217T003201Z_live_bot.log`, `logs/action_runs/20261217T003201Z_live_options.log`, `logs/action_runs/20261217T003201Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-16T19:32:06.101413-05:00","date":"2026-12-16","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":0.9,"phases_s":{"reconcile":0.27},"signals":0,"placed":0,"equity":982453.39,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":18,"filled_today":16,"unattributed_contracts":0,"top_signals":[],"github_run":"18793","github_run_id":"49941868723","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
00:32:02  INFO      Mode: ext_exits
00:32:02  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                         EXT_EXITS|
|  Time                                                         00:32 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.41|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit log~  stop-0.5% / 3d max  (midline skipped — close already final)|
+------------------------------------------------------------------------+
|  MMM  P&L -0.2%  $-0.06          HOLDING until 9:35am scan (Pullback50)|
|  FICO  P&L +0.1%  $+0.04        HOLDING until 9:35am scan (MomReversal)|
+========================================================================+

+========================================================================+
|                          EXTENDED HOURS SELLS                          |
+========================================================================+
|                                                                        |
|  No extended-hours sells this run.                                     |
|                                                                        |
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                         ext_exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-16T19:32:03.593689-05:00 share=25% ===
2026-12-16 19:32:03,593 INFO === options_live_micro LIVE 2026-12-16T19:32:03.593689-05:00 share=25% ===
Live account equity $219.41 cash $153.47 #225458845 options_level=3
2026-12-16 19:32:03,736 INFO Live account equity $219.41 cash $153.47 #225458845 options_level=3
Live micro done. open_options=0 lots=0
2026-12-16 19:32:03,857 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (257 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-16
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     5 | INFO |
| Total closed lots           |  3396 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2032 med=-33.3% | TAINTED n=2254 med=-44.4% | KEEP-only n=894 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.41 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T003651Z

- UTC timestamp: `20261217T003651Z`
- GitHub run: [#18794](https://github.com/28twagg-ops/TradingBot/actions/runs/49942669201)
- Run id: `49942669201`
- Live bot: exit=`0`, duration=`1s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`12s`
- Full logs: `logs/action_runs/20261217T003651Z_live_bot.log`, `logs/action_runs/20261217T003651Z_live_options.log`, `logs/action_runs/20261217T003651Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-16T19:36:55.497214-05:00","date":"2026-12-16","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":1.0,"phases_s":{"reconcile":0.11},"signals":0,"placed":0,"equity":982386.87,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":18,"filled_today":16,"unattributed_contracts":0,"top_signals":[],"github_run":"18794","github_run_id":"49942669201","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
00:36:52  INFO      Mode: ext_exits
00:36:52  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                         EXT_EXITS|
|  Time                                                         00:36 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.41|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit log~  stop-0.5% / 3d max  (midline skipped — close already final)|
+------------------------------------------------------------------------+
|  MMM  P&L -0.2%  $-0.06          HOLDING until 9:35am scan (Pullback50)|
|  FICO  P&L +0.1%  $+0.04        HOLDING until 9:35am scan (MomReversal)|
+========================================================================+

+========================================================================+
|                          EXTENDED HOURS SELLS                          |
+========================================================================+
|                                                                        |
|  No extended-hours sells this run.                                     |
|                                                                        |
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                         ext_exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-16T19:36:53.380428-05:00 share=25% ===
2026-12-16 19:36:53,380 INFO === options_live_micro LIVE 2026-12-16T19:36:53.380428-05:00 share=25% ===
Live account equity $219.41 cash $153.47 #225458845 options_level=3
2026-12-16 19:36:53,423 INFO Live account equity $219.41 cash $153.47 #225458845 options_level=3
Live micro done. open_options=0 lots=0
2026-12-16 19:36:53,456 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (257 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-16
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     5 | INFO |
| Total closed lots           |  3396 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2032 med=-33.3% | TAINTED n=2254 med=-44.4% | KEEP-only n=894 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.41 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T004149Z

- UTC timestamp: `20261217T004149Z`
- GitHub run: [#18795](https://github.com/28twagg-ops/TradingBot/actions/runs/49943453046)
- Run id: `49943453046`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`0s`
- Paper options: exit=`0`, duration=`10s`
- Full logs: `logs/action_runs/20261217T004149Z_live_bot.log`, `logs/action_runs/20261217T004149Z_live_options.log`, `logs/action_runs/20261217T004149Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-16T19:41:53.763047-05:00","date":"2026-12-16","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":0.9,"phases_s":{"reconcile":0.35},"signals":0,"placed":0,"equity":982450.51,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":18,"filled_today":16,"unattributed_contracts":0,"top_signals":[],"github_run":"18795","github_run_id":"49943453046","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
00:41:50  INFO      Mode: ext_exits
00:41:50  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                         EXT_EXITS|
|  Time                                                         00:41 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.41|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit log~  stop-0.5% / 3d max  (midline skipped — close already final)|
+------------------------------------------------------------------------+
|  MMM  P&L -0.2%  $-0.06          HOLDING until 9:35am scan (Pullback50)|
|  FICO  P&L +0.1%  $+0.04        HOLDING until 9:35am scan (MomReversal)|
+========================================================================+

+========================================================================+
|                          EXTENDED HOURS SELLS                          |
+========================================================================+
|                                                                        |
|  No extended-hours sells this run.                                     |
|                                                                        |
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                         ext_exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-16T19:41:51.466878-05:00 share=25% ===
2026-12-16 19:41:51,466 INFO === options_live_micro LIVE 2026-12-16T19:41:51.466878-05:00 share=25% ===
Live account equity $219.41 cash $153.47 #225458845 options_level=3
2026-12-16 19:41:51,621 INFO Live account equity $219.41 cash $153.47 #225458845 options_level=3
Live micro done. open_options=0 lots=0
2026-12-16 19:41:51,754 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (257 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-16
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     5 | INFO |
| Total closed lots           |  3396 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2032 med=-33.3% | TAINTED n=2254 med=-44.4% | KEEP-only n=894 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.41 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T004648Z

- UTC timestamp: `20261217T004648Z`
- GitHub run: [#18796](https://github.com/28twagg-ops/TradingBot/actions/runs/49944252785)
- Run id: `49944252785`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`10s`
- Full logs: `logs/action_runs/20261217T004648Z_live_bot.log`, `logs/action_runs/20261217T004648Z_live_options.log`, `logs/action_runs/20261217T004648Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-16T19:46:53.153998-05:00","date":"2026-12-16","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":1.0,"phases_s":{"reconcile":0.44},"signals":0,"placed":0,"equity":982426.98,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":18,"filled_today":16,"unattributed_contracts":0,"top_signals":[],"github_run":"18796","github_run_id":"49944252785","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
00:46:48  INFO      Mode: ext_exits
00:46:49  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                         EXT_EXITS|
|  Time                                                         00:46 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.41|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit log~  stop-0.5% / 3d max  (midline skipped — close already final)|
+------------------------------------------------------------------------+
|  MMM  P&L -0.2%  $-0.06          HOLDING until 9:35am scan (Pullback50)|
|  FICO  P&L +0.1%  $+0.04        HOLDING until 9:35am scan (MomReversal)|
+========================================================================+

+========================================================================+
|                          EXTENDED HOURS SELLS                          |
+========================================================================+
|                                                                        |
|  No extended-hours sells this run.                                     |
|                                                                        |
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                         ext_exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-16T19:46:50.536316-05:00 share=25% ===
2026-12-16 19:46:50,536 INFO === options_live_micro LIVE 2026-12-16T19:46:50.536316-05:00 share=25% ===
Live account equity $219.41 cash $153.47 #225458845 options_level=3
2026-12-16 19:46:50,741 INFO Live account equity $219.41 cash $153.47 #225458845 options_level=3
Live micro done. open_options=0 lots=0
2026-12-16 19:46:50,914 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (257 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-16
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     5 | INFO |
| Total closed lots           |  3396 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2032 med=-33.3% | TAINTED n=2254 med=-44.4% | KEEP-only n=894 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.41 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T005149Z

- UTC timestamp: `20261217T005149Z`
- GitHub run: [#18797](https://github.com/28twagg-ops/TradingBot/actions/runs/49945044406)
- Run id: `49945044406`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`12s`
- Full logs: `logs/action_runs/20261217T005149Z_live_bot.log`, `logs/action_runs/20261217T005149Z_live_options.log`, `logs/action_runs/20261217T005149Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-16T19:51:54.283392-05:00","date":"2026-12-16","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":0.8,"phases_s":{"reconcile":0.11},"signals":0,"placed":0,"equity":982496.71,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":18,"filled_today":16,"unattributed_contracts":0,"top_signals":[],"github_run":"18797","github_run_id":"49945044406","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
00:51:50  INFO      Mode: ext_exits
00:51:51  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                         EXT_EXITS|
|  Time                                                         00:51 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.41|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit log~  stop-0.5% / 3d max  (midline skipped — close already final)|
+------------------------------------------------------------------------+
|  MMM  P&L -0.2%  $-0.06          HOLDING until 9:35am scan (Pullback50)|
|  FICO  P&L +0.1%  $+0.04        HOLDING until 9:35am scan (MomReversal)|
+========================================================================+

+========================================================================+
|                          EXTENDED HOURS SELLS                          |
+========================================================================+
|                                                                        |
|  No extended-hours sells this run.                                     |
|                                                                        |
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                         ext_exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-16T19:51:52.032430-05:00 share=25% ===
2026-12-16 19:51:52,032 INFO === options_live_micro LIVE 2026-12-16T19:51:52.032430-05:00 share=25% ===
Live account equity $219.41 cash $153.47 #225458845 options_level=3
2026-12-16 19:51:52,290 INFO Live account equity $219.41 cash $153.47 #225458845 options_level=3
Live micro done. open_options=0 lots=0
2026-12-16 19:51:52,327 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (257 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-16
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     5 | INFO |
| Total closed lots           |  3396 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2032 med=-33.3% | TAINTED n=2254 med=-44.4% | KEEP-only n=894 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.41 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T005700Z

- UTC timestamp: `20261217T005700Z`
- GitHub run: [#18798](https://github.com/28twagg-ops/TradingBot/actions/runs/49945820241)
- Run id: `49945820241`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`2s`
- Paper options: exit=`0`, duration=`15s`
- Full logs: `logs/action_runs/20261217T005700Z_live_bot.log`, `logs/action_runs/20261217T005700Z_live_options.log`, `logs/action_runs/20261217T005700Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-16T19:57:06.906670-05:00","date":"2026-12-16","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":1.3,"phases_s":{"reconcile":0.45},"signals":0,"placed":0,"equity":982410.36,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":18,"filled_today":16,"unattributed_contracts":0,"top_signals":[],"github_run":"18798","github_run_id":"49945820241","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
00:57:01  INFO      Mode: ext_exits
00:57:02  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                         EXT_EXITS|
|  Time                                                         00:57 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.41|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit log~  stop-0.5% / 3d max  (midline skipped — close already final)|
+------------------------------------------------------------------------+
|  MMM  P&L -0.2%  $-0.06          HOLDING until 9:35am scan (Pullback50)|
|  FICO  P&L +0.1%  $+0.04        HOLDING until 9:35am scan (MomReversal)|
+========================================================================+

+========================================================================+
|                          EXTENDED HOURS SELLS                          |
+========================================================================+
|                                                                        |
|  No extended-hours sells this run.                                     |
|                                                                        |
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                         ext_exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-16T19:57:03.535601-05:00 share=25% ===
2026-12-16 19:57:03,535 INFO === options_live_micro LIVE 2026-12-16T19:57:03.535601-05:00 share=25% ===
Live account equity $219.41 cash $153.47 #225458845 options_level=3
2026-12-16 19:57:03,728 INFO Live account equity $219.41 cash $153.47 #225458845 options_level=3
Live micro done. open_options=0 lots=0
2026-12-16 19:57:03,910 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (257 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-16
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     5 | INFO |
| Total closed lots           |  3396 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-16_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2032 med=-33.3% | TAINTED n=2254 med=-44.4% | KEEP-only n=894 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.41 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T140231Z

- UTC timestamp: `20261217T140231Z`
- GitHub run: [#18799](https://github.com/28twagg-ops/TradingBot/actions/runs/50070100122)
- Run id: `50070100122`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`16s`
- Full logs: `logs/action_runs/20261217T140231Z_live_bot.log`, `logs/action_runs/20261217T140231Z_live_options.log`, `logs/action_runs/20261217T140231Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T09:02:37.184944-05:00","date":"2026-12-17","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":1.5,"phases_s":{"reconcile":0.62},"signals":0,"placed":0,"equity":982136.31,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":0,"filled_today":0,"unattributed_contracts":0,"top_signals":[],"github_run":"18799","github_run_id":"50070100122","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
14:02:32  INFO      Mode: summary

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                           SUMMARY|
|  Time                                                         14:02 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.74|
+========================================================================+

+========================================================================+
|                             ACCOUNT STATUS                             |
+========================================================================+
|  Equity                                                         $219.74|
|  Cash                                                           $153.47|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Total invested                                                  $66.27|
|  Open P&L                                                        $+0.31|
+========================================================================+

+========================================================================+
|                     STOCK HOLDINGS  (2 positions)                      |
+========================================================================+
|  TICKER   STRATEGY        INVESTED   ENTRY    NOW      P&L%    P&L$    |
+------------------------------------------------------------------------+
|  FICO     MomReversal     $33.35     $657.31  $664.74  +1.1%   $+0.37  |
|  MMM      Pullback50      $32.92     $178.95  $178.62  -0.2%   $-0.06  |
|                                                                        |
|  Total invested                                                  $66.27|
|  Total open P&L                                                  $+0.31|
+========================================================================+

+========================================================================+
|                     OPTION HOLDINGS  (0 contracts)                     |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                        EXIT LOGIC ACTIVE  (v8)                         |
+========================================================================+
|  Profit target                              price > 20-day MA (midline)|
|  Stop loss                                             -0.5% from entry|
|  Time stop                                          max 3 calendar days|
+========================================================================+

+========================================================================+
|                          RECENT TRANSACTIONS                           |
+========================================================================+
|  2026-12-16  SELL  A  Pullback50  $34.23  P&L $+1.31                   |
|  2026-12-16  SELL  CAH  Pullback50  $32.70  P&L $-0.22                 |
|  2026-12-16  SELL  BXP  Pullback50  $32.28  P&L $-0.64                 |
|  2026-12-15  SELL  KMB  Pullback50  $32.94  P&L $-0.18                 |
|  2026-12-15  SELL  ABT  Pullback50  $32.83  P&L $-0.21                 |
|  2026-12-15  SELL  EL  Pullback50  $32.82  P&L $-0.22                  |
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T09:02:33.985023-05:00 share=25% ===
2026-12-17 09:02:33,985 INFO === options_live_micro LIVE 2026-12-17T09:02:33.985023-05:00 share=25% ===
Live account equity $219.74 cash $153.47 #225458845 options_level=3
2026-12-17 09:02:34,197 INFO Live account equity $219.74 cash $153.47 #225458845 options_level=3
Live micro: outside 9:28-16:05 ET
2026-12-17 09:02:34,265 INFO Live micro: outside 9:28-16:05 ET
Live micro done. open_options=0 lots=0
2026-12-17 09:02:34,333 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (257 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     5 | INFO |
| Total closed lots           |  3396 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2032 med=-33.3% | TAINTED n=2254 med=-44.4% | KEEP-only n=894 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.74 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T140658Z

- UTC timestamp: `20261217T140658Z`
- GitHub run: [#18800](https://github.com/28twagg-ops/TradingBot/actions/runs/50071120593)
- Run id: `50071120593`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`12s`
- Full logs: `logs/action_runs/20261217T140658Z_live_bot.log`, `logs/action_runs/20261217T140658Z_live_options.log`, `logs/action_runs/20261217T140658Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T09:07:04.594212-05:00","date":"2026-12-17","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":1.1,"phases_s":{"reconcile":0.54},"signals":0,"placed":0,"equity":982179.75,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":0,"filled_today":0,"unattributed_contracts":0,"top_signals":[],"github_run":"18800","github_run_id":"50071120593","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
14:06:59  INFO      Mode: summary

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                           SUMMARY|
|  Time                                                         14:07 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.74|
+========================================================================+

+========================================================================+
|                             ACCOUNT STATUS                             |
+========================================================================+
|  Equity                                                         $219.74|
|  Cash                                                           $153.47|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Total invested                                                  $66.27|
|  Open P&L                                                        $+0.31|
+========================================================================+

+========================================================================+
|                     STOCK HOLDINGS  (2 positions)                      |
+========================================================================+
|  TICKER   STRATEGY        INVESTED   ENTRY    NOW      P&L%    P&L$    |
+------------------------------------------------------------------------+
|  FICO     MomReversal     $33.35     $657.31  $664.73  +1.1%   $+0.37  |
|  MMM      Pullback50      $32.92     $178.95  $178.62  -0.2%   $-0.06  |
|                                                                        |
|  Total invested                                                  $66.27|
|  Total open P&L                                                  $+0.31|
+========================================================================+

+========================================================================+
|                     OPTION HOLDINGS  (0 contracts)                     |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                        EXIT LOGIC ACTIVE  (v8)                         |
+========================================================================+
|  Profit target                              price > 20-day MA (midline)|
|  Stop loss                                             -0.5% from entry|
|  Time stop                                          max 3 calendar days|
+========================================================================+

+========================================================================+
|                          RECENT TRANSACTIONS                           |
+========================================================================+
|  2026-12-16  SELL  A  Pullback50  $34.23  P&L $+1.31                   |
|  2026-12-16  SELL  CAH  Pullback50  $32.70  P&L $-0.22                 |
|  2026-12-16  SELL  BXP  Pullback50  $32.28  P&L $-0.64                 |
|  2026-12-15  SELL  KMB  Pullback50  $32.94  P&L $-0.18                 |
|  2026-12-15  SELL  ABT  Pullback50  $32.83  P&L $-0.21                 |
|  2026-12-15  SELL  EL  Pullback50  $32.82  P&L $-0.22                  |
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T09:07:00.955729-05:00 share=25% ===
2026-12-17 09:07:00,955 INFO === options_live_micro LIVE 2026-12-17T09:07:00.955729-05:00 share=25% ===
Live account equity $219.74 cash $153.47 #225458845 options_level=3
2026-12-17 09:07:01,165 INFO Live account equity $219.74 cash $153.47 #225458845 options_level=3
Live micro: outside 9:28-16:05 ET
2026-12-17 09:07:01,232 INFO Live micro: outside 9:28-16:05 ET
Live micro done. open_options=0 lots=0
2026-12-17 09:07:01,299 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (257 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     5 | INFO |
| Total closed lots           |  3396 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2032 med=-33.3% | TAINTED n=2254 med=-44.4% | KEEP-only n=894 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.74 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T141221Z

- UTC timestamp: `20261217T141221Z`
- GitHub run: [#18801](https://github.com/28twagg-ops/TradingBot/actions/runs/50072147523)
- Run id: `50072147523`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`16s`
- Full logs: `logs/action_runs/20261217T141221Z_live_bot.log`, `logs/action_runs/20261217T141221Z_live_options.log`, `logs/action_runs/20261217T141221Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T09:12:27.357317-05:00","date":"2026-12-17","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":1.4,"phases_s":{"reconcile":0.55},"signals":0,"placed":0,"equity":982184.59,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":0,"filled_today":0,"unattributed_contracts":0,"top_signals":[],"github_run":"18801","github_run_id":"50072147523","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
14:12:22  INFO      Mode: summary

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                           SUMMARY|
|  Time                                                         14:12 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.74|
+========================================================================+

+========================================================================+
|                             ACCOUNT STATUS                             |
+========================================================================+
|  Equity                                                         $219.74|
|  Cash                                                           $153.47|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Total invested                                                  $66.27|
|  Open P&L                                                        $+0.31|
+========================================================================+

+========================================================================+
|                     STOCK HOLDINGS  (2 positions)                      |
+========================================================================+
|  TICKER   STRATEGY        INVESTED   ENTRY    NOW      P&L%    P&L$    |
+------------------------------------------------------------------------+
|  FICO     MomReversal     $33.35     $657.31  $664.73  +1.1%   $+0.37  |
|  MMM      Pullback50      $32.92     $178.95  $178.62  -0.2%   $-0.06  |
|                                                                        |
|  Total invested                                                  $66.27|
|  Total open P&L                                                  $+0.31|
+========================================================================+

+========================================================================+
|                     OPTION HOLDINGS  (0 contracts)                     |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                        EXIT LOGIC ACTIVE  (v8)                         |
+========================================================================+
|  Profit target                              price > 20-day MA (midline)|
|  Stop loss                                             -0.5% from entry|
|  Time stop                                          max 3 calendar days|
+========================================================================+

+========================================================================+
|                          RECENT TRANSACTIONS                           |
+========================================================================+
|  2026-12-16  SELL  A  Pullback50  $34.23  P&L $+1.31                   |
|  2026-12-16  SELL  CAH  Pullback50  $32.70  P&L $-0.22                 |
|  2026-12-16  SELL  BXP  Pullback50  $32.28  P&L $-0.64                 |
|  2026-12-15  SELL  KMB  Pullback50  $32.94  P&L $-0.18                 |
|  2026-12-15  SELL  ABT  Pullback50  $32.83  P&L $-0.21                 |
|  2026-12-15  SELL  EL  Pullback50  $32.82  P&L $-0.22                  |
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T09:12:24.077970-05:00 share=25% ===
2026-12-17 09:12:24,078 INFO === options_live_micro LIVE 2026-12-17T09:12:24.077970-05:00 share=25% ===
Live account equity $219.74 cash $153.47 #225458845 options_level=3
2026-12-17 09:12:24,288 INFO Live account equity $219.74 cash $153.47 #225458845 options_level=3
Live micro: outside 9:28-16:05 ET
2026-12-17 09:12:24,357 INFO Live micro: outside 9:28-16:05 ET
Live micro done. open_options=0 lots=0
2026-12-17 09:12:24,426 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (257 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     5 | INFO |
| Total closed lots           |  3396 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2032 med=-33.3% | TAINTED n=2254 med=-44.4% | KEEP-only n=894 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.74 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T141701Z

- UTC timestamp: `20261217T141701Z`
- GitHub run: [#18802](https://github.com/28twagg-ops/TradingBot/actions/runs/50073170486)
- Run id: `50073170486`
- Live bot: exit=`0`, duration=`1s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`15s`
- Full logs: `logs/action_runs/20261217T141701Z_live_bot.log`, `logs/action_runs/20261217T141701Z_live_options.log`, `logs/action_runs/20261217T141701Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T09:17:05.708593-05:00","date":"2026-12-17","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":0.8,"phases_s":{"reconcile":0.09},"signals":0,"placed":0,"equity":982114.22,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":0,"filled_today":0,"unattributed_contracts":0,"top_signals":[],"github_run":"18802","github_run_id":"50073170486","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
14:17:02  INFO      Mode: summary

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                           SUMMARY|
|  Time                                                         14:17 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.74|
+========================================================================+

+========================================================================+
|                             ACCOUNT STATUS                             |
+========================================================================+
|  Equity                                                         $219.74|
|  Cash                                                           $153.47|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Total invested                                                  $66.27|
|  Open P&L                                                        $+0.31|
+========================================================================+

+========================================================================+
|                     STOCK HOLDINGS  (2 positions)                      |
+========================================================================+
|  TICKER   STRATEGY        INVESTED   ENTRY    NOW      P&L%    P&L$    |
+------------------------------------------------------------------------+
|  FICO     MomReversal     $33.35     $657.31  $664.73  +1.1%   $+0.37  |
|  MMM      Pullback50      $32.92     $178.95  $178.62  -0.2%   $-0.06  |
|                                                                        |
|  Total invested                                                  $66.27|
|  Total open P&L                                                  $+0.31|
+========================================================================+

+========================================================================+
|                     OPTION HOLDINGS  (0 contracts)                     |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                        EXIT LOGIC ACTIVE  (v8)                         |
+========================================================================+
|  Profit target                              price > 20-day MA (midline)|
|  Stop loss                                             -0.5% from entry|
|  Time stop                                          max 3 calendar days|
+========================================================================+

+========================================================================+
|                          RECENT TRANSACTIONS                           |
+========================================================================+
|  2026-12-16  SELL  A  Pullback50  $34.23  P&L $+1.31                   |
|  2026-12-16  SELL  CAH  Pullback50  $32.70  P&L $-0.22                 |
|  2026-12-16  SELL  BXP  Pullback50  $32.28  P&L $-0.64                 |
|  2026-12-15  SELL  KMB  Pullback50  $32.94  P&L $-0.18                 |
|  2026-12-15  SELL  ABT  Pullback50  $32.83  P&L $-0.21                 |
|  2026-12-15  SELL  EL  Pullback50  $32.82  P&L $-0.22                  |
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T09:17:02.954130-05:00 share=25% ===
2026-12-17 09:17:02,954 INFO === options_live_micro LIVE 2026-12-17T09:17:02.954130-05:00 share=25% ===
Live account equity $219.74 cash $153.47 #225458845 options_level=3
2026-12-17 09:17:02,988 INFO Live account equity $219.74 cash $153.47 #225458845 options_level=3
Live micro: outside 9:28-16:05 ET
2026-12-17 09:17:02,997 INFO Live micro: outside 9:28-16:05 ET
Live micro done. open_options=0 lots=0
2026-12-17 09:17:03,005 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (257 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     5 | INFO |
| Total closed lots           |  3396 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2032 med=-33.3% | TAINTED n=2254 med=-44.4% | KEEP-only n=894 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.74 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T142215Z

- UTC timestamp: `20261217T142215Z`
- GitHub run: [#18803](https://github.com/28twagg-ops/TradingBot/actions/runs/50074199808)
- Run id: `50074199808`
- Live bot: exit=`0`, duration=`1s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`16s`
- Full logs: `logs/action_runs/20261217T142215Z_live_bot.log`, `logs/action_runs/20261217T142215Z_live_options.log`, `logs/action_runs/20261217T142215Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T09:22:20.338696-05:00","date":"2026-12-17","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":0.9,"phases_s":{"reconcile":0.12},"signals":0,"placed":0,"equity":982206.91,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":0,"filled_today":0,"unattributed_contracts":0,"top_signals":[],"github_run":"18803","github_run_id":"50074199808","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
14:22:16  INFO      Mode: summary

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                           SUMMARY|
|  Time                                                         14:22 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.74|
+========================================================================+

+========================================================================+
|                             ACCOUNT STATUS                             |
+========================================================================+
|  Equity                                                         $219.74|
|  Cash                                                           $153.47|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Total invested                                                  $66.27|
|  Open P&L                                                        $+0.31|
+========================================================================+

+========================================================================+
|                     STOCK HOLDINGS  (2 positions)                      |
+========================================================================+
|  TICKER   STRATEGY        INVESTED   ENTRY    NOW      P&L%    P&L$    |
+------------------------------------------------------------------------+
|  FICO     MomReversal     $33.35     $657.31  $664.73  +1.1%   $+0.37  |
|  MMM      Pullback50      $32.92     $178.95  $178.62  -0.2%   $-0.06  |
|                                                                        |
|  Total invested                                                  $66.27|
|  Total open P&L                                                  $+0.31|
+========================================================================+

+========================================================================+
|                     OPTION HOLDINGS  (0 contracts)                     |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                        EXIT LOGIC ACTIVE  (v8)                         |
+========================================================================+
|  Profit target                              price > 20-day MA (midline)|
|  Stop loss                                             -0.5% from entry|
|  Time stop                                          max 3 calendar days|
+========================================================================+

+========================================================================+
|                          RECENT TRANSACTIONS                           |
+========================================================================+
|  2026-12-16  SELL  A  Pullback50  $34.23  P&L $+1.31                   |
|  2026-12-16  SELL  CAH  Pullback50  $32.70  P&L $-0.22                 |
|  2026-12-16  SELL  BXP  Pullback50  $32.28  P&L $-0.64                 |
|  2026-12-15  SELL  KMB  Pullback50  $32.94  P&L $-0.18                 |
|  2026-12-15  SELL  ABT  Pullback50  $32.83  P&L $-0.21                 |
|  2026-12-15  SELL  EL  Pullback50  $32.82  P&L $-0.22                  |
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T09:22:17.338245-05:00 share=25% ===
2026-12-17 09:22:17,338 INFO === options_live_micro LIVE 2026-12-17T09:22:17.338245-05:00 share=25% ===
Live account equity $219.74 cash $153.47 #225458845 options_level=3
2026-12-17 09:22:17,385 INFO Live account equity $219.74 cash $153.47 #225458845 options_level=3
Live micro: outside 9:28-16:05 ET
2026-12-17 09:22:17,398 INFO Live micro: outside 9:28-16:05 ET
Live micro done. open_options=0 lots=0
2026-12-17 09:22:17,412 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (257 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     5 | INFO |
| Total closed lots           |  3396 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2032 med=-33.3% | TAINTED n=2254 med=-44.4% | KEEP-only n=894 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.74 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T142656Z

- UTC timestamp: `20261217T142656Z`
- GitHub run: [#18804](https://github.com/28twagg-ops/TradingBot/actions/runs/50075240676)
- Run id: `50075240676`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`14s`
- Full logs: `logs/action_runs/20261217T142656Z_live_bot.log`, `logs/action_runs/20261217T142656Z_live_options.log`, `logs/action_runs/20261217T142656Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T09:27:01.816929-05:00","date":"2026-12-17","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":1.1,"phases_s":{"reconcile":0.36},"signals":0,"placed":0,"equity":982212.91,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":0,"filled_today":0,"unattributed_contracts":0,"top_signals":[],"github_run":"18804","github_run_id":"50075240676","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
14:26:57  INFO      Mode: summary

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                           SUMMARY|
|  Time                                                         14:26 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.74|
+========================================================================+

+========================================================================+
|                             ACCOUNT STATUS                             |
+========================================================================+
|  Equity                                                         $219.74|
|  Cash                                                           $153.47|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Total invested                                                  $66.27|
|  Open P&L                                                        $+0.31|
+========================================================================+

+========================================================================+
|                     STOCK HOLDINGS  (2 positions)                      |
+========================================================================+
|  TICKER   STRATEGY        INVESTED   ENTRY    NOW      P&L%    P&L$    |
+------------------------------------------------------------------------+
|  FICO     MomReversal     $33.35     $657.31  $664.73  +1.1%   $+0.37  |
|  MMM      Pullback50      $32.92     $178.95  $178.62  -0.2%   $-0.06  |
|                                                                        |
|  Total invested                                                  $66.27|
|  Total open P&L                                                  $+0.31|
+========================================================================+

+========================================================================+
|                     OPTION HOLDINGS  (0 contracts)                     |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                        EXIT LOGIC ACTIVE  (v8)                         |
+========================================================================+
|  Profit target                              price > 20-day MA (midline)|
|  Stop loss                                             -0.5% from entry|
|  Time stop                                          max 3 calendar days|
+========================================================================+

+========================================================================+
|                          RECENT TRANSACTIONS                           |
+========================================================================+
|  2026-12-16  SELL  A  Pullback50  $34.23  P&L $+1.31                   |
|  2026-12-16  SELL  CAH  Pullback50  $32.70  P&L $-0.22                 |
|  2026-12-16  SELL  BXP  Pullback50  $32.28  P&L $-0.64                 |
|  2026-12-15  SELL  KMB  Pullback50  $32.94  P&L $-0.18                 |
|  2026-12-15  SELL  ABT  Pullback50  $32.83  P&L $-0.21                 |
|  2026-12-15  SELL  EL  Pullback50  $32.82  P&L $-0.22                  |
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T09:26:58.947778-05:00 share=25% ===
2026-12-17 09:26:58,947 INFO === options_live_micro LIVE 2026-12-17T09:26:58.947778-05:00 share=25% ===
Live account equity $219.74 cash $153.47 #225458845 options_level=3
2026-12-17 09:26:59,092 INFO Live account equity $219.74 cash $153.47 #225458845 options_level=3
Live micro: outside 9:28-16:05 ET
2026-12-17 09:26:59,134 INFO Live micro: outside 9:28-16:05 ET
Live micro done. open_options=0 lots=0
2026-12-17 09:26:59,177 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (257 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     5 | INFO |
| Total closed lots           |  3396 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2032 med=-33.3% | TAINTED n=2254 med=-44.4% | KEEP-only n=894 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.74 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T143206Z

- UTC timestamp: `20261217T143206Z`
- GitHub run: [#18805](https://github.com/28twagg-ops/TradingBot/actions/runs/50076272244)
- Run id: `50076272244`
- Live bot: exit=`0`, duration=`0s`
- Live options: exit=`0`, duration=`0s`
- Paper options: exit=`0`, duration=`0s`
- Full logs: `logs/action_runs/20261217T143206Z_live_bot.log`, `logs/action_runs/20261217T143206Z_live_options.log`, `logs/action_runs/20261217T143206Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T09:27:01.816929-05:00","date":"2026-12-17","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":1.1,"phases_s":{"reconcile":0.36},"signals":0,"placed":0,"equity":982212.91,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":0,"filled_today":0,"unattributed_contracts":0,"top_signals":[],"github_run":"18804","github_run_id":"50075240676","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
14:32:07  INFO      Mode: morning_prep
14:32:08  INFO        [prep_positions] 2/2 (2 valid)
14:32:08  INFO      Fetching tickers (universe=both)...
14:32:08  INFO        S&P 500: 503
14:32:08  INFO        MidCap 400: 400
14:32:08  INFO        Total: 903 tickers
14:32:09  INFO        [prep_universe] 40/901 (40 valid)
14:32:10  INFO        [prep_universe] 80/901 (80 valid)
14:32:11  INFO        [prep_universe] 120/901 (120 valid)
14:32:12  INFO        [prep_universe] 160/901 (160 valid)
14:32:13  INFO        [prep_universe] 200/901 (199 valid)
14:32:20  INFO        [prep_universe] 240/901 (238 valid)
14:32:34  INFO        [prep_universe] 280/901 (278 valid)
14:32:46  INFO        [prep_universe] 320/901 (318 valid)
14:32:59  INFO        [prep_universe] 360/901 (358 valid)
14:33:10  INFO        [prep_universe] 400/901 (398 valid)
14:33:23  INFO        [prep_universe] 440/901 (438 valid)
14:33:35  INFO        [prep_universe] 480/901 (477 valid)
14:33:46  INFO        [prep_universe] 520/901 (517 valid)
14:33:58  INFO        [prep_universe] 560/901 (557 valid)
14:34:11  INFO        [prep_universe] 600/901 (597 valid)
14:34:21  INFO        [prep_universe] 640/901 (637 valid)
14:34:34  INFO        [prep_universe] 680/901 (677 valid)
14:34:47  INFO        [prep_universe] 720/901 (717 valid)
14:34:57  INFO        [prep_universe] 760/901 (757 valid)
14:35:10  INFO        [prep_universe] 800/901 (797 valid)
```

### Live options micro (tail)

```text

```

### Paper options bot (tail)

```text

```

---

## Run 20261217T143758Z

- UTC timestamp: `20261217T143758Z`
- GitHub run: [#18806](https://github.com/28twagg-ops/TradingBot/actions/runs/50077336734)
- Run id: `50077336734`
- Live bot: exit=`0`, duration=`0s`
- Live options: exit=`0`, duration=`0s`
- Paper options: exit=`0`, duration=`0s`
- Full logs: `logs/action_runs/20261217T143758Z_live_bot.log`, `logs/action_runs/20261217T143758Z_live_options.log`, `logs/action_runs/20261217T143758Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2254 | 28.8 | -44.4 | +3.8 | $-16,747 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T09:27:01.816929-05:00","date":"2026-12-17","mode":"after_hours","header":"after hours (exit summary)","elapsed_s":1.1,"phases_s":{"reconcile":0.36},"signals":0,"placed":0,"equity":982212.91,"open_positions":5,"pending_orders":0,"open_lots":5,"submitted_today":0,"filled_today":0,"unattributed_contracts":0,"top_signals":[],"github_run":"18804","github_run_id":"50075240676","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2254,"win":28.84,"med":-44.44,"avg":3.84,"pnl":-16747.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
14:37:58  INFO      Mode: morning_prep
14:37:58  INFO        [prep_positions] 2/2 (2 valid)
14:37:58  INFO      Fetching tickers (universe=both)...
14:37:59  INFO        S&P 500: 503
14:37:59  INFO        MidCap 400: 400
14:37:59  INFO        Total: 903 tickers
14:38:00  INFO        [prep_universe] 40/901 (40 valid)
14:38:01  INFO        [prep_universe] 80/901 (80 valid)
14:38:02  INFO        [prep_universe] 120/901 (120 valid)
14:38:03  INFO        [prep_universe] 160/901 (160 valid)
14:38:04  INFO        [prep_universe] 200/901 (199 valid)
14:38:14  INFO        [prep_universe] 240/901 (238 valid)
14:38:24  INFO        [prep_universe] 280/901 (278 valid)
14:38:36  INFO        [prep_universe] 320/901 (318 valid)
14:38:49  INFO        [prep_universe] 360/901 (358 valid)
14:39:02  INFO        [prep_universe] 400/901 (398 valid)
14:39:12  INFO        [prep_universe] 440/901 (438 valid)
14:39:25  INFO        [prep_universe] 480/901 (477 valid)
14:39:38  INFO        [prep_universe] 520/901 (517 valid)
14:39:50  INFO        [prep_universe] 560/901 (557 valid)
14:40:00  INFO        [prep_universe] 600/901 (597 valid)
14:40:13  INFO        [prep_universe] 640/901 (637 valid)
```

### Live options micro (tail)

```text

```

### Paper options bot (tail)

```text

```

---

## Run 20261217T144302Z

- UTC timestamp: `20261217T144302Z`
- GitHub run: [#18807](https://github.com/28twagg-ops/TradingBot/actions/runs/50078391095)
- Run id: `50078391095`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`0s`
- Paper options: exit=`0`, duration=`57s`
- Full logs: `logs/action_runs/20261217T144302Z_live_bot.log`, `logs/action_runs/20261217T144302Z_live_options.log`, `logs/action_runs/20261217T144302Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2032 | 47.6 | -33.3 | +31.9 | $+20,542 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 894 | 58.6 | +50.0 | +49.1 | $+13,341 |
| KEEP-only recent | 709 | 57.1 | +52.4 | +54.0 | $+9,832 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T09:43:07.621797-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":43.3,"phases_s":{"reconcile":0.23,"cancel":0.03,"manage":0.88,"protective_stops":0.28,"scan":40.91,"entries":0.5},"signals":41,"placed":0,"equity":981691.33,"open_positions":3,"pending_orders":0,"open_lots":4,"submitted_today":0,"filled_today":0,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18807","github_run_id":"50078391095","status":"ok","data_quality":{"clean":{"n":2032,"win":47.64,"med":-33.33,"avg":31.9,"pnl":20541.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":894,"win":58.61,"med":50.0,"avg":49.09,"pnl":13341.45},"keep_only_recent":{"n":709,"win":57.12,"med":52.38,"avg":54.03,"pnl":9832.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
14:43:03  INFO      Mode: morning_prep
14:43:03  INFO        Prep cache reused; skipped full universe scan

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                      MORNING_PREP|
|  Time                                                         14:43 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.63|
+========================================================================+

+========================================================================+
|                              MORNING PREP                              |
+========================================================================+
|  Goal                   Precompute exits/signals for next execution run|
|  Plan file                                 logs/plans/morning_plan.json|
|  Regime                                                      CORRECTION|
+========================================================================+

+========================================================================+
|                               PREP CACHE                               |
+========================================================================+
|  Using cached plan                                   yes (fresh (7.3m))|
|  Exit candidates                                                      1|
|  Signal candidates                                                   39|
|  Universe scanned                                                   901|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T09:43:04.702248-05:00 share=25% ===
2026-12-17 09:43:04,702 INFO === options_live_micro LIVE 2026-12-17T09:43:04.702248-05:00 share=25% ===
Live account equity $219.63 cash $153.47 #225458845 options_level=3
2026-12-17 09:43:04,754 INFO Live account equity $219.63 cash $153.47 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 09:43:04,797 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 09:43:04,823 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (277 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     4 | INFO |
| Total closed lots           |  3397 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2032 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=894 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.74 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T144721Z

- UTC timestamp: `20261217T144721Z`
- GitHub run: [#18808](https://github.com/28twagg-ops/TradingBot/actions/runs/50079431536)
- Run id: `50079431536`
- Live bot: exit=`0`, duration=`67s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`38s`
- Full logs: `logs/action_runs/20261217T144721Z_live_bot.log`, `logs/action_runs/20261217T144721Z_live_options.log`, `logs/action_runs/20261217T144721Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T09:48:31.643094-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":28.5,"phases_s":{"reconcile":0.5,"cancel":0.17,"manage":0.71,"protective_stops":0.21,"scan":24.57,"entries":1.71},"signals":41,"placed":0,"equity":981503.25,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":0,"filled_today":0,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18808","github_run_id":"50079431536","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
... (152 earlier lines - see full log file)
+========================================================================+

+========================================================================+
|                              ENTRY ORDERS                              |
+========================================================================+
|    ENTER [eq] ALLE  Pullback50                                   $32.83|
|    BUY SUBMITTED [e~  fill pending — batched confirmation after entries|
|    ENTER [eq] ADP  Pullback50                                    $32.83|
|    BUY SUBMITTED [e~  fill pending — batched confirmation after entries|
|    ENTER [eq] BRK-B  Pullback50                                  $32.83|
|    ENTER [eq] CME  Pullback50                                    $32.83|
|    BUY SUBMITTED [e~  fill pending — batched confirmation after entries|
|    SKIP [eq] DRI  Pullback50                                      cap 3|
|    SKIP [eq] EXPD  Pullback50                                     cap 3|
|    SKIP [eq] GD  Pullback50                                       cap 3|
|    SKIP [eq] HCA  Pullback50                                      cap 3|
|    SKIP [eq] DOC  Pullback50                                      cap 3|
|    SKIP [eq] KR  Pullback50                                       cap 3|
|    SKIP [eq] NDSN  Pullback50                                     cap 3|
|    SKIP [eq] PSA  Pullback50                                      cap 3|
|    SKIP [eq] RMD  Pullback50                                      cap 3|
|    SKIP [eq] RSG  Pullback50                                      cap 3|
|    SKIP [eq] RTX  Pullback50                                      cap 3|
|    SKIP [eq] SPGI  Pullback50                                     cap 3|
|    SKIP [eq] SOLV  Pullback50                                     cap 3|
|    SKIP [eq] UHS  Pullback50                                      cap 3|
|    SKIP [eq] GWW  Pullback50                                      cap 3|
|    SKIP [eq] V  Pullback50                                        cap 3|
|    SKIP [eq] WM  Pullback50                                       cap 3|
|    SKIP [eq] BRKR  Pullback50                                     cap 3|
|    SKIP [eq] COKE  Pullback50                                     cap 3|
|    SKIP [eq] CROX  Pullback50                                     cap 3|
|    SKIP [eq] CUBE  Pullback50                                     cap 3|
|    SKIP [eq] DOCU  Pullback50                                     cap 3|
|    SKIP [eq] EXLS  Pullback50                                     cap 3|
|    SKIP [eq] FBIN  Pullback50                                     cap 3|
|    SKIP [eq] G  Pullback50                                        cap 3|
|    SKIP [eq] H  Pullback50                                        cap 3|
|    SKIP [eq] HQY  Pullback50                                      cap 3|
|    SKIP [eq] LNTH  Pullback50                                     cap 3|
|    SKIP [eq] MEDP  Pullback50                                     cap 3|
|    SKIP [eq] OGS  Pullback50                                      cap 3|
|    SKIP [eq] OPCH  Pullback50                                     cap 3|
|    SKIP [eq] PAG  Pullback50                                      cap 3|
|    SKIP [eq] PVH  Pullback50                                      cap 3|
|    SKIP [eq] SNX  Pullback50                                      cap 3|
|    SKIP [eq] SYNA  Pullback50                                     cap 3|

+========================================================================+
|                         BUY FILL CONFIRMATION                          |
+========================================================================+
|  Pending submits                                                      3|
+------------------------------------------------------------------------+
|  ALLE                                                 still unconfirmed|
|  ADP                                                  still unconfirmed|
|  CME                                                  still unconfirmed|
+========================================================================+
+========================================================================+

+========================================================================+
|                           GTC STOP PLACEMENT                           |
+========================================================================+
|  Waiting 5s for 3 buy submit(s) to settle...                           |
+========================================================================+

+========================================================================+
|                            SESSION SUMMARY                             |
+========================================================================+
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Str~  MomReversal + VolumeSpike (display only — schedule not enforced)|
|  Scanned                                                              0|
|  Signals                                                             39|
|  Entries                                                              0|
|  Buy submits                              0 confirmed  |  3 unconfirmed|
|  Exits                                                                2|
|  Open pos                                                             3|
|  Equity                                                         $218.91|
|  Cash                                                           $120.38|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T09:48:28.533681-05:00 share=25% ===
2026-12-17 09:48:28,533 INFO === options_live_micro LIVE 2026-12-17T09:48:28.533681-05:00 share=25% ===
Live account equity $218.91 cash $120.38 #225458845 options_level=3
2026-12-17 09:48:28,736 INFO Live account equity $218.91 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 09:48:28,941 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 09:48:29,076 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (265 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=218.91 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T145157Z

- UTC timestamp: `20261217T145157Z`
- GitHub run: [#18809](https://github.com/28twagg-ops/TradingBot/actions/runs/50080468344)
- Run id: `50080468344`
- Live bot: exit=`0`, duration=`1s`
- Live options: exit=`0`, duration=`2s`
- Paper options: exit=`0`, duration=`50s`
- Full logs: `logs/action_runs/20261217T145157Z_live_bot.log`, `logs/action_runs/20261217T145157Z_live_options.log`, `logs/action_runs/20261217T145157Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T09:52:03.134414-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (1 new)","elapsed_s":36.9,"phases_s":{"reconcile":0.37,"cancel":0.34,"manage":0.66,"protective_stops":0.44,"scan":33.93,"entries":0.38,"reconcile2":0.18},"signals":41,"placed":1,"equity":981302.76,"open_positions":3,"pending_orders":0,"open_lots":3,"submitted_today":1,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18809","github_run_id":"50080468344","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
14:51:58  INFO      Mode: morning_scan
14:51:58  INFO      Morning scan already completed today (2026-12-17T14:48:28.009314Z) — exits-only pass
14:51:58  INFO        Daily log -> logs/daily/2026-12-17.md
14:51:58  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
14:51:58  INFO        place_all_stops: checking 3 positions...
14:51:58  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
14:51:58  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
14:51:58  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
14:51:58  INFO        [positions] 3/3 (3 valid)
14:51:58  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                      MORNING_SCAN|
|  Time                                                         14:51 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $218.82|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ADP  P&L -0.1%  $-0.02                                            HOLD|
|  CME  P&L -0.0%  $-0.01                                            HOLD|
|  ALLE  P&L +0.0%  $+0.01                                           HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T09:51:59.534250-05:00 share=25% ===
2026-12-17 09:51:59,534 INFO === options_live_micro LIVE 2026-12-17T09:51:59.534250-05:00 share=25% ===
Live account equity $218.83 cash $120.38 #225458845 options_level=3
2026-12-17 09:51:59,927 INFO Live account equity $218.83 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 09:51:59,950 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 09:51:59,967 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (262 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=218.82 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T145702Z

- UTC timestamp: `20261217T145702Z`
- GitHub run: [#18810](https://github.com/28twagg-ops/TradingBot/actions/runs/50081501462)
- Run id: `50081501462`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`61s`
- Full logs: `logs/action_runs/20261217T145702Z_live_bot.log`, `logs/action_runs/20261217T145702Z_live_options.log`, `logs/action_runs/20261217T145702Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T09:57:08.321363-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":46.5,"phases_s":{"reconcile":0.23,"cancel":0.06,"manage":0.35,"protective_stops":0.24,"scan":44.72,"entries":0.29},"signals":41,"placed":0,"equity":981030.43,"open_positions":3,"pending_orders":0,"open_lots":3,"submitted_today":1,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18810","github_run_id":"50081501462","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
14:57:03  INFO      Mode: morning_scan
14:57:03  INFO      Morning scan already completed today (2026-12-17T14:48:28.009314Z) — exits-only pass
14:57:03  INFO        Daily log -> logs/daily/2026-12-17.md
14:57:03  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
14:57:03  INFO        place_all_stops: checking 3 positions...
14:57:03  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
14:57:03  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
14:57:03  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
14:57:04  INFO        [positions] 3/3 (3 valid)
14:57:04  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                      MORNING_SCAN|
|  Time                                                         14:57 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $218.70|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ADP  P&L -0.2%  $-0.08                                            HOLD|
|  ALLE  P&L -0.2%  $-0.05                                           HOLD|
|  CME  P&L -0.0%  $-0.00                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T09:57:05.039167-05:00 share=25% ===
2026-12-17 09:57:05,039 INFO === options_live_micro LIVE 2026-12-17T09:57:05.039167-05:00 share=25% ===
Live account equity $218.71 cash $120.38 #225458845 options_level=3
2026-12-17 09:57:05,075 INFO Live account equity $218.71 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 09:57:05,104 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 09:57:05,123 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (263 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=218.7 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T150208Z

- UTC timestamp: `20261217T150208Z`
- GitHub run: [#18811](https://github.com/28twagg-ops/TradingBot/actions/runs/50082538688)
- Run id: `50082538688`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`33s`
- Full logs: `logs/action_runs/20261217T150208Z_live_bot.log`, `logs/action_runs/20261217T150208Z_live_options.log`, `logs/action_runs/20261217T150208Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T10:02:14.036648-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":23.5,"phases_s":{"reconcile":0.47,"cancel":0.19,"manage":0.65,"protective_stops":0.39,"scan":19.59,"entries":1.71},"signals":41,"placed":0,"equity":981039.25,"open_positions":3,"pending_orders":0,"open_lots":3,"submitted_today":1,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18811","github_run_id":"50082538688","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
15:02:09  INFO      Mode: exits
15:02:09  INFO        Daily log -> logs/daily/2026-12-17.md
15:02:09  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
15:02:09  INFO        place_all_stops: checking 3 positions...
15:02:09  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
15:02:09  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
15:02:09  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
15:02:10  INFO        [positions] 3/3 (3 valid)
15:02:10  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         15:02 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $218.83|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.4%  $-0.13                                            HOLD|
|  ALLE  P&L +0.1%  $+0.02                                           HOLD|
|  ADP  P&L +0.3%  $+0.09                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T10:02:11.119350-05:00 share=25% ===
2026-12-17 10:02:11,119 INFO === options_live_micro LIVE 2026-12-17T10:02:11.119350-05:00 share=25% ===
Live account equity $218.81 cash $120.38 #225458845 options_level=3
2026-12-17 10:02:11,232 INFO Live account equity $218.81 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 10:02:11,328 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 10:02:11,392 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (263 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=218.81 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T150712Z

- UTC timestamp: `20261217T150712Z`
- GitHub run: [#18812](https://github.com/28twagg-ops/TradingBot/actions/runs/50083638286)
- Run id: `50083638286`
- Live bot: exit=`0`, duration=`1s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`46s`
- Full logs: `logs/action_runs/20261217T150712Z_live_bot.log`, `logs/action_runs/20261217T150712Z_live_options.log`, `logs/action_runs/20261217T150712Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T10:07:16.364184-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":35.3,"phases_s":{"reconcile":0.32,"cancel":0.08,"manage":0.41,"protective_stops":0.28,"scan":28.28,"entries":5.44},"signals":41,"placed":0,"equity":981075.72,"open_positions":3,"pending_orders":0,"open_lots":3,"submitted_today":1,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18812","github_run_id":"50083638286","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
15:07:12  INFO      Mode: exits
15:07:13  INFO        Daily log -> logs/daily/2026-12-17.md
15:07:13  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
15:07:13  INFO        place_all_stops: checking 3 positions...
15:07:13  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
15:07:13  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
15:07:13  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
15:07:13  INFO        [positions] 3/3 (3 valid)
15:07:13  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         15:07 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $218.98|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.4%  $-0.14                                            HOLD|
|  ALLE  P&L +0.4%  $+0.12                                           HOLD|
|  ADP  P&L +0.5%  $+0.16                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T10:07:14.089624-05:00 share=25% ===
2026-12-17 10:07:14,089 INFO === options_live_micro LIVE 2026-12-17T10:07:14.089624-05:00 share=25% ===
Live account equity $218.97 cash $120.38 #225458845 options_level=3
2026-12-17 10:07:14,162 INFO Live account equity $218.97 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 10:07:14,228 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 10:07:14,274 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (263 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=218.98 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T151204Z

- UTC timestamp: `20261217T151204Z`
- GitHub run: [#18813](https://github.com/28twagg-ops/TradingBot/actions/runs/50084727790)
- Run id: `50084727790`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`40s`
- Full logs: `logs/action_runs/20261217T151204Z_live_bot.log`, `logs/action_runs/20261217T151204Z_live_options.log`, `logs/action_runs/20261217T151204Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T10:12:08.978311-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":31.5,"phases_s":{"reconcile":0.52,"cancel":0.13,"manage":0.68,"protective_stops":0.37,"scan":23.42,"entries":5.65},"signals":41,"placed":0,"equity":981054.32,"open_positions":3,"pending_orders":0,"open_lots":3,"submitted_today":1,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18813","github_run_id":"50084727790","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
15:12:05  INFO      Mode: exits
15:12:05  INFO        Daily log -> logs/daily/2026-12-17.md
15:12:05  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
15:12:05  INFO        place_all_stops: checking 3 positions...
15:12:05  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
15:12:05  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
15:12:05  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
15:12:05  INFO        [positions] 3/3 (3 valid)
15:12:06  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         15:12 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.13|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.2%  $-0.07                                            HOLD|
|  ADP  P&L +0.4%  $+0.15                                            HOLD|
|  ALLE  P&L +0.6%  $+0.21                                           HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T10:12:06.689593-05:00 share=25% ===
2026-12-17 10:12:06,689 INFO === options_live_micro LIVE 2026-12-17T10:12:06.689593-05:00 share=25% ===
Live account equity $219.13 cash $120.38 #225458845 options_level=3
2026-12-17 10:12:06,792 INFO Live account equity $219.13 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 10:12:06,880 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 10:12:06,937 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (263 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.13 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T151721Z

- UTC timestamp: `20261217T151721Z`
- GitHub run: [#18814](https://github.com/28twagg-ops/TradingBot/actions/runs/50085801186)
- Run id: `50085801186`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`52s`
- Full logs: `logs/action_runs/20261217T151721Z_live_bot.log`, `logs/action_runs/20261217T151721Z_live_options.log`, `logs/action_runs/20261217T151721Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T10:17:27.123666-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (1 new)","elapsed_s":41.7,"phases_s":{"reconcile":0.49,"cancel":0.27,"manage":1.16,"protective_stops":0.49,"scan":24.97,"entries":12.35,"reconcile2":0.96},"signals":41,"placed":1,"equity":981121.72,"open_positions":3,"pending_orders":1,"open_lots":3,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18814","github_run_id":"50085801186","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
15:17:22  INFO      Mode: exits
15:17:22  INFO        Daily log -> logs/daily/2026-12-17.md
15:17:22  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
15:17:22  INFO        place_all_stops: checking 3 positions...
15:17:22  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
15:17:22  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
15:17:22  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
15:17:23  INFO        [positions] 3/3 (3 valid)
15:17:23  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         15:17 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.21|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.1%  $-0.04                                            HOLD|
|  ADP  P&L +0.6%  $+0.18                                            HOLD|
|  ALLE  P&L +0.7%  $+0.23                                           HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T10:17:24.339621-05:00 share=25% ===
2026-12-17 10:17:24,339 INFO === options_live_micro LIVE 2026-12-17T10:17:24.339621-05:00 share=25% ===
Live account equity $219.21 cash $120.38 #225458845 options_level=3
2026-12-17 10:17:24,551 INFO Live account equity $219.21 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 10:17:24,758 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 10:17:24,894 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (270 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.21 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T152154Z

- UTC timestamp: `20261217T152154Z`
- GitHub run: [#18815](https://github.com/28twagg-ops/TradingBot/actions/runs/50086891643)
- Run id: `50086891643`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`40s`
- Full logs: `logs/action_runs/20261217T152154Z_live_bot.log`, `logs/action_runs/20261217T152154Z_live_options.log`, `logs/action_runs/20261217T152154Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T10:21:59.885431-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":31.0,"phases_s":{"reconcile":0.7,"cancel":0.17,"manage":1.02,"protective_stops":0.7,"scan":19.32,"entries":7.61,"reconcile2":0.47},"signals":41,"placed":0,"equity":981117.77,"open_positions":3,"pending_orders":1,"open_lots":3,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18815","github_run_id":"50086891643","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
15:21:55  INFO      Mode: exits
15:21:55  INFO        Daily log -> logs/daily/2026-12-17.md
15:21:55  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
15:21:55  INFO        place_all_stops: checking 3 positions...
15:21:55  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
15:21:55  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
15:21:55  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
15:21:56  INFO        [positions] 3/3 (3 valid)
15:21:56  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         15:21 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.24|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.0%  $-0.01                                            HOLD|
|  ADP  P&L +0.6%  $+0.19                                            HOLD|
|  ALLE  P&L +0.7%  $+0.22                                           HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T10:21:57.199731-05:00 share=25% ===
2026-12-17 10:21:57,199 INFO === options_live_micro LIVE 2026-12-17T10:21:57.199731-05:00 share=25% ===
Live account equity $219.24 cash $120.38 #225458845 options_level=3
2026-12-17 10:21:57,395 INFO Live account equity $219.24 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 10:21:57,571 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 10:21:57,690 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (271 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.24 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T152735Z

- UTC timestamp: `20261217T152735Z`
- GitHub run: [#18816](https://github.com/28twagg-ops/TradingBot/actions/runs/50087975661)
- Run id: `50087975661`
- Live bot: exit=`0`, duration=`3s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`47s`
- Full logs: `logs/action_runs/20261217T152735Z_live_bot.log`, `logs/action_runs/20261217T152735Z_live_options.log`, `logs/action_runs/20261217T152735Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T10:27:41.340097-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":36.9,"phases_s":{"reconcile":0.5,"cancel":0.19,"manage":0.9,"protective_stops":0.29,"scan":24.78,"entries":8.64,"reconcile2":0.5},"signals":41,"placed":0,"equity":981108.22,"open_positions":3,"pending_orders":1,"open_lots":3,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18816","github_run_id":"50087975661","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
15:27:36  INFO      Mode: exits
15:27:37  INFO        Daily log -> logs/daily/2026-12-17.md
15:27:37  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
15:27:37  INFO        place_all_stops: checking 3 positions...
15:27:37  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
15:27:37  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
15:27:37  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
15:27:37  INFO        [positions] 3/3 (3 valid)
15:27:38  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         15:27 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.26|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L +0.1%  $+0.03                                            HOLD|
|  ALLE  P&L +0.6%  $+0.19                                           HOLD|
|  ADP  P&L +0.6%  $+0.20                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T10:27:38.577508-05:00 share=25% ===
2026-12-17 10:27:38,577 INFO === options_live_micro LIVE 2026-12-17T10:27:38.577508-05:00 share=25% ===
Live account equity $219.26 cash $120.38 #225458845 options_level=3
2026-12-17 10:27:38,775 INFO Live account equity $219.26 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 10:27:38,974 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 10:27:39,107 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (271 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.26 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T153201Z

- UTC timestamp: `20261217T153201Z`
- GitHub run: [#18817](https://github.com/28twagg-ops/TradingBot/actions/runs/50089056590)
- Run id: `50089056590`
- Live bot: exit=`0`, duration=`1s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`65s`
- Full logs: `logs/action_runs/20261217T153201Z_live_bot.log`, `logs/action_runs/20261217T153201Z_live_options.log`, `logs/action_runs/20261217T153201Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T10:32:06.666671-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":50.4,"phases_s":{"reconcile":0.48,"cancel":0.15,"manage":0.64,"protective_stops":0.76,"scan":44.5,"entries":2.94,"reconcile2":0.15},"signals":41,"placed":0,"equity":981209.72,"open_positions":3,"pending_orders":1,"open_lots":3,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18817","github_run_id":"50089056590","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
15:32:01  INFO      Mode: exits
15:32:02  INFO        Daily log -> logs/daily/2026-12-17.md
15:32:02  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
15:32:02  INFO        place_all_stops: checking 3 positions...
15:32:02  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
15:32:02  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
15:32:02  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
15:32:02  INFO        [positions] 3/3 (3 valid)
15:32:02  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         15:32 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.27|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L +0.1%  $+0.02                                            HOLD|
|  ALLE  P&L +0.6%  $+0.18                                           HOLD|
|  ADP  P&L +0.7%  $+0.22                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T10:32:03.298404-05:00 share=25% ===
2026-12-17 10:32:03,298 INFO === options_live_micro LIVE 2026-12-17T10:32:03.298404-05:00 share=25% ===
Live account equity $219.27 cash $120.38 #225458845 options_level=3
2026-12-17 10:32:03,332 INFO Live account equity $219.27 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 10:32:03,357 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 10:32:03,375 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (271 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.27 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T153653Z

- UTC timestamp: `20261217T153653Z`
- GitHub run: [#18818](https://github.com/28twagg-ops/TradingBot/actions/runs/50090148778)
- Run id: `50090148778`
- Live bot: exit=`0`, duration=`1s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`45s`
- Full logs: `logs/action_runs/20261217T153653Z_live_bot.log`, `logs/action_runs/20261217T153653Z_live_options.log`, `logs/action_runs/20261217T153653Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T10:36:57.500014-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":34.0,"phases_s":{"reconcile":0.27,"cancel":0.08,"manage":0.37,"protective_stops":0.27,"scan":28.51,"entries":3.76,"reconcile2":0.22},"signals":41,"placed":0,"equity":981492.22,"open_positions":3,"pending_orders":1,"open_lots":3,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18818","github_run_id":"50090148778","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
15:36:54  INFO      Mode: exits
15:36:54  INFO        Daily log -> logs/daily/2026-12-17.md
15:36:54  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
15:36:54  INFO        place_all_stops: checking 3 positions...
15:36:54  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
15:36:54  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
15:36:54  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
15:36:54  INFO        [positions] 3/3 (3 valid)
15:36:54  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         15:36 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.26|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L +0.0%  $+0.00                                            HOLD|
|  ALLE  P&L +0.4%  $+0.12                                           HOLD|
|  ADP  P&L +0.9%  $+0.30                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T10:36:55.348182-05:00 share=25% ===
2026-12-17 10:36:55,348 INFO === options_live_micro LIVE 2026-12-17T10:36:55.348182-05:00 share=25% ===
Live account equity $219.26 cash $120.38 #225458845 options_level=3
2026-12-17 10:36:55,407 INFO Live account equity $219.26 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 10:36:55,446 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 10:36:55,471 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (271 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.26 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T154211Z

- UTC timestamp: `20261217T154211Z`
- GitHub run: [#18819](https://github.com/28twagg-ops/TradingBot/actions/runs/50091240507)
- Run id: `50091240507`
- Live bot: exit=`0`, duration=`3s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`48s`
- Full logs: `logs/action_runs/20261217T154211Z_live_bot.log`, `logs/action_runs/20261217T154211Z_live_options.log`, `logs/action_runs/20261217T154211Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T10:42:17.279502-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":37.0,"phases_s":{"reconcile":0.36,"cancel":0.16,"manage":0.76,"protective_stops":0.21,"scan":28.75,"entries":5.57,"reconcile2":0.32},"signals":41,"placed":0,"equity":981439.72,"open_positions":3,"pending_orders":1,"open_lots":3,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18819","github_run_id":"50091240507","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
15:42:12  INFO      Mode: exits
15:42:13  INFO        Daily log -> logs/daily/2026-12-17.md
15:42:13  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
15:42:13  INFO        place_all_stops: checking 3 positions...
15:42:13  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
15:42:13  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
15:42:13  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
15:42:13  INFO        [positions] 3/3 (3 valid)
15:42:13  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         15:42 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.21|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.1%  $-0.05                                            HOLD|
|  ALLE  P&L +0.4%  $+0.13                                           HOLD|
|  ADP  P&L +0.9%  $+0.28                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T10:42:14.587777-05:00 share=25% ===
2026-12-17 10:42:14,587 INFO === options_live_micro LIVE 2026-12-17T10:42:14.587777-05:00 share=25% ===
Live account equity $219.21 cash $120.38 #225458845 options_level=3
2026-12-17 10:42:14,728 INFO Live account equity $219.21 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 10:42:14,854 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 10:42:14,937 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (271 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.21 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T154711Z

- UTC timestamp: `20261217T154711Z`
- GitHub run: [#18820](https://github.com/28twagg-ops/TradingBot/actions/runs/50092313480)
- Run id: `50092313480`
- Live bot: exit=`0`, duration=`3s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`64s`
- Full logs: `logs/action_runs/20261217T154711Z_live_bot.log`, `logs/action_runs/20261217T154711Z_live_options.log`, `logs/action_runs/20261217T154711Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T10:47:18.159993-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":50.4,"phases_s":{"reconcile":0.57,"cancel":0.16,"manage":0.97,"protective_stops":0.32,"scan":44.53,"entries":2.09,"reconcile2":0.65},"signals":41,"placed":0,"equity":981460.69,"open_positions":3,"pending_orders":1,"open_lots":3,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18820","github_run_id":"50092313480","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
15:47:12  INFO      Mode: exits
15:47:13  INFO        Daily log -> logs/daily/2026-12-17.md
15:47:13  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
15:47:13  INFO        place_all_stops: checking 3 positions...
15:47:13  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
15:47:13  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
15:47:13  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
15:47:13  INFO        [positions] 3/3 (3 valid)
15:47:14  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         15:47 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.11|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.3%  $-0.09                                            HOLD|
|  ALLE  P&L +0.3%  $+0.09                                           HOLD|
|  ADP  P&L +0.9%  $+0.28                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T10:47:14.789073-05:00 share=25% ===
2026-12-17 10:47:14,789 INFO === options_live_micro LIVE 2026-12-17T10:47:14.789073-05:00 share=25% ===
Live account equity $219.12 cash $120.38 #225458845 options_level=3
2026-12-17 10:47:14,999 INFO Live account equity $219.12 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 10:47:15,205 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 10:47:15,344 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (271 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.12 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T155154Z

- UTC timestamp: `20261217T155154Z`
- GitHub run: [#18821](https://github.com/28twagg-ops/TradingBot/actions/runs/50093384781)
- Run id: `50093384781`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`0s`
- Paper options: exit=`0`, duration=`56s`
- Full logs: `logs/action_runs/20261217T155154Z_live_bot.log`, `logs/action_runs/20261217T155154Z_live_options.log`, `logs/action_runs/20261217T155154Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T10:51:59.162758-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":42.7,"phases_s":{"reconcile":0.27,"cancel":0.07,"manage":0.53,"protective_stops":0.11,"scan":40.35,"entries":0.44,"reconcile2":0.25},"signals":41,"placed":0,"equity":981554.46,"open_positions":3,"pending_orders":1,"open_lots":3,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18821","github_run_id":"50093384781","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
15:51:55  INFO      Mode: exits
15:51:55  INFO        Daily log -> logs/daily/2026-12-17.md
15:51:55  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
15:51:55  INFO        place_all_stops: checking 3 positions...
15:51:55  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
15:51:55  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
15:51:55  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
15:51:55  INFO        [positions] 3/3 (3 valid)
15:51:55  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         15:51 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.15|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.3%  $-0.09                                            HOLD|
|  ALLE  P&L +0.4%  $+0.12                                           HOLD|
|  ADP  P&L +0.9%  $+0.28                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T10:51:56.688021-05:00 share=25% ===
2026-12-17 10:51:56,688 INFO === options_live_micro LIVE 2026-12-17T10:51:56.688021-05:00 share=25% ===
Live account equity $219.15 cash $120.38 #225458845 options_level=3
2026-12-17 10:51:56,719 INFO Live account equity $219.15 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 10:51:56,747 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 10:51:56,764 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (271 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.15 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T155649Z

- UTC timestamp: `20261217T155649Z`
- GitHub run: [#18822](https://github.com/28twagg-ops/TradingBot/actions/runs/50094453452)
- Run id: `50094453452`
- Live bot: exit=`0`, duration=`1s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`42s`
- Full logs: `logs/action_runs/20261217T155649Z_live_bot.log`, `logs/action_runs/20261217T155649Z_live_options.log`, `logs/action_runs/20261217T155649Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T10:56:53.697545-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":30.4,"phases_s":{"reconcile":0.16,"cancel":0.05,"manage":0.3,"protective_stops":0.07,"scan":28.7,"entries":0.4,"reconcile2":0.13},"signals":41,"placed":0,"equity":981550.22,"open_positions":3,"pending_orders":1,"open_lots":3,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18822","github_run_id":"50094453452","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
15:56:50  INFO      Mode: exits
15:56:50  INFO        Daily log -> logs/daily/2026-12-17.md
15:56:50  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
15:56:50  INFO        place_all_stops: checking 3 positions...
15:56:50  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
15:56:50  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
15:56:50  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
15:56:50  INFO        [positions] 3/3 (3 valid)
15:56:50  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         15:56 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.07|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.4%  $-0.13                                            HOLD|
|  ALLE  P&L +0.3%  $+0.11                                           HOLD|
|  ADP  P&L +0.7%  $+0.24                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T10:56:51.422465-05:00 share=25% ===
2026-12-17 10:56:51,422 INFO === options_live_micro LIVE 2026-12-17T10:56:51.422465-05:00 share=25% ===
Live account equity $219.07 cash $120.38 #225458845 options_level=3
2026-12-17 10:56:51,471 INFO Live account equity $219.07 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 10:56:51,513 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 10:56:51,536 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (271 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.07 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T160200Z

- UTC timestamp: `20261217T160200Z`
- GitHub run: [#18823](https://github.com/28twagg-ops/TradingBot/actions/runs/50095355175)
- Run id: `50095355175`
- Live bot: exit=`0`, duration=`1s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`52s`
- Full logs: `logs/action_runs/20261217T160200Z_live_bot.log`, `logs/action_runs/20261217T160200Z_live_options.log`, `logs/action_runs/20261217T160200Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T11:02:05.990810-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":37.9,"phases_s":{"reconcile":0.78,"cancel":0.07,"manage":0.49,"protective_stops":0.82,"scan":34.04,"entries":0.71,"reconcile2":0.14},"signals":41,"placed":0,"equity":981593.21,"open_positions":3,"pending_orders":1,"open_lots":3,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18823","github_run_id":"50095355175","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
16:02:01  INFO      Mode: exits
16:02:01  INFO        Daily log -> logs/daily/2026-12-17.md
16:02:01  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
16:02:01  INFO        place_all_stops: checking 3 positions...
16:02:01  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
16:02:01  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
16:02:01  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
16:02:01  INFO        [positions] 3/3 (3 valid)
16:02:01  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         16:02 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.04|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.3%  $-0.09                                            HOLD|
|  ALLE  P&L +0.2%  $+0.08                                           HOLD|
|  ADP  P&L +0.7%  $+0.22                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T11:02:02.425038-05:00 share=25% ===
2026-12-17 11:02:02,425 INFO === options_live_micro LIVE 2026-12-17T11:02:02.425038-05:00 share=25% ===
Live account equity $219.05 cash $120.38 #225458845 options_level=3
2026-12-17 11:02:02,498 INFO Live account equity $219.05 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 11:02:02,537 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 11:02:02,561 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (271 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.04 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T160659Z

- UTC timestamp: `20261217T160659Z`
- GitHub run: [#18824](https://github.com/28twagg-ops/TradingBot/actions/runs/50095991885)
- Run id: `50095991885`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`0s`
- Paper options: exit=`0`, duration=`50s`
- Full logs: `logs/action_runs/20261217T160659Z_live_bot.log`, `logs/action_runs/20261217T160659Z_live_options.log`, `logs/action_runs/20261217T160659Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T11:07:04.320703-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":37.1,"phases_s":{"reconcile":0.66,"cancel":0.38,"manage":0.46,"protective_stops":0.4,"scan":33.63,"entries":0.59,"reconcile2":0.32},"signals":41,"placed":0,"equity":981611.22,"open_positions":3,"pending_orders":1,"open_lots":3,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18824","github_run_id":"50095991885","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
16:07:00  INFO      Mode: exits
16:07:00  INFO        Daily log -> logs/daily/2026-12-17.md
16:07:00  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
16:07:00  INFO        place_all_stops: checking 3 positions...
16:07:00  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
16:07:00  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
16:07:00  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
16:07:00  INFO        [positions] 3/3 (3 valid)
16:07:00  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         16:07 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.11|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.3%  $-0.10                                            HOLD|
|  ALLE  P&L +0.3%  $+0.11                                           HOLD|
|  ADP  P&L +0.8%  $+0.25                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T11:07:01.726984-05:00 share=25% ===
2026-12-17 11:07:01,727 INFO === options_live_micro LIVE 2026-12-17T11:07:01.726984-05:00 share=25% ===
Live account equity $219.11 cash $120.38 #225458845 options_level=3
2026-12-17 11:07:01,777 INFO Live account equity $219.11 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 11:07:01,820 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 11:07:01,846 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (271 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.11 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T161200Z

- UTC timestamp: `20261217T161200Z`
- GitHub run: [#18825](https://github.com/28twagg-ops/TradingBot/actions/runs/50097198506)
- Run id: `50097198506`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`2s`
- Paper options: exit=`0`, duration=`66s`
- Full logs: `logs/action_runs/20261217T161200Z_live_bot.log`, `logs/action_runs/20261217T161200Z_live_options.log`, `logs/action_runs/20261217T161200Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T11:12:08.792879-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":50.9,"phases_s":{"reconcile":0.75,"cancel":0.19,"manage":1.1,"protective_stops":0.48,"scan":45.02,"entries":1.48,"reconcile2":0.55},"signals":41,"placed":0,"equity":981572.74,"open_positions":3,"pending_orders":1,"open_lots":3,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18825","github_run_id":"50097198506","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
16:12:02  INFO      Mode: exits
16:12:02  INFO        Daily log -> logs/daily/2026-12-17.md
16:12:02  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
16:12:02  INFO        place_all_stops: checking 3 positions...
16:12:02  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
16:12:02  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
16:12:02  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
16:12:03  INFO        [positions] 3/3 (3 valid)
16:12:03  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         16:12 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.15|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.3%  $-0.09                                            HOLD|
|  ALLE  P&L +0.3%  $+0.10                                           HOLD|
|  ADP  P&L +0.9%  $+0.30                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T11:12:04.572363-05:00 share=25% ===
2026-12-17 11:12:04,572 INFO === options_live_micro LIVE 2026-12-17T11:12:04.572363-05:00 share=25% ===
Live account equity $219.14 cash $120.38 #225458845 options_level=3
2026-12-17 11:12:04,794 INFO Live account equity $219.14 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 11:12:05,008 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 11:12:05,148 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (271 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.15 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T161714Z

- UTC timestamp: `20261217T161714Z`
- GitHub run: [#18826](https://github.com/28twagg-ops/TradingBot/actions/runs/50098336358)
- Run id: `50098336358`
- Live bot: exit=`0`, duration=`1s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`42s`
- Full logs: `logs/action_runs/20261217T161714Z_live_bot.log`, `logs/action_runs/20261217T161714Z_live_options.log`, `logs/action_runs/20261217T161714Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T11:17:18.513133-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":30.9,"phases_s":{"reconcile":0.26,"cancel":0.08,"manage":0.4,"protective_stops":0.13,"scan":28.81,"entries":0.37,"reconcile2":0.19},"signals":41,"placed":0,"equity":981513.72,"open_positions":3,"pending_orders":1,"open_lots":3,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18826","github_run_id":"50098336358","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
16:17:15  INFO      Mode: exits
16:17:15  INFO        Daily log -> logs/daily/2026-12-17.md
16:17:15  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
16:17:15  INFO        place_all_stops: checking 3 positions...
16:17:15  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
16:17:15  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
16:17:15  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
16:17:15  INFO        [positions] 3/3 (3 valid)
16:17:15  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         16:17 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.14|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.3%  $-0.10                                            HOLD|
|  ALLE  P&L +0.2%  $+0.07                                           HOLD|
|  ADP  P&L +1.0%  $+0.33                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T11:17:16.149716-05:00 share=25% ===
2026-12-17 11:17:16,149 INFO === options_live_micro LIVE 2026-12-17T11:17:16.149716-05:00 share=25% ===
Live account equity $219.15 cash $120.38 #225458845 options_level=3
2026-12-17 11:17:16,182 INFO Live account equity $219.15 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 11:17:16,207 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 11:17:16,224 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (271 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.14 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T162205Z

- UTC timestamp: `20261217T162205Z`
- GitHub run: [#18827](https://github.com/28twagg-ops/TradingBot/actions/runs/50099437199)
- Run id: `50099437199`
- Live bot: exit=`0`, duration=`3s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`57s`
- Full logs: `logs/action_runs/20261217T162205Z_live_bot.log`, `logs/action_runs/20261217T162205Z_live_options.log`, `logs/action_runs/20261217T162205Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T11:22:12.539085-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":41.7,"phases_s":{"reconcile":0.41,"cancel":0.13,"manage":0.84,"protective_stops":0.29,"scan":37.22,"entries":1.21,"reconcile2":0.4},"signals":41,"placed":0,"equity":981468.22,"open_positions":3,"pending_orders":1,"open_lots":3,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18827","github_run_id":"50099437199","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
16:22:06  INFO      Mode: exits
16:22:07  INFO        Daily log -> logs/daily/2026-12-17.md
16:22:07  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
16:22:07  INFO        place_all_stops: checking 3 positions...
16:22:07  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
16:22:07  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
16:22:07  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
16:22:07  INFO        [positions] 3/3 (3 valid)
16:22:08  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         16:22 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.27|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.2%  $-0.06                                            HOLD|
|  ALLE  P&L +0.4%  $+0.14                                           HOLD|
|  ADP  P&L +1.1%  $+0.36                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T11:22:08.965855-05:00 share=25% ===
2026-12-17 11:22:08,965 INFO === options_live_micro LIVE 2026-12-17T11:22:08.965855-05:00 share=25% ===
Live account equity $219.26 cash $120.38 #225458845 options_level=3
2026-12-17 11:22:09,147 INFO Live account equity $219.26 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 11:22:09,306 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 11:22:09,412 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (271 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.26 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T162655Z

- UTC timestamp: `20261217T162655Z`
- GitHub run: [#18828](https://github.com/28twagg-ops/TradingBot/actions/runs/50100545453)
- Run id: `50100545453`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`44s`
- Full logs: `logs/action_runs/20261217T162655Z_live_bot.log`, `logs/action_runs/20261217T162655Z_live_options.log`, `logs/action_runs/20261217T162655Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T11:27:01.031974-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":32.7,"phases_s":{"reconcile":0.42,"cancel":0.19,"manage":0.69,"protective_stops":0.67,"scan":28.41,"entries":0.81,"reconcile2":0.29},"signals":41,"placed":0,"equity":981419.22,"open_positions":3,"pending_orders":1,"open_lots":3,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18828","github_run_id":"50100545453","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
16:26:56  INFO      Mode: exits
16:26:57  INFO        Daily log -> logs/daily/2026-12-17.md
16:26:57  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
16:26:57  INFO        place_all_stops: checking 3 positions...
16:26:57  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
16:26:57  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
16:26:57  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
16:26:57  INFO        [positions] 3/3 (3 valid)
16:26:57  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         16:26 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.26|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.2%  $-0.07                                            HOLD|
|  ALLE  P&L +0.5%  $+0.16                                           HOLD|
|  ADP  P&L +1.0%  $+0.32                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T11:26:58.341806-05:00 share=25% ===
2026-12-17 11:26:58,341 INFO === options_live_micro LIVE 2026-12-17T11:26:58.341806-05:00 share=25% ===
Live account equity $219.26 cash $120.38 #225458845 options_level=3
2026-12-17 11:26:58,485 INFO Live account equity $219.26 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 11:26:58,616 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 11:26:58,704 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (271 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.26 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T163204Z

- UTC timestamp: `20261217T163204Z`
- GitHub run: [#18829](https://github.com/28twagg-ops/TradingBot/actions/runs/50101640061)
- Run id: `50101640061`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`52s`
- Full logs: `logs/action_runs/20261217T163204Z_live_bot.log`, `logs/action_runs/20261217T163204Z_live_options.log`, `logs/action_runs/20261217T163204Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2034 | 47.7 | -33.3 | +32.0 | $+20,672 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 895 | 58.7 | +50.0 | +49.2 | $+13,415 |
| KEEP-only recent | 710 | 57.2 | +52.4 | +54.1 | $+9,906 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T11:32:10.492316-05:00","date":"2026-12-17","mode":"entry+manage","header":"entry+manage (0 new)","elapsed_s":38.4,"phases_s":{"reconcile":0.67,"cancel":0.31,"manage":0.77,"protective_stops":0.29,"scan":34.2,"entries":0.85,"reconcile2":0.42},"signals":41,"placed":0,"equity":981545.22,"open_positions":3,"pending_orders":1,"open_lots":3,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":["S165:SHOP","S164:SHOP","S168:SHOP","S167:SHOP","S350:SHOP","S352:SHOP","S356:SHOP","S357:SHOP"],"github_run":"18829","github_run_id":"50101640061","status":"ok","data_quality":{"clean":{"n":2034,"win":47.69,"med":-33.33,"avg":31.98,"pnl":20671.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":895,"win":58.66,"med":50.0,"avg":49.17,"pnl":13415.45},"keep_only_recent":{"n":710,"win":57.18,"med":52.38,"avg":54.12,"pnl":9906.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
16:32:05  INFO      Mode: exits
16:32:05  INFO        Daily log -> logs/daily/2026-12-17.md
16:32:05  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
16:32:05  INFO        place_all_stops: checking 3 positions...
16:32:05  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
16:32:05  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
16:32:05  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
16:32:06  INFO        [positions] 3/3 (3 valid)
16:32:06  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         16:32 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.33|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.2%  $-0.06                                            HOLD|
|  ALLE  P&L +0.5%  $+0.17                                           HOLD|
|  ADP  P&L +1.2%  $+0.38                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T11:32:07.015604-05:00 share=25% ===
2026-12-17 11:32:07,015 INFO === options_live_micro LIVE 2026-12-17T11:32:07.015604-05:00 share=25% ===
Live account equity $219.33 cash $120.38 #225458845 options_level=3
2026-12-17 11:32:07,192 INFO Live account equity $219.33 cash $120.38 #225458845 options_level=3
Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
2026-12-17 11:32:07,329 INFO Live micro: new entries paused (LIVE_OPTIONS_ENTRIES=0); manage/orphans only
Live micro done. open_options=0 lots=0
2026-12-17 11:32:07,420 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (277 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     3 | INFO |
| Total closed lots           |  3399 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2034 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=895 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.33 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T163709Z

- UTC timestamp: `20261217T163709Z`
- GitHub run: [#18830](https://github.com/28twagg-ops/TradingBot/actions/runs/50102741941)
- Run id: `50102741941`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`0s`
- Paper options: exit=`0`, duration=`14s`
- Full logs: `logs/action_runs/20261217T163709Z_live_bot.log`, `logs/action_runs/20261217T163709Z_live_options.log`, `logs/action_runs/20261217T163709Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T11:37:14.562459-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":1.2,"phases_s":{"reconcile":0.11,"cancel":0.1,"manage":0.29,"protective_stops":0.25},"signals":0,"placed":0,"equity":981693.7,"open_positions":2,"pending_orders":1,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18830","github_run_id":"50102741941","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
16:37:10  INFO      Mode: exits
16:37:10  INFO        Daily log -> logs/daily/2026-12-17.md
16:37:10  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
16:37:10  INFO        place_all_stops: checking 3 positions...
16:37:10  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
16:37:10  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
16:37:10  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
16:37:10  INFO        [positions] 3/3 (3 valid)
16:37:10  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         16:37 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.40|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.0%  $-0.02                                            HOLD|
|  ALLE  P&L +0.4%  $+0.14                                           HOLD|
|  ADP  P&L +1.3%  $+0.44                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T11:37:11.687203-05:00 share=25% ===
2026-12-17 11:37:11,687 INFO === options_live_micro LIVE 2026-12-17T11:37:11.687203-05:00 share=25% ===
Live account equity $219.40 cash $120.38 #225458845 options_level=3
2026-12-17 11:37:11,732 INFO Live account equity $219.40 cash $120.38 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 11:37:11,770 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 11:37:11,782 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (267 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.4 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T164232Z

- UTC timestamp: `20261217T164232Z`
- GitHub run: [#18831](https://github.com/28twagg-ops/TradingBot/actions/runs/50103817127)
- Run id: `50103817127`
- Live bot: exit=`0`, duration=`3s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`13s`
- Full logs: `logs/action_runs/20261217T164232Z_live_bot.log`, `logs/action_runs/20261217T164232Z_live_options.log`, `logs/action_runs/20261217T164232Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T11:42:38.289376-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":2.5,"phases_s":{"reconcile":0.46,"cancel":0.22,"manage":0.88,"protective_stops":0.26},"signals":0,"placed":0,"equity":981642.7,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18831","github_run_id":"50103817127","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
16:42:33  INFO      Mode: exits
16:42:34  INFO        Daily log -> logs/daily/2026-12-17.md
16:42:34  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
16:42:34  INFO        place_all_stops: checking 3 positions...
16:42:34  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
16:42:34  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
16:42:34  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
16:42:34  INFO        [positions] 3/3 (3 valid)
16:42:34  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         16:42 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.44|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L +0.0%  $+0.00                                            HOLD|
|  ALLE  P&L +0.5%  $+0.15                                           HOLD|
|  ADP  P&L +1.3%  $+0.44                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T11:42:35.519672-05:00 share=25% ===
2026-12-17 11:42:35,519 INFO === options_live_micro LIVE 2026-12-17T11:42:35.519672-05:00 share=25% ===
Live account equity $219.44 cash $120.38 #225458845 options_level=3
2026-12-17 11:42:35,727 INFO Live account equity $219.44 cash $120.38 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 11:42:35,931 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 11:42:35,998 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.44 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T164707Z

- UTC timestamp: `20261217T164707Z`
- GitHub run: [#18832](https://github.com/28twagg-ops/TradingBot/actions/runs/50104867965)
- Run id: `50104867965`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`11s`
- Full logs: `logs/action_runs/20261217T164707Z_live_bot.log`, `logs/action_runs/20261217T164707Z_live_options.log`, `logs/action_runs/20261217T164707Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T11:47:12.347184-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":2.2,"phases_s":{"reconcile":0.33,"cancel":0.23,"manage":0.75,"protective_stops":0.23},"signals":0,"placed":0,"equity":981636.2,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18832","github_run_id":"50104867965","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
16:47:08  INFO      Mode: exits
16:47:08  INFO        Daily log -> logs/daily/2026-12-17.md
16:47:08  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
16:47:08  INFO        place_all_stops: checking 3 positions...
16:47:08  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
16:47:08  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
16:47:08  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
16:47:09  INFO        [positions] 3/3 (3 valid)
16:47:09  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         16:47 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.39|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.2%  $-0.07                                            HOLD|
|  ALLE  P&L +0.5%  $+0.17                                           HOLD|
|  ADP  P&L +1.4%  $+0.45                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T11:47:09.969534-05:00 share=25% ===
2026-12-17 11:47:09,969 INFO === options_live_micro LIVE 2026-12-17T11:47:09.969534-05:00 share=25% ===
Live account equity $219.39 cash $120.38 #225458845 options_level=3
2026-12-17 11:47:10,131 INFO Live account equity $219.39 cash $120.38 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 11:47:10,267 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 11:47:10,312 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.39 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T165200Z

- UTC timestamp: `20261217T165200Z`
- GitHub run: [#18833](https://github.com/28twagg-ops/TradingBot/actions/runs/50105930453)
- Run id: `50105930453`
- Live bot: exit=`0`, duration=`3s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`15s`
- Full logs: `logs/action_runs/20261217T165200Z_live_bot.log`, `logs/action_runs/20261217T165200Z_live_options.log`, `logs/action_runs/20261217T165200Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T11:52:06.976059-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":3.6,"phases_s":{"reconcile":0.59,"cancel":0.52,"manage":1.35,"protective_stops":0.36},"signals":0,"placed":0,"equity":981570.7,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18833","github_run_id":"50105930453","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
16:52:01  INFO      Mode: exits
16:52:02  INFO        Daily log -> logs/daily/2026-12-17.md
16:52:02  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
16:52:02  INFO        place_all_stops: checking 3 positions...
16:52:02  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
16:52:02  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
16:52:02  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
16:52:03  INFO        [positions] 3/3 (3 valid)
16:52:03  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         16:52 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.40|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.1%  $-0.05                                            HOLD|
|  ALLE  P&L +0.5%  $+0.16                                           HOLD|
|  ADP  P&L +1.4%  $+0.45                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T11:52:03.997298-05:00 share=25% ===
2026-12-17 11:52:03,997 INFO === options_live_micro LIVE 2026-12-17T11:52:03.997298-05:00 share=25% ===
Live account equity $219.40 cash $120.38 #225458845 options_level=3
2026-12-17 11:52:04,191 INFO Live account equity $219.40 cash $120.38 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 11:52:04,370 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 11:52:04,430 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.4 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T165651Z

- UTC timestamp: `20261217T165651Z`
- GitHub run: [#18834](https://github.com/28twagg-ops/TradingBot/actions/runs/50106975074)
- Run id: `50106975074`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`2s`
- Paper options: exit=`0`, duration=`13s`
- Full logs: `logs/action_runs/20261217T165651Z_live_bot.log`, `logs/action_runs/20261217T165651Z_live_options.log`, `logs/action_runs/20261217T165651Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T11:56:57.427129-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":2.2,"phases_s":{"reconcile":0.45,"cancel":0.19,"manage":0.67,"protective_stops":0.24},"signals":0,"placed":0,"equity":981600.7,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18834","github_run_id":"50106975074","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
16:56:52  INFO      Mode: exits
16:56:53  INFO        Daily log -> logs/daily/2026-12-17.md
16:56:53  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
16:56:53  INFO        place_all_stops: checking 3 positions...
16:56:53  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
16:56:53  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
16:56:53  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
16:56:53  INFO        [positions] 3/3 (3 valid)
16:56:53  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         16:56 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.36|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.3%  $-0.09                                            HOLD|
|  ALLE  P&L +0.5%  $+0.17                                           HOLD|
|  ADP  P&L +1.3%  $+0.44                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T11:56:54.398810-05:00 share=25% ===
2026-12-17 11:56:54,398 INFO === options_live_micro LIVE 2026-12-17T11:56:54.398810-05:00 share=25% ===
Live account equity $219.36 cash $120.38 #225458845 options_level=3
2026-12-17 11:56:54,622 INFO Live account equity $219.36 cash $120.38 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 11:56:54,789 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 11:56:54,844 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.36 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T170201Z

- UTC timestamp: `20261217T170201Z`
- GitHub run: [#18835](https://github.com/28twagg-ops/TradingBot/actions/runs/50108024610)
- Run id: `50108024610`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`13s`
- Full logs: `logs/action_runs/20261217T170201Z_live_bot.log`, `logs/action_runs/20261217T170201Z_live_options.log`, `logs/action_runs/20261217T170201Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T12:02:08.558237-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":2.3,"phases_s":{"reconcile":0.32,"cancel":0.17,"manage":0.95,"protective_stops":0.2},"signals":0,"placed":0,"equity":981568.2,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18835","github_run_id":"50108024610","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
17:02:02  INFO      Mode: exits
17:02:03  INFO        Daily log -> logs/daily/2026-12-17.md
17:02:03  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
17:02:03  INFO        place_all_stops: checking 3 positions...
17:02:03  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
17:02:03  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
17:02:03  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
17:02:03  INFO        [positions] 3/3 (3 valid)
17:02:03  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         17:02 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.33|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.5%  $-0.15                                            HOLD|
|  ALLE  P&L +0.6%  $+0.20                                           HOLD|
|  ADP  P&L +1.3%  $+0.44                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T12:02:04.043298-05:00 share=25% ===
2026-12-17 12:02:04,043 INFO === options_live_micro LIVE 2026-12-17T12:02:04.043298-05:00 share=25% ===
Live account equity $219.33 cash $120.38 #225458845 options_level=3
2026-12-17 12:02:04,139 INFO Live account equity $219.33 cash $120.38 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 12:02:04,220 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 12:02:04,246 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.33 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T170703Z

- UTC timestamp: `20261217T170703Z`
- GitHub run: [#18836](https://github.com/28twagg-ops/TradingBot/actions/runs/50109119669)
- Run id: `50109119669`
- Live bot: exit=`0`, duration=`3s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`17s`
- Full logs: `logs/action_runs/20261217T170703Z_live_bot.log`, `logs/action_runs/20261217T170703Z_live_options.log`, `logs/action_runs/20261217T170703Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T12:07:10.209839-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":2.7,"phases_s":{"reconcile":0.47,"cancel":0.33,"manage":0.83,"protective_stops":0.2},"signals":0,"placed":0,"equity":981552.7,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18836","github_run_id":"50109119669","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
17:07:04  INFO      Mode: exits
17:07:04  INFO        Daily log -> logs/daily/2026-12-17.md
17:07:04  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
17:07:05  INFO        place_all_stops: checking 3 positions...
17:07:05  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
17:07:05  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
17:07:05  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
17:07:05  INFO        [positions] 3/3 (3 valid)
17:07:06  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         17:07 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.42|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.5%  $-0.15                                            HOLD|
|  ALLE  P&L +0.8%  $+0.27                                           HOLD|
|  ADP  P&L +1.4%  $+0.46                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T12:07:06.930224-05:00 share=25% ===
2026-12-17 12:07:06,930 INFO === options_live_micro LIVE 2026-12-17T12:07:06.930224-05:00 share=25% ===
Live account equity $219.42 cash $120.38 #225458845 options_level=3
2026-12-17 12:07:07,115 INFO Live account equity $219.42 cash $120.38 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 12:07:07,290 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 12:07:07,348 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.42 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T171154Z

- UTC timestamp: `20261217T171154Z`
- GitHub run: [#18837](https://github.com/28twagg-ops/TradingBot/actions/runs/50110208482)
- Run id: `50110208482`
- Live bot: exit=`0`, duration=`1s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`16s`
- Full logs: `logs/action_runs/20261217T171154Z_live_bot.log`, `logs/action_runs/20261217T171154Z_live_options.log`, `logs/action_runs/20261217T171154Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T12:11:58.989495-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":1.1,"phases_s":{"reconcile":0.13,"cancel":0.04,"manage":0.28,"protective_stops":0.07},"signals":0,"placed":0,"equity":981609.17,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18837","github_run_id":"50110208482","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
17:11:55  INFO      Mode: exits
17:11:55  INFO        Daily log -> logs/daily/2026-12-17.md
17:11:55  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
17:11:55  INFO        place_all_stops: checking 3 positions...
17:11:55  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
17:11:55  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
17:11:55  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
17:11:55  INFO        [positions] 3/3 (3 valid)
17:11:55  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         17:11 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.39|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.4%  $-0.14                                            HOLD|
|  ALLE  P&L +0.8%  $+0.26                                           HOLD|
|  ADP  P&L +1.3%  $+0.43                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                3|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T12:11:56.334011-05:00 share=25% ===
2026-12-17 12:11:56,334 INFO === options_live_micro LIVE 2026-12-17T12:11:56.334011-05:00 share=25% ===
Live account equity $219.39 cash $120.38 #225458845 options_level=3
2026-12-17 12:11:56,366 INFO Live account equity $219.39 cash $120.38 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 12:11:56,394 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 12:11:56,403 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.39 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T171701Z

- UTC timestamp: `20261217T171701Z`
- GitHub run: [#18838](https://github.com/28twagg-ops/TradingBot/actions/runs/50111289638)
- Run id: `50111289638`
- Live bot: exit=`0`, duration=`4s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`14s`
- Full logs: `logs/action_runs/20261217T171701Z_live_bot.log`, `logs/action_runs/20261217T171701Z_live_options.log`, `logs/action_runs/20261217T171701Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T12:17:08.519265-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":1.7,"phases_s":{"reconcile":0.32,"cancel":0.05,"manage":0.35,"protective_stops":0.32},"signals":0,"placed":0,"equity":981526.7,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18838","github_run_id":"50111289638","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
17:17:02  INFO      Mode: exits
17:17:03  INFO        Daily log -> logs/daily/2026-12-17.md
17:17:03  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (2 ledger rows)
17:17:03  INFO        place_all_stops: checking 3 positions...
17:17:03  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
17:17:03  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
17:17:03  INFO        STOP skipped CME: fractional (0.1067 shares) — software exit will handle it
17:17:03  INFO        [positions] 3/3 (3 valid)
17:17:03  INFO        SELL MARKET [urgent] CME closed
17:17:05  INFO        TX logged: SELL CME  P&L -0.5%
17:17:05  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         17:17 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.30|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  CME  P&L -0.5%  $-0.16                         EXIT: stop_loss (-0.5%)|
|  ALLE  P&L +0.7%  $+0.23                                           HOLD|
|  ADP  P&L +1.2%  $+0.39                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           3|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  1 attempted  |  1 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         1|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  CME                                         -0.50%  (threshold -0.50%)|
|  Count                                                                1|
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T12:17:05.983654-05:00 share=25% ===
2026-12-17 12:17:05,983 INFO === options_live_micro LIVE 2026-12-17T12:17:05.983654-05:00 share=25% ===
Live account equity $219.29 cash $153.03 #225458845 options_level=3
2026-12-17 12:17:06,017 INFO Live account equity $219.29 cash $153.03 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 12:17:06,041 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 12:17:06,049 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.29 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T172216Z

- UTC timestamp: `20261217T172216Z`
- GitHub run: [#18839](https://github.com/28twagg-ops/TradingBot/actions/runs/50112359867)
- Run id: `50112359867`
- Live bot: exit=`0`, duration=`3s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`17s`
- Full logs: `logs/action_runs/20261217T172216Z_live_bot.log`, `logs/action_runs/20261217T172216Z_live_options.log`, `logs/action_runs/20261217T172216Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T12:22:23.609435-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":2.8,"phases_s":{"reconcile":0.54,"cancel":0.23,"manage":0.99,"protective_stops":0.22},"signals":0,"placed":0,"equity":981532.7,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18839","github_run_id":"50112359867","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
17:22:17  INFO      Mode: exits
17:22:18  INFO        Daily log -> logs/daily/2026-12-17.md
17:22:18  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (3 ledger rows)
17:22:18  INFO        place_all_stops: checking 2 positions...
17:22:18  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
17:22:18  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
17:22:19  INFO        [positions] 2/2 (2 valid)
17:22:19  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         17:22 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.31|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ALLE  P&L +0.7%  $+0.24                                           HOLD|
|  ADP  P&L +1.2%  $+0.40                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T12:22:20.220371-05:00 share=25% ===
2026-12-17 12:22:20,220 INFO === options_live_micro LIVE 2026-12-17T12:22:20.220371-05:00 share=25% ===
Live account equity $219.31 cash $153.03 #225458845 options_level=3
2026-12-17 12:22:20,435 INFO Live account equity $219.31 cash $153.03 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 12:22:20,642 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 12:22:20,710 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.31 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T172711Z

- UTC timestamp: `20261217T172711Z`
- GitHub run: [#18840](https://github.com/28twagg-ops/TradingBot/actions/runs/50113420151)
- Run id: `50113420151`
- Live bot: exit=`0`, duration=`3s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`15s`
- Full logs: `logs/action_runs/20261217T172711Z_live_bot.log`, `logs/action_runs/20261217T172711Z_live_options.log`, `logs/action_runs/20261217T172711Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T12:27:18.171770-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":2.9,"phases_s":{"reconcile":0.61,"cancel":0.25,"manage":1.01,"protective_stops":0.23},"signals":0,"placed":0,"equity":981615.2,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18840","github_run_id":"50113420151","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
17:27:12  INFO      Mode: exits
17:27:13  INFO        Daily log -> logs/daily/2026-12-17.md
17:27:13  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (3 ledger rows)
17:27:13  INFO        place_all_stops: checking 2 positions...
17:27:13  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
17:27:13  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
17:27:13  INFO        [positions] 2/2 (2 valid)
17:27:14  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         17:27 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.29|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ALLE  P&L +0.7%  $+0.24                                           HOLD|
|  ADP  P&L +1.1%  $+0.38                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T12:27:14.871422-05:00 share=25% ===
2026-12-17 12:27:14,871 INFO === options_live_micro LIVE 2026-12-17T12:27:14.871422-05:00 share=25% ===
Live account equity $219.29 cash $153.03 #225458845 options_level=3
2026-12-17 12:27:15,089 INFO Live account equity $219.29 cash $153.03 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 12:27:15,329 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 12:27:15,398 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.29 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T173202Z

- UTC timestamp: `20261217T173202Z`
- GitHub run: [#18841](https://github.com/28twagg-ops/TradingBot/actions/runs/50114453880)
- Run id: `50114453880`
- Live bot: exit=`0`, duration=`1s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`11s`
- Full logs: `logs/action_runs/20261217T173202Z_live_bot.log`, `logs/action_runs/20261217T173202Z_live_options.log`, `logs/action_runs/20261217T173202Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T12:32:06.545949-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":2.3,"phases_s":{"reconcile":0.73,"cancel":0.28,"manage":0.61,"protective_stops":0.09},"signals":0,"placed":0,"equity":981542.35,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18841","github_run_id":"50114453880","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
17:32:03  INFO      Mode: exits
17:32:03  INFO        Daily log -> logs/daily/2026-12-17.md
17:32:03  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (3 ledger rows)
17:32:03  INFO        place_all_stops: checking 2 positions...
17:32:03  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
17:32:03  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
17:32:03  INFO        [positions] 2/2 (2 valid)
17:32:03  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         17:32 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.34|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ALLE  P&L +0.8%  $+0.25                                           HOLD|
|  ADP  P&L +1.3%  $+0.42                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T12:32:03.969224-05:00 share=25% ===
2026-12-17 12:32:03,969 INFO === options_live_micro LIVE 2026-12-17T12:32:03.969224-05:00 share=25% ===
Live account equity $219.34 cash $153.03 #225458845 options_level=3
2026-12-17 12:32:04,024 INFO Live account equity $219.34 cash $153.03 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 12:32:04,063 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 12:32:04,075 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.34 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T173702Z

- UTC timestamp: `20261217T173702Z`
- GitHub run: [#18842](https://github.com/28twagg-ops/TradingBot/actions/runs/50115504604)
- Run id: `50115504604`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`15s`
- Full logs: `logs/action_runs/20261217T173702Z_live_bot.log`, `logs/action_runs/20261217T173702Z_live_options.log`, `logs/action_runs/20261217T173702Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T12:37:07.124674-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":2.5,"phases_s":{"reconcile":0.56,"cancel":0.52,"manage":0.41,"protective_stops":0.4},"signals":0,"placed":0,"equity":981503.2,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18842","github_run_id":"50115504604","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
17:37:03  INFO      Mode: exits
17:37:04  INFO        Daily log -> logs/daily/2026-12-17.md
17:37:04  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (3 ledger rows)
17:37:04  INFO        place_all_stops: checking 2 positions...
17:37:04  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
17:37:04  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
17:37:04  INFO        [positions] 2/2 (2 valid)
17:37:04  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         17:37 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.36|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ALLE  P&L +0.8%  $+0.27                                           HOLD|
|  ADP  P&L +1.3%  $+0.42                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T12:37:04.832711-05:00 share=25% ===
2026-12-17 12:37:04,832 INFO === options_live_micro LIVE 2026-12-17T12:37:04.832711-05:00 share=25% ===
Live account equity $219.36 cash $153.03 #225458845 options_level=3
2026-12-17 12:37:04,877 INFO Live account equity $219.36 cash $153.03 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 12:37:04,902 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 12:37:04,909 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.36 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T174156Z

- UTC timestamp: `20261217T174156Z`
- GitHub run: [#18843](https://github.com/28twagg-ops/TradingBot/actions/runs/50116513675)
- Run id: `50116513675`
- Live bot: exit=`0`, duration=`3s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`14s`
- Full logs: `logs/action_runs/20261217T174156Z_live_bot.log`, `logs/action_runs/20261217T174156Z_live_options.log`, `logs/action_runs/20261217T174156Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T12:42:02.386370-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":3.7,"phases_s":{"reconcile":0.97,"cancel":0.48,"manage":0.95,"protective_stops":0.62},"signals":0,"placed":0,"equity":981477.95,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18843","github_run_id":"50116513675","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
17:41:57  INFO      Mode: exits
17:41:58  INFO        Daily log -> logs/daily/2026-12-17.md
17:41:58  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (3 ledger rows)
17:41:58  INFO        place_all_stops: checking 2 positions...
17:41:58  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
17:41:58  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
17:41:58  INFO        [positions] 2/2 (2 valid)
17:41:58  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         17:41 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.30|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ALLE  P&L +0.7%  $+0.24                                           HOLD|
|  ADP  P&L +1.2%  $+0.39                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T12:41:59.501819-05:00 share=25% ===
2026-12-17 12:41:59,501 INFO === options_live_micro LIVE 2026-12-17T12:41:59.501819-05:00 share=25% ===
Live account equity $219.30 cash $153.03 #225458845 options_level=3
2026-12-17 12:41:59,707 INFO Live account equity $219.30 cash $153.03 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 12:41:59,910 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 12:41:59,978 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.3 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T174656Z

- UTC timestamp: `20261217T174656Z`
- GitHub run: [#18844](https://github.com/28twagg-ops/TradingBot/actions/runs/50117525971)
- Run id: `50117525971`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`0s`
- Paper options: exit=`0`, duration=`12s`
- Full logs: `logs/action_runs/20261217T174656Z_live_bot.log`, `logs/action_runs/20261217T174656Z_live_options.log`, `logs/action_runs/20261217T174656Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T12:47:00.855975-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":2.0,"phases_s":{"reconcile":0.39,"cancel":0.27,"manage":0.42,"protective_stops":0.13},"signals":0,"placed":0,"equity":981455.17,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18844","github_run_id":"50117525971","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
17:46:57  INFO      Mode: exits
17:46:58  INFO        Daily log -> logs/daily/2026-12-17.md
17:46:58  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (3 ledger rows)
17:46:58  INFO        place_all_stops: checking 2 positions...
17:46:58  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
17:46:58  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
17:46:58  INFO        [positions] 2/2 (2 valid)
17:46:58  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         17:46 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.30|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ALLE  P&L +0.7%  $+0.24                                           HOLD|
|  ADP  P&L +1.2%  $+0.40                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T12:46:58.763561-05:00 share=25% ===
2026-12-17 12:46:58,763 INFO === options_live_micro LIVE 2026-12-17T12:46:58.763561-05:00 share=25% ===
Live account equity $219.30 cash $153.03 #225458845 options_level=3
2026-12-17 12:46:58,788 INFO Live account equity $219.30 cash $153.03 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 12:46:58,811 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 12:46:58,819 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.3 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T175207Z

- UTC timestamp: `20261217T175207Z`
- GitHub run: [#18845](https://github.com/28twagg-ops/TradingBot/actions/runs/50118538061)
- Run id: `50118538061`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`17s`
- Full logs: `logs/action_runs/20261217T175207Z_live_bot.log`, `logs/action_runs/20261217T175207Z_live_options.log`, `logs/action_runs/20261217T175207Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T12:52:13.688194-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":2.5,"phases_s":{"reconcile":0.41,"cancel":0.25,"manage":0.85,"protective_stops":0.19},"signals":0,"placed":0,"equity":981516.7,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18845","github_run_id":"50118538061","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
17:52:08  INFO      Mode: exits
17:52:08  INFO        Daily log -> logs/daily/2026-12-17.md
17:52:08  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (3 ledger rows)
17:52:08  INFO        place_all_stops: checking 2 positions...
17:52:08  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
17:52:08  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
17:52:09  INFO        [positions] 2/2 (2 valid)
17:52:09  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         17:52 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.34|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ALLE  P&L +0.8%  $+0.25                                           HOLD|
|  ADP  P&L +1.3%  $+0.42                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T12:52:10.439237-05:00 share=25% ===
2026-12-17 12:52:10,439 INFO === options_live_micro LIVE 2026-12-17T12:52:10.439237-05:00 share=25% ===
Live account equity $219.34 cash $153.03 #225458845 options_level=3
2026-12-17 12:52:10,628 INFO Live account equity $219.34 cash $153.03 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 12:52:10,806 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 12:52:10,865 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.34 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T175717Z

- UTC timestamp: `20261217T175717Z`
- GitHub run: [#18846](https://github.com/28twagg-ops/TradingBot/actions/runs/50119544918)
- Run id: `50119544918`
- Live bot: exit=`0`, duration=`3s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`15s`
- Full logs: `logs/action_runs/20261217T175717Z_live_bot.log`, `logs/action_runs/20261217T175717Z_live_options.log`, `logs/action_runs/20261217T175717Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T12:57:24.189166-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":2.7,"phases_s":{"reconcile":0.47,"cancel":0.22,"manage":1.04,"protective_stops":0.22},"signals":0,"placed":0,"equity":981496.2,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18846","github_run_id":"50119544918","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
17:57:18  INFO      Mode: exits
17:57:19  INFO        Daily log -> logs/daily/2026-12-17.md
17:57:19  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (3 ledger rows)
17:57:19  INFO        place_all_stops: checking 2 positions...
17:57:19  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
17:57:19  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
17:57:19  INFO        [positions] 2/2 (2 valid)
17:57:20  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         17:57 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.31|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ALLE  P&L +0.7%  $+0.23                                           HOLD|
|  ADP  P&L +1.2%  $+0.40                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T12:57:21.032637-05:00 share=25% ===
2026-12-17 12:57:21,032 INFO === options_live_micro LIVE 2026-12-17T12:57:21.032637-05:00 share=25% ===
Live account equity $219.31 cash $153.03 #225458845 options_level=3
2026-12-17 12:57:21,258 INFO Live account equity $219.31 cash $153.03 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 12:57:21,464 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 12:57:21,531 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.31 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T180242Z

- UTC timestamp: `20261217T180242Z`
- GitHub run: [#18847](https://github.com/28twagg-ops/TradingBot/actions/runs/50120539039)
- Run id: `50120539039`
- Live bot: exit=`0`, duration=`3s`
- Live options: exit=`0`, duration=`0s`
- Paper options: exit=`0`, duration=`12s`
- Full logs: `logs/action_runs/20261217T180242Z_live_bot.log`, `logs/action_runs/20261217T180242Z_live_options.log`, `logs/action_runs/20261217T180242Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T13:02:48.101303-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":2.6,"phases_s":{"reconcile":0.54,"cancel":0.27,"manage":0.86,"protective_stops":0.32},"signals":0,"placed":0,"equity":981451.73,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18847","github_run_id":"50120539039","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
18:02:43  INFO      Mode: exits
18:02:44  INFO        Daily log -> logs/daily/2026-12-17.md
18:02:44  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (3 ledger rows)
18:02:44  INFO        place_all_stops: checking 2 positions...
18:02:44  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
18:02:44  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
18:02:44  INFO        [positions] 2/2 (2 valid)
18:02:44  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         18:02 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.34|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ALLE  P&L +0.8%  $+0.26                                           HOLD|
|  ADP  P&L +1.3%  $+0.41                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T13:02:45.449538-05:00 share=25% ===
2026-12-17 13:02:45,449 INFO === options_live_micro LIVE 2026-12-17T13:02:45.449538-05:00 share=25% ===
Live account equity $219.34 cash $153.03 #225458845 options_level=3
2026-12-17 13:02:45,649 INFO Live account equity $219.34 cash $153.03 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 13:02:45,846 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 13:02:45,912 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.34 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T180723Z

- UTC timestamp: `20261217T180723Z`
- GitHub run: [#18848](https://github.com/28twagg-ops/TradingBot/actions/runs/50121591294)
- Run id: `50121591294`
- Live bot: exit=`0`, duration=`3s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`18s`
- Full logs: `logs/action_runs/20261217T180723Z_live_bot.log`, `logs/action_runs/20261217T180723Z_live_options.log`, `logs/action_runs/20261217T180723Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T13:07:30.476108-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":3.0,"phases_s":{"reconcile":0.78,"cancel":0.24,"manage":0.94,"protective_stops":0.24},"signals":0,"placed":0,"equity":981398.84,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18848","github_run_id":"50121591294","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
18:07:24  INFO      Mode: exits
18:07:25  INFO        Daily log -> logs/daily/2026-12-17.md
18:07:25  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (3 ledger rows)
18:07:25  INFO        place_all_stops: checking 2 positions...
18:07:25  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
18:07:25  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
18:07:25  INFO        [positions] 2/2 (2 valid)
18:07:26  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         18:07 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.29|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ALLE  P&L +0.7%  $+0.24                                           HOLD|
|  ADP  P&L +1.2%  $+0.38                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T13:07:26.905452-05:00 share=25% ===
2026-12-17 13:07:26,905 INFO === options_live_micro LIVE 2026-12-17T13:07:26.905452-05:00 share=25% ===
Live account equity $219.29 cash $153.03 #225458845 options_level=3
2026-12-17 13:07:27,121 INFO Live account equity $219.29 cash $153.03 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 13:07:27,332 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 13:07:27,402 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.29 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T181155Z

- UTC timestamp: `20261217T181155Z`
- GitHub run: [#18849](https://github.com/28twagg-ops/TradingBot/actions/runs/50122624354)
- Run id: `50122624354`
- Live bot: exit=`0`, duration=`1s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`17s`
- Full logs: `logs/action_runs/20261217T181155Z_live_bot.log`, `logs/action_runs/20261217T181155Z_live_options.log`, `logs/action_runs/20261217T181155Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T13:12:00.083525-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":2.3,"phases_s":{"reconcile":0.55,"cancel":0.25,"manage":0.66,"protective_stops":0.24},"signals":0,"placed":0,"equity":981396.4,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18849","github_run_id":"50122624354","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
18:11:56  INFO      Mode: exits
18:11:56  INFO        Daily log -> logs/daily/2026-12-17.md
18:11:56  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (3 ledger rows)
18:11:56  INFO        place_all_stops: checking 2 positions...
18:11:56  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
18:11:56  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
18:11:56  INFO        [positions] 2/2 (2 valid)
18:11:56  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         18:11 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.32|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ALLE  P&L +0.8%  $+0.27                                           HOLD|
|  ADP  P&L +1.1%  $+0.38                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T13:11:57.459590-05:00 share=25% ===
2026-12-17 13:11:57,459 INFO === options_live_micro LIVE 2026-12-17T13:11:57.459590-05:00 share=25% ===
Live account equity $219.32 cash $153.03 #225458845 options_level=3
2026-12-17 13:11:57,505 INFO Live account equity $219.32 cash $153.03 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 13:11:57,532 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 13:11:57,541 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.32 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T181706Z

- UTC timestamp: `20261217T181706Z`
- GitHub run: [#18850](https://github.com/28twagg-ops/TradingBot/actions/runs/50123671300)
- Run id: `50123671300`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`0s`
- Paper options: exit=`0`, duration=`11s`
- Full logs: `logs/action_runs/20261217T181706Z_live_bot.log`, `logs/action_runs/20261217T181706Z_live_options.log`, `logs/action_runs/20261217T181706Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T13:17:10.384032-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":1.3,"phases_s":{"reconcile":0.35,"cancel":0.06,"manage":0.4,"protective_stops":0.11},"signals":0,"placed":0,"equity":981464.2,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18850","github_run_id":"50123671300","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
18:17:07  INFO      Mode: exits
18:17:07  INFO        Daily log -> logs/daily/2026-12-17.md
18:17:07  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (3 ledger rows)
18:17:07  INFO        place_all_stops: checking 2 positions...
18:17:07  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
18:17:07  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
18:17:07  INFO        [positions] 2/2 (2 valid)
18:17:08  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         18:17 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.33|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ALLE  P&L +0.8%  $+0.25                                           HOLD|
|  ADP  P&L +1.2%  $+0.41                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T13:17:08.530204-05:00 share=25% ===
2026-12-17 13:17:08,530 INFO === options_live_micro LIVE 2026-12-17T13:17:08.530204-05:00 share=25% ===
Live account equity $219.33 cash $153.03 #225458845 options_level=3
2026-12-17 13:17:08,560 INFO Live account equity $219.33 cash $153.03 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 13:17:08,587 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 13:17:08,595 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.33 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T182207Z

- UTC timestamp: `20261217T182207Z`
- GitHub run: [#18851](https://github.com/28twagg-ops/TradingBot/actions/runs/50124692367)
- Run id: `50124692367`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`11s`
- Full logs: `logs/action_runs/20261217T182207Z_live_bot.log`, `logs/action_runs/20261217T182207Z_live_options.log`, `logs/action_runs/20261217T182207Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T13:22:12.379368-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":1.9,"phases_s":{"reconcile":0.41,"cancel":0.22,"manage":0.7,"protective_stops":0.11},"signals":0,"placed":0,"equity":981438.7,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18851","github_run_id":"50124692367","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
18:22:08  INFO      Mode: exits
18:22:08  INFO        Daily log -> logs/daily/2026-12-17.md
18:22:08  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (3 ledger rows)
18:22:08  INFO        place_all_stops: checking 2 positions...
18:22:08  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
18:22:08  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
18:22:08  INFO        [positions] 2/2 (2 valid)
18:22:09  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         18:22 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.29|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ALLE  P&L +0.7%  $+0.22                                           HOLD|
|  ADP  P&L +1.2%  $+0.39                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T13:22:09.637047-05:00 share=25% ===
2026-12-17 13:22:09,637 INFO === options_live_micro LIVE 2026-12-17T13:22:09.637047-05:00 share=25% ===
Live account equity $219.29 cash $153.03 #225458845 options_level=3
2026-12-17 13:22:09,771 INFO Live account equity $219.29 cash $153.03 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 13:22:09,894 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 13:22:09,934 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.29 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T182702Z

- UTC timestamp: `20261217T182702Z`
- GitHub run: [#18852](https://github.com/28twagg-ops/TradingBot/actions/runs/50125715609)
- Run id: `50125715609`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`17s`
- Full logs: `logs/action_runs/20261217T182702Z_live_bot.log`, `logs/action_runs/20261217T182702Z_live_options.log`, `logs/action_runs/20261217T182702Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T13:27:08.853490-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":2.3,"phases_s":{"reconcile":0.32,"cancel":0.2,"manage":1.01,"protective_stops":0.13},"signals":0,"placed":0,"equity":981365.7,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18852","github_run_id":"50125715609","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
18:27:03  INFO      Mode: exits
18:27:04  INFO        Daily log -> logs/daily/2026-12-17.md
18:27:04  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (3 ledger rows)
18:27:04  INFO        place_all_stops: checking 2 positions...
18:27:04  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
18:27:04  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
18:27:04  INFO        [positions] 2/2 (2 valid)
18:27:04  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         18:27 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.31|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ALLE  P&L +0.7%  $+0.23                                           HOLD|
|  ADP  P&L +1.2%  $+0.41                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T13:27:05.348358-05:00 share=25% ===
2026-12-17 13:27:05,348 INFO === options_live_micro LIVE 2026-12-17T13:27:05.348358-05:00 share=25% ===
Live account equity $219.31 cash $153.03 #225458845 options_level=3
2026-12-17 13:27:05,427 INFO Live account equity $219.31 cash $153.03 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 13:27:05,495 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 13:27:05,518 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.31 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T183204Z

- UTC timestamp: `20261217T183204Z`
- GitHub run: [#18853](https://github.com/28twagg-ops/TradingBot/actions/runs/50126731807)
- Run id: `50126731807`
- Live bot: exit=`0`, duration=`2s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`17s`
- Full logs: `logs/action_runs/20261217T183204Z_live_bot.log`, `logs/action_runs/20261217T183204Z_live_options.log`, `logs/action_runs/20261217T183204Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T13:32:10.372932-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":1.7,"phases_s":{"reconcile":0.31,"cancel":0.05,"manage":0.51,"protective_stops":0.16},"signals":0,"placed":0,"equity":981429.2,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18853","github_run_id":"50126731807","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
18:32:05  INFO      Mode: exits
18:32:06  INFO        Daily log -> logs/daily/2026-12-17.md
18:32:06  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (3 ledger rows)
18:32:06  INFO        place_all_stops: checking 2 positions...
18:32:06  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
18:32:06  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
18:32:06  INFO        [positions] 2/2 (2 valid)
18:32:06  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         18:32 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.34|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ALLE  P&L +0.7%  $+0.24                                           HOLD|
|  ADP  P&L +1.3%  $+0.43                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T13:32:07.127329-05:00 share=25% ===
2026-12-17 13:32:07,127 INFO === options_live_micro LIVE 2026-12-17T13:32:07.127329-05:00 share=25% ===
Live account equity $219.34 cash $153.03 #225458845 options_level=3
2026-12-17 13:32:07,411 INFO Live account equity $219.34 cash $153.03 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 13:32:07,437 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 13:32:07,445 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.34 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T183731Z

- UTC timestamp: `20261217T183731Z`
- GitHub run: [#18854](https://github.com/28twagg-ops/TradingBot/actions/runs/50127751268)
- Run id: `50127751268`
- Live bot: exit=`0`, duration=`3s`
- Live options: exit=`0`, duration=`2s`
- Paper options: exit=`0`, duration=`18s`
- Full logs: `logs/action_runs/20261217T183731Z_live_bot.log`, `logs/action_runs/20261217T183731Z_live_options.log`, `logs/action_runs/20261217T183731Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T13:37:39.292798-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":2.8,"phases_s":{"reconcile":0.52,"cancel":0.3,"manage":0.88,"protective_stops":0.24},"signals":0,"placed":0,"equity":981389.15,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18854","github_run_id":"50127751268","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
18:37:32  INFO      Mode: exits
18:37:33  INFO        Daily log -> logs/daily/2026-12-17.md
18:37:33  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (3 ledger rows)
18:37:33  INFO        place_all_stops: checking 2 positions...
18:37:33  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
18:37:33  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
18:37:34  INFO        [positions] 2/2 (2 valid)
18:37:34  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         18:37 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.29|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ALLE  P&L +0.6%  $+0.20                                           HOLD|
|  ADP  P&L +1.3%  $+0.41                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T13:37:35.437074-05:00 share=25% ===
2026-12-17 13:37:35,437 INFO === options_live_micro LIVE 2026-12-17T13:37:35.437074-05:00 share=25% ===
Live account equity $219.29 cash $153.03 #225458845 options_level=3
2026-12-17 13:37:35,654 INFO Live account equity $219.29 cash $153.03 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 13:37:35,866 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 13:37:35,935 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.29 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T184204Z

- UTC timestamp: `20261217T184204Z`
- GitHub run: [#18855](https://github.com/28twagg-ops/TradingBot/actions/runs/50128756391)
- Run id: `50128756391`
- Live bot: exit=`0`, duration=`1s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`13s`
- Full logs: `logs/action_runs/20261217T184204Z_live_bot.log`, `logs/action_runs/20261217T184204Z_live_options.log`, `logs/action_runs/20261217T184204Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T13:42:08.240021-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":1.2,"phases_s":{"reconcile":0.2,"cancel":0.09,"manage":0.32,"protective_stops":0.08},"signals":0,"placed":0,"equity":981430.71,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18855","github_run_id":"50128756391","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
18:42:04  INFO      Mode: exits
18:42:05  INFO        Daily log -> logs/daily/2026-12-17.md
18:42:05  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (3 ledger rows)
18:42:05  INFO        place_all_stops: checking 2 positions...
18:42:05  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
18:42:05  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
18:42:05  INFO        [positions] 2/2 (2 valid)
18:42:05  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         18:42 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.27|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ALLE  P&L +0.6%  $+0.19                                           HOLD|
|  ADP  P&L +1.2%  $+0.41                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T13:42:05.896813-05:00 share=25% ===
2026-12-17 13:42:05,896 INFO === options_live_micro LIVE 2026-12-17T13:42:05.896813-05:00 share=25% ===
Live account equity $219.27 cash $153.03 #225458845 options_level=3
2026-12-17 13:42:05,944 INFO Live account equity $219.27 cash $153.03 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 13:42:05,978 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 13:42:05,989 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.27 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---

## Run 20261217T184713Z

- UTC timestamp: `20261217T184713Z`
- GitHub run: [#18856](https://github.com/28twagg-ops/TradingBot/actions/runs/50129749972)
- Run id: `50129749972`
- Live bot: exit=`0`, duration=`3s`
- Live options: exit=`0`, duration=`1s`
- Paper options: exit=`0`, duration=`17s`
- Full logs: `logs/action_runs/20261217T184713Z_live_bot.log`, `logs/action_runs/20261217T184713Z_live_options.log`, `logs/action_runs/20261217T184713Z_options_bot.log`


### Options data quality (CLEAN vs TAINTED vs KEEP-only)

| Slice | n | Win% | Med% | Avg% | $ |
|---|---:|---:|---:|---:|---:|
| CLEAN | 2035 | 47.7 | -33.3 | +32.0 | $+20,686 |
| TAINTED | 2255 | 28.8 | -44.4 | +3.8 | $-16,751 |
| KEEP-only | 896 | 58.7 | +50.0 | +49.2 | $+13,429 |
| KEEP-only recent | 711 | 57.2 | +52.4 | +54.2 | $+9,920 |

- KEEP strategies (19): S164, S166, S167, S168, S173, S174, S350, S352, S356, S357, S359, S361, S362, S396, S397, S403, S404, S406, S410
- KILL strategies (27): ORPHAN, S202, S203, S207, S210, S211, S212, S216, S217, S218, S351, S353, S354, S355, S360, S363, S364, S366, S398, S399, S401, S405, S407, S408, S412, S430, S432
- Note: KILL/KEEP are advisory - all strategies still trade for ~1 week observation.

- Options structured summary (latest JSON):
```json
{"ts_et":"2026-12-17T13:47:20.673674-05:00","date":"2026-12-17","mode":"manage-only","header":"manage-only (past entry window)","elapsed_s":2.7,"phases_s":{"reconcile":0.49,"cancel":0.25,"manage":0.94,"protective_stops":0.22},"signals":0,"placed":0,"equity":981422.2,"open_positions":2,"pending_orders":0,"open_lots":2,"submitted_today":2,"filled_today":1,"unattributed_contracts":0,"top_signals":[],"github_run":"18856","github_run_id":"50129749972","status":"ok","data_quality":{"clean":{"n":2035,"win":47.71,"med":-33.33,"avg":32.01,"pnl":20685.83},"tainted":{"n":2255,"win":28.82,"med":-44.44,"avg":3.83,"pnl":-16751.28},"keep_only":{"n":896,"win":58.71,"med":50.0,"avg":49.21,"pnl":13429.45},"keep_only_recent":{"n":711,"win":57.24,"med":52.38,"avg":54.15,"pnl":9920.0},"keep_strategies":["S164","S166","S167","S168","S173","S174","S350","S352","S356","S357","S359","S361","S362","S396","S397","S403","S404","S406","S410"],"kill_strategies":["ORPHAN","S202","S203","S207","S210","S211","S212","S216","S217","S218","S351","S353","S354","S355","S360","S363","S364","S366","S398","S399","S401","S405","S407","S408","S412","S430","S432"]}}
```

### Live bot (tail)

```text
18:47:14  INFO      Mode: exits
18:47:15  INFO        Daily log -> logs/daily/2026-12-17.md
18:47:15  INFO        Daily log reconciled -> logs/daily/2026-12-17.md (3 ledger rows)
18:47:15  INFO        place_all_stops: checking 2 positions...
18:47:15  INFO        STOP skipped ADP: fractional (0.1076 shares) — software exit will handle it
18:47:15  INFO        STOP skipped ALLE: fractional (0.1837 shares) — software exit will handle it
18:47:16  INFO        [positions] 2/2 (2 valid)
18:47:16  INFO        Daily log -> logs/daily/2026-12-17.md

+========================================================================+
|  RUBBER BAND BOT  v8                                                   |
+------------------------------------------------------------------------+
|  Mode                                                             EXITS|
|  Time                                                         18:47 UTC|
|  Regime                                                      CORRECTION|
|  Universe                                                          both|
|  Equity                                                         $219.20|
+========================================================================+

+========================================================================+
|                           STOCKS EXIT CHECK                            |
+========================================================================+
|  Exit logic                   stop-0.5% / 3d max  (midline at EOD only)|
+------------------------------------------------------------------------+
|  ALLE  P&L +0.5%  $+0.17                                           HOLD|
|  ADP  P&L +1.1%  $+0.36                                            HOLD|
+========================================================================+

+========================================================================+
|                            EXIT RUN SUMMARY                            |
+========================================================================+
|  Mode                                                             exits|
|  Candidates                                                           2|
|  Deferred/Skipped                                      already logged 0|
|  Data skips                                             no price data 0|
|  Se~  0 attempted  |  0 filled  |  0 partial  |  0 pending  |  0 failed|
|  Holds                                                                2|
|  Logged exits                                                         0|
+========================================================================+

+========================================================================+
|            OPTIONS SLEEVE  (managed by options_live_micro)             |
+========================================================================+
|                                                                        |
|  No open option positions.                                             |
|                                                                        |
+========================================================================+

+========================================================================+
|                      STOP-LOSS BREACHES THIS RUN                       |
+========================================================================+
|  None                                                                  |
+========================================================================+
|  Stop-loss look file                  logs/stop_losses_to_look_into.txt|
|  New investigations added                                             0|
+========================================================================+
```

### Live options micro (tail)

```text
=== options_live_micro LIVE 2026-12-17T13:47:17.389673-05:00 share=25% ===
2026-12-17 13:47:17,389 INFO === options_live_micro LIVE 2026-12-17T13:47:17.389673-05:00 share=25% ===
Live account equity $219.20 cash $153.03 #225458845 options_level=3
2026-12-17 13:47:17,611 INFO Live account equity $219.20 cash $153.03 #225458845 options_level=3
Live micro: manage/exits only
2026-12-17 13:47:17,824 INFO Live micro: manage/exits only
Live micro done. open_options=0 lots=0
2026-12-17 13:47:17,893 INFO Live micro done. open_options=0 lots=0
```

### Paper options bot (tail)

```text
... (255 earlier lines - see full log file)
| 2026-09-16 |    4 |    4 |    4 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-18 |    4 |    8 |    0 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    16 |
| 2026-09-24 |   10 |   12 |   12 |    0 |   11 |   10 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    55 |
| 2026-09-25 |   12 |   14 |   12 |    0 |   12 |   12 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    62 |
| 2026-09-28 |    2 |    4 |    2 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    14 |
| 2026-10-02 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-07 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-09 |    2 |    1 |    0 |    0 |    1 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-10-13 |    2 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     9 |
| 2026-10-14 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-15 |    2 |    2 |    0 |    2 |    0 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     7 |
| 2026-10-16 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-10-20 |    1 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     5 |
| 2026-10-21 |    2 |    3 |    0 |    2 |    3 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-10-22 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-23 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-26 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-27 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-10-28 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-10-29 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-10-30 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-02 |    2 |    0 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-11-03 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-04 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-05 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-06 |    1 |    1 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-09 |    0 |    2 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-10 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-12 |    0 |    4 |    0 |    2 |    4 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    12 |
| 2026-11-13 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-16 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-17 |    1 |    2 |    0 |    2 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-20 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-11-23 |    2 |    0 |    0 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     4 |
| 2026-11-24 |    4 |    4 |    0 |    2 |    4 |    4 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    18 |
| 2026-11-25 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-11-30 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-02 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-03 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-04 |    2 |    2 |    0 |    2 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |
| 2026-12-07 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-08 |    2 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-09 |    2 |    2 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-10 |    0 |    2 |    0 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     6 |
| 2026-12-11 |    2 |    1 |    1 |    1 |    2 |    1 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-14 |    2 |    0 |    2 |    2 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     8 |
| 2026-12-15 |    0 |    0 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |     2 |
| 2026-12-16 |    2 |    2 |    2 |    0 |    2 |    2 |    0 |    0 |    0 |    0 |    0 |    0 |    0 |    10 |

## Notes

- Pre-router-fix (before 2026-07-17 commit `56660c9e`): S163/S166 were starved — expect zeros until a post-fix entry-window gap-down day.
- Controlled layout places one ENTRY per matching bucket×strategy; raw counts inflate, unique underlyings do not.


Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/signal_frequency.md
## Ledger health — 2026-12-17
| Check                       | Count | Status |
|-----------------------------|------:|--------|
| Current stuck (state)       |     0 | OK |
| Orphaned lots (post-stable) |  1927 | WARN | <<<
| Missing exit records (post) |  1927 | WARN | <<<
| State/ledger mismatches     |     0 | OK |
| Total open lots             |     2 | INFO |
| Total closed lots           |  3400 | INFO |
| Pre-cutoff audit debt       |     0 | INFO |
| Transition audit debt       |   744 | INFO |

Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/ledger_health.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.md
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/2026-12-17_data_quality.csv
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality.json
Wrote /home/runner/work/TradingBot/TradingBot/logs/options_trial/reports/latest_data_quality_snippet.md
CLEAN n=2035 med=-33.3% | TAINTED n=2255 med=-44.4% | KEEP-only n=896 med=+50.0% | KILL=27 KEEP=19
Wrote /home/runner/work/TradingBot/TradingBot/logs/dashboard.html
equity=219.2 router=CONFIRMED leaderboard_rows=108
Wrote /home/runner/work/TradingBot/TradingBot/logs/rubber_band_report.md
| 1 | MA_Squeeze | 5 | 80% | +0.57% | +0.50% | +0.01% | 140.00 | 0.0d | $+1.39 | WATCH |
| 2 | unknown | 32 | 19% | -0.03% | -0.59% | -1.27% | 1.44 | 0.0d | $+0.29 | ACTIVE |
```

---
