"""Independent, research-only loss attribution and fixed-pair proxy experiments.

No brokerage calls, credentials, live orders, or mutation of existing accounts.
Historical closes are indicative, not executable. Frozen parameters are not optimized.
"""
import argparse
import datetime as dt
import json
import math
import statistics
from collections import defaultdict, deque
from pathlib import Path

PAIRS = (("AAPL", "MSFT"), ("SPY", "QQQ"), ("BTC-USD", "ETH-USD"))
LOOKBACK = 60
ENTRY_Z = 2.0
EXIT_Z = 0.5
STOP_Z = 4.0
MAX_HOURS = 168
FEE = .0025
BORROW = .08
GROSS = .50  # 25% long plus 25% short of starting virtual capital


def stamp(s):
    t = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    if t.tzinfo is None:
        raise ValueError("naive timestamp")
    return t


def aligned(a, b):
    def clean(rows):
        out = {}
        for t, p in rows:
            t = stamp(t)
            p = float(p)
            if not math.isfinite(p) or p <= 0 or t in out:
                raise ValueError("invalid/duplicate bar")
            out[t] = p
        return out
    x, y = clean(a), clean(b)
    return [(t, x[t], y[t]) for t in sorted(x.keys() & y.keys())]


def zscore(rows, i):
    if i < LOOKBACK:
        return None
    prior = [math.log(a / b) for _, a, b in rows[i-LOOKBACK:i]]
    sd = statistics.stdev(prior)
    return (math.log(rows[i][1] / rows[i][2]) - statistics.mean(prior)) / sd if sd > 1e-10 else None


def intent(z, side, elapsed):
    if z is None:
        return side
    if side:
        return 0 if abs(z) <= EXIT_Z or abs(z) >= STOP_Z or elapsed >= MAX_HOURS or z * side > 0 else side
    if ENTRY_Z <= abs(z) < STOP_Z:
        return -1 if z > 0 else 1
    return 0


def pair_segment(rows, start, end, fee=FEE):
    """Signal at t; fill only t+1, with equal-dollar signed legs and conservative costs."""
    cash, qa, qb, side, opened, entry_nav = 100., 0., 0., 0, None, None
    trades, peak, drawdown, fees, borrow = [], 100., 0., 0., 0.
    for i in range(start, end-1):
        t, a, b = rows[i]
        nxt, fa, fb = rows[i+1]
        hours = (nxt-t).total_seconds()/3600
        if side:
            charge = (abs(qa*a) if qa < 0 else abs(qb*b)) * BORROW * hours / (365*24)
            cash -= charge
            borrow += charge
        desired = intent(zscore(rows, i), side, (t-opened).total_seconds()/3600 if opened else 0)
        if hours > 96:
            desired = side  # no pretend immediate fill across outages
        if side and desired == 0:
            cost = (abs(qa*fa)+abs(qb*fb))*fee
            cash += qa*fa+qb*fb-cost
            fees += cost
            trades.append(cash-entry_nav)
            qa=qb=0.
            side=0
            opened=None
        elif not side and desired and cash > 0:
            entry_nav=cash
            leg=cash*GROSS/2
            qa,qb=desired*leg/fa,-desired*leg/fb
            cost=2*leg*fee
            cash -= qa*fa+qb*fb+cost
            fees += cost
            side,opened=desired,nxt
        nav=cash+qa*fa+qb*fb
        peak=max(peak,nav)
        drawdown=min(drawdown,nav/peak-1)
    if side:
        _, a, b=rows[end-1]
        cost=(abs(qa*a)+abs(qb*b))*fee
        cash += qa*a+qb*b-cost
        fees += cost
        trades.append(cash-entry_nav)
        drawdown=min(drawdown,cash/peak-1)
    _, a0,b0=rows[start+1]
    _, a1,b1=rows[end-1]
    hold=100*((1-GROSS)+GROSS/2*(a1/a0+b1/b0)*(1-fee)**2)
    return {"return_pct":cash-100, "cash_benchmark_pct":0.,
            "equal_weight_long_benchmark_pct":hold-100,
            "excess_vs_long_pct":cash-hold,"closed_round_trips":len(trades),
            "wins":sum(x>0 for x in trades),"drawdown_pct":100*drawdown,
            "fees":fees,"borrow":borrow,"trade_pnl":trades}


