"""Deterministic API-free regression tests for the independent edge lab."""
import datetime as dt
import sys
import json
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from edge_lab import aligned, zscore, pair_segment, loss_attribution, generation_totals, evaluate_pairs, forward_pairs
from groq_research import backtest

class EdgeLabTests(unittest.TestCase):
    def test_aligned_timestamps_and_duplicate_rejection(self):
        a=[("2026-01-01T00:00:00Z",100),("2026-01-01T01:00:00Z",101)]
        b=[("2026-01-01T01:00:00Z",99)]
        self.assertEqual(len(aligned(a,b)),1)
        with self.assertRaises(ValueError):
            aligned(a+a,b)

    def test_fifo_partial_exit_counts_both_fees(self):
        def event(side,q,p,f):
            return dict(asset_class="us_equity",symbol="ABC",side=side,qty=q,price=p,fee=f,multiplier=1)
        result=loss_attribution([event("BUY",2,10,.2),event("SELL",1,11,.1),event("SELL",1,9,.1)])["us_equity:ABC"]
        self.assertAlmostEqual(result["gross_pnl"],0)
        self.assertAlmostEqual(result["fees"],.4)
        self.assertAlmostEqual(result["net_pnl"],-.4)
        self.assertEqual((result["wins"],result["losses"]),(1,1))
        with self.assertRaises(ValueError):
            loss_attribution([event("SELL",1,10,.1)])

    def test_archived_losses_not_erased(self):
        reg={"workers":{"S01":{"active":"S01b"}}}
        def row(day,gen,eq,missing=False):
            return {"timestamp":f"2026-01-{day:02d}T00:00:00Z","workers":{"S01":{"generation":gen,"equity":eq,"missing_quotes":missing}}}
        x=generation_totals(reg,[row(1,"S01a",90),row(2,"S01b",101),row(3,"S01b",150,True)])
        self.assertEqual(x["active_pnl"],1)
        self.assertEqual(x["all_pnl"],-9)

    def test_pair_next_bar_and_costs(self):
        first=dt.datetime(2026,1,1,tzinfo=dt.timezone.utc)
        rows=[(first+dt.timedelta(hours=i),100+(.1 if i%2 else -.1),100.) for i in range(70)]
        rows[60]=(rows[60][0],100.3,100.)
        rows[61]=(rows[61][0],100.1,100.)
        rows[62]=(rows[62][0],100.,100.)
        self.assertGreater(zscore(rows,60),2)
        a=pair_segment(rows,60,len(rows),.0025)
        b=pair_segment(rows,60,len(rows),.005)
        self.assertGreater(a["closed_round_trips"],0)
        self.assertGreater(a["fees"],0)
        self.assertLess(b["return_pct"],a["return_pct"])
        self.assertLess(a["return_pct"],0)  # cannot capture signal-bar price jump
        self.assertEqual(evaluate_pairs({})["AAPL/MSFT"]["status"],"INSUFFICIENT_ALIGNED_HISTORY")

    def test_forward_trial_never_fills_signal_bar_or_duplicate_bar(self):
        first=dt.datetime(2026,1,1,tzinfo=dt.timezone.utc)
        rows=[((first+dt.timedelta(hours=i)).isoformat(),100+(.1 if i%2 else -.1)) for i in range(61)]
        rows[-1]=(rows[-1][0],100.3)
        feed={"AAPL":rows,"MSFT":[(t,100.) for t,_ in rows]}
        now=first+dt.timedelta(hours=61,minutes=5)
        with tempfile.TemporaryDirectory() as root:
            path=Path(root)/"edge_pair_forward_v1.json"
            forward_pairs(root,feed,now)
            forward_pairs(root,feed,now)
            self.assertEqual(json.loads(path.read_text())["AAPL/MSFT"]["events"],[])
            feed["AAPL"].append(((first+dt.timedelta(hours=61)).isoformat(),100.1))
            feed["MSFT"].append(((first+dt.timedelta(hours=61)).isoformat(),100.))
            forward_pairs(root,feed,now+dt.timedelta(hours=1))
            book=json.loads(path.read_text())["AAPL/MSFT"]
            self.assertEqual(len(book["events"]),1)
            self.assertEqual(book["events"][0]["action"],"ENTRY")
            self.assertNotEqual(book["events"][0]["timestamp"],book["events"][0]["signal_timestamp"])
            self.assertAlmostEqual(book["fees"],.125)

    def test_trend_that_only_matches_hold_fails_gate(self):
        bars=[(str(i),100+i*.4) for i in range(220)]
        result=backtest(bars,{"family":"trend","lookback":12,"threshold":.001})
        self.assertIn("buy_hold_pct",result["retrospective_validation"])
        self.assertIn("cost_stress",result)
        self.assertFalse(result["benchmark_gate_pass"])

if __name__=="__main__":
    unittest.main()