def evaluate_pairs(feed):
    out={}
    for a,b in PAIRS:
        name=a+"/"+b
        try:
            rows=aligned(feed.get(a,[]),feed.get(b,[]))
        except ValueError:
            out[name]={"status":"INVALID_DATA"}
            continue
        if len(rows)<180:
            out[name]={"status":"INSUFFICIENT_ALIGNED_HISTORY","bars":len(rows)}
            continue
        split=int(len(rows)*.7)
        train=pair_segment(rows,LOOKBACK,split)
        test=pair_segment(rows,split,len(rows))
        stress=pair_segment(rows,split,len(rows),FEE*2)
        passed=all(x["return_pct"]>0 and x["excess_vs_long_pct"]>0 and x["closed_round_trips"]>=5
                   for x in (train,test,stress))
        out[name]={"status":"PROXY_PASS_REQUIRES_FRESH_FORWARD_TEST" if passed else "REJECT_OR_INSUFFICIENT",
                   "bars":len(rows),"training":train,"retrospective_validation":test,"cost_stress":stress,
                   "first_bar":rows[0][0].isoformat(),"last_bar":rows[-1][0].isoformat()}
    return out


def loss_attribution(events):
    """FIFO realized P&L with both-side fees allocated; no inferred causal explanation."""
    lots=defaultdict(deque)
    stats=defaultdict(lambda:{"closed_slices":0,"wins":0,"losses":0,"gross_pnl":0.,"fees":0.,"net_pnl":0.})
    for e in events:
        key=e["asset_class"]+":"+e["symbol"]
        q,p,f,m=(float(e[k]) for k in ("qty","price","fee","multiplier"))
        if q<=0 or p<=0 or f<0 or m<=0 or not all(map(math.isfinite,(q,p,f,m))):
            raise ValueError("invalid event")
        if e["side"]=="BUY":
            lots[key].append([q,p,f/q,m])
        elif e["side"]=="SELL":
            remaining=q
            while remaining>1e-7:
                if not lots[key]:
                    raise ValueError("unmatched sale")
                lot=lots[key][0]
                if lot[3]!=m:
                    raise ValueError("multiplier mismatch")
                used=min(remaining,lot[0])
                gross=used*(p-lot[1])*m
                fees=used*(lot[2]+f/q)
                net=gross-fees
                s=stats[key]
                s["closed_slices"]+=1
                s["wins"]+=int(net>0)
                s["losses"]+=int(net<0)
                s["gross_pnl"]+=gross
                s["fees"]+=fees
                s["net_pnl"]+=net
                remaining-=used
                lot[0]-=used
                if lot[0]<=1e-7:
                    lots[key].popleft()
        else:
            raise ValueError("unknown event side")
    return dict(stats)


def generation_totals(reg, observations):
    latest={}
    for row in sorted(observations,key=lambda r:stamp(r["timestamp"])):
        for item in row["workers"].values():
            eq=item.get("equity")
            if isinstance(eq,(int,float)) and math.isfinite(eq) and not item.get("missing_quotes") and item.get("action")!="QUARANTINED":
                latest[item["generation"]]=eq
    active={s["active"] for s in reg["workers"].values()}
    # Generation marks are separate trials, not a compounded investment account.
    return {"active_marked":len(active&latest.keys()),"active_pnl":sum(latest[k]-100 for k in active&latest.keys()),
            "all_marked":len(latest),"all_pnl":sum(x-100 for x in latest.values()),
            "generation_marks":latest}


def forward_pairs(root, feed, now):
    """Prospective, isolated paper trial. Never backfill trades from historical bars.

    Pending decisions fill at the next newly observed completed common close,
    not the signal close. Stale quotes suppress new signals and mark updates.
    """
    path=Path(root)/"edge_pair_forward_v1.json"
    books=json.loads(path.read_text()) if path.exists() else {}
    results={}
    for a,b in PAIRS:
        name=a+"/"+b
        book=books.setdefault(name,{"cash":100.,"qa":0.,"qb":0.,"side":0,"pending":None,
                                    "last":None,"opened":None,"events":[],"fees":0.,"borrow":0.})
        try:
            rows=aligned(feed.get(a,[]),feed.get(b,[]))
        except ValueError:
            results[name]={"status":"INVALID_DATA","equity":None}
            continue
        if len(rows)<=LOOKBACK:
            results[name]={"status":"INSUFFICIENT_DATA","equity":None}
            continue
        t,pa,pb=rows[-1]
        # Yahoo timestamps denote interval starts. market() already filters incomplete bars.
        if t+dt.timedelta(hours=1)>now or now-t>dt.timedelta(hours=3):
            results[name]={"status":"STALE_OR_INCOMPLETE_DATA","equity":None}
            continue
        last=stamp(book["last"]) if book["last"] else None
        if last and t<last:
            results[name]={"status":"OUT_OF_ORDER_DATA","equity":None}
            continue
        if last is None or t>last:
            if last and book["side"]:
                hours=(t-last).total_seconds()/3600
                # Borrow on previous observed short notional, not future data.
                charge=(abs(book["qa"]*book["last_a"]) if book["qa"]<0 else abs(book["qb"]*book["last_b"]))*BORROW*hours/(365*24)
                book["cash"]-=charge
                book["borrow"]+=charge
            pending=book["pending"]
            if last and pending is not None:
                if book["side"] and pending==0:
                    cost=(abs(book["qa"]*pa)+abs(book["qb"]*pb))*FEE
                    book["cash"]+=book["qa"]*pa+book["qb"]*pb-cost
                    book["fees"]+=cost
                    book["events"].append({"timestamp":t.isoformat(),"signal_timestamp":last.isoformat(),"action":"EXIT","pnl":book["cash"]-book["entry_nav"]})
                    book.update(qa=0.,qb=0.,side=0,opened=None)
                elif not book["side"] and pending and book["cash"]>0 and t-last<=dt.timedelta(hours=96):
                    leg=book["cash"]*GROSS/2
                    qa,qb=pending*leg/pa,-pending*leg/pb
                    cost=2*leg*FEE
                    book["entry_nav"]=book["cash"]
                    book["cash"]-=qa*pa+qb*pb+cost
                    book["fees"]+=cost
                    book.update(qa=qa,qb=qb,side=pending,opened=t.isoformat())
                    book["events"].append({"timestamp":t.isoformat(),"signal_timestamp":last.isoformat(),"action":"ENTRY","side":pending,"a":pa,"b":pb})
            if last is None:
                book.update(started=t.isoformat(),start_a=pa,start_b=pb)
            opened=stamp(book["opened"]) if book["opened"] else None
            nav=book["cash"]+book["qa"]*pa+book["qb"]*pb
            desired=intent(zscore(rows,len(rows)-1),book["side"],(t-opened).total_seconds()/3600 if opened else 0)
            # Halt new risk after a 10% equity loss, preserving the trial.
            if nav<=90:
                book["halted"]=True
            if book.get("halted"):
                desired=0
            book.update(pending=desired,last=t.isoformat(),last_a=pa,last_b=pb)
        nav=book["cash"]+book["qa"]*pa+book["qb"]*pb
        exit_cost=(abs(book["qa"]*pa)+abs(book["qb"]*pb))*FEE
        hold=100*((1-GROSS)+GROSS/2*(pa/book["start_a"]+pb/book["start_b"])*(1-FEE)**2)
        results[name]={"status":"HALTED" if book.get("halted") else "FORWARD_INDICATIVE_ONLY",
                       "equity":nav-exit_cost,"benchmark_equity":hold,
                       "round_trips":sum(e["action"]=="EXIT" for e in book["events"]),
                       "started":book["started"],"last":book["last"],"side":book["side"],
                       "fees":book["fees"],"borrow":book["borrow"]}
    path.write_text(json.dumps(books,indent=2,allow_nan=False)+"\n")
    return results


def run(root, feed, now):
    root=Path(root)
    load=lambda name,default: json.loads((root/name).read_text()) if (root/name).exists() else default
    loss={}
    for book in ("state.json","ai_state.json"):
        for worker,record in load(book,{}).items():
            try:
                loss[book+":"+worker]=loss_attribution(record["events"])
            except (ValueError,KeyError,TypeError):
                loss[book+":"+worker]={"status":"UNRECONCILED"}
    totals=generation_totals(load("generation_registry.json",{"workers":{}}),load("generation_observations.json",[]))
    pairs=evaluate_pairs(feed)
    forward=forward_pairs(root,feed,now)
    result={"updated":now.isoformat(),"basis":"INDICATIVE_PROXY_ONLY","generations":totals,
            "active_book_realized_fifo":loss,"pair_historical":pairs,"pair_forward":forward,"live_eligible":False}
    (root/"edge_lab.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    lines=["# Edge lab — evidence, not activity","", "Updated: "+now.isoformat(),"",
           "All generation marks (including retired): "+str(totals["all_marked"])+"; summed virtual P&L: $"+format(totals["all_pnl"],".2f"),
           "Active marks: "+str(totals["active_marked"])+"; virtual P&L: $"+format(totals["active_pnl"],".2f"),"",
           "## Current books: FIFO realized loss attribution","","| Book / worker | Net P&L | Allocated fees | Closed slices |","|---|---:|---:|---:|"]
    for key,stats in sorted(loss.items()):
        if "status" in stats:
            lines.append("| "+key+" | Unreconciled | — | — |")
            continue
        lines.append("| {} | {:+.2f} | {:.2f} | {} |".format(key,sum(s["net_pnl"] for s in stats.values()),sum(s["fees"] for s in stats.values()),sum(s["closed_slices"] for s in stats.values())))
    lines+=["","## Fixed-pair historical proxies","",
            "Equal-dollar long/short, not beta-neutral. 25 bp each side, 8% annual short borrow; stress doubles trading costs. No actual shorts or broker fills.",
            "Cash and exposure-matched long basket benchmarks; no optimization, no untouched holdout.","",
            "| Pair | Status | Validation % | Long benchmark % | Stress % | Closed trips |","|---|---|---:|---:|---:|---:|"]
    for name,p in pairs.items():
        v=p.get("retrospective_validation",{})
        lines.append("| {} | {} | {} | {} | {} | {} |".format(name,p["status"],round(v["return_pct"],2) if v else "—",round(v["equal_weight_long_benchmark_pct"],2) if v else "—",round(p["cost_stress"]["return_pct"],2) if v else "—",v.get("closed_round_trips","—")))
    lines+=["","## Separate prospective pair trials","","Each starts with $100 at its first observed fresh close. Signals fill on a later observed close. Shorting is simulated only; borrow availability, dividends, funding and executable prices are unverified.","",
            "| Pair | Status | Equity | Long basket | Completed trips |","|---|---|---:|---:|---:|"]
    for name,p in forward.items():
        lines.append("| {} | {} | {} | {} | {} |".format(name,p["status"],round(p["equity"],2) if p.get("equity") is not None else "—",round(p["benchmark_equity"],2) if "benchmark_equity" in p else "—",p.get("round_trips","—")))
    lines+=["","No live eligibility. The fixed prospective trials run for research independently of the historical screens; neither is proven profitable.",""]
    (root/"EDGE_LAB.md").write_text("\n".join(lines))
    return result


def main():
    from run_virtual import market, UTC
    p=argparse.ArgumentParser()
    p.add_argument("--dir",required=True)
    args=p.parse_args()
    now=dt.datetime.now(UTC)
    run(args.dir,market(now),now)


if __name__=="__main__":
    main()
