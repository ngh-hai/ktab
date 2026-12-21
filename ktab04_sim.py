"""Offline replay of 50-MNQ hypothetical trades. Python 3.10+. No connections."""
from collections import defaultdict,Counter
from datetime import date,timedelta
from statistics import median
from typing import NamedTuple
import csv
from ktab04_import import ROOT, save

class Trade(NamedTuple):
    tag:str
    net:int                  # USD after 61 USD commission
    adverse:float            # reported open adverse excursion, negative
    reason:str

PERIODS={"2022-23":(date(2022,1,1),date(2023,12,31)),
         "2024-26":(date(2024,1,1),date(2026,12,18)),
         "all":(date(2022,1,1),date(2026,12,18))}
POLICIES=("AM","PM","first","both","PMout","first_out","pm_free","pm_second")
def read(holdout=False):
    deals={15:defaultdict(list),16:defaultdict(list)}
    start,end=(date(2020,1,1),date(2021,12,31)) if holdout else PERIODS["all"]
    with (ROOT/("KTAB_04_holdout.csv" if holdout else "KTAB_04_trades.csv")).open(encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            t=int(row["target"])
            tr=Trade(row["session"],int(row["net"]),float(row["adverse"]),row["exit"])
            assert tr.adverse<=0 and tr.reason in ("Time","TP","SL")
            if tr.reason=="SL": assert tr.net==-1561
            if tr.reason=="TP": assert tr.net==100*t-61
            d=date.fromisoformat(row["day"])
            assert d.weekday()<5 and start<=d<=end
            group=deals[t][d]
            assert not group or (len(group)==1 and group[0].tag=="AM" and tr.tag.startswith("PM"))
            group.append(tr)
    keys=lambda t:[(d,r.tag) for d,ls in deals[t].items() for r in ls]
    if holdout:
        assert not keys(15) and keys(16)
    else:
        assert keys(15)==keys(16)
    return deals

def select(group,policy):
    if policy=="pm_free": return [t for t in group[:1] if t.tag.startswith("PM")]
    if policy=="pm_second": return group[1:]
    if policy=="both": return group
    if policy=="first": return group[:1]
    if policy=="first_out": return [t for t in group if t.tag!="PMin"][:1]
    return [t for t in group if t.tag.startswith(policy)]

def replay(book,start,days=30,ticks=0,guard=False):
    # USD relative to 50K. No optional DLL. One contract tick x 50 = $25.
    bal,floor,best,n=0,-2000,0,0
    cost=ticks*25
    for k in range(days):
        day=start+timedelta(days=k)
        prev=bal
        for t in book.get(day,()):
            if guard and bal-1561-cost<=floor:
                return "blocked",k+1,n
            n+=1
            # MAE already includes entry commission. Check the exit including both fees.
            # Stress deducts the full round-trip cost at entry, no change to fill sequence.
            if bal+min(t.adverse,t.net)-cost<=floor:
                return "breach",k+1,n
            bal+=t.net-cost
        best=max(best,bal-prev)
        if bal>=3000 and best*100<=55*bal:
            return "passed",k+1,n
        floor=max(floor,min(0,bal-2000))
        if guard and bal-1561-cost<=floor:
            return "blocked",k+1,n
    return "open",days,n

def stats(book):
    trades=[t for group in book.values() for t in group]
    net=sum(t.net for t in trades)
    n=len(trades)
    wins=sum(t.net>0 for t in trades)
    return dict(trades=n,wins=wins,win_pct=round(100*wins/n,2) if n else None,tp=sum(t.reason=="TP" for t in trades),
                sl=sum(t.reason=="SL" for t in trades),time_exit=sum(t.reason=="Time" for t in trades),
                gross=net+61*n,net=net,less_1tick=net-25*n,less_2ticks=net-50*n,
                both_filled_days=sum(len(g)>1 for g in book.values()))
def windows(book,a,b,ticks,guard,step):
    starts=[a+timedelta(days=k) for k in range(0,(b-a).days-28,step)]
    if step==1: starts=[d for d in starts if d.weekday()<5]
    cases=[replay(book,d,ticks=ticks,guard=guard) for d in starts]
    c=Counter(v[0] for v in cases)
    success=[v[1] for v in cases if v[0]=="passed"]
    return dict(starts=len(cases),passed=c["passed"],pass_pct=round(100*c["passed"]/len(cases),2),
                breach=c["breach"],blocked=c["blocked"],unresolved=c["open"],
                median_days_pass=median(success) if success else "",
                pass_in_two_trades=sum(s=="passed" and n==2 for s,_,n in cases))
def build():
    books=read()
    evaluation=read(True)[16]
    validation={d:g for d,g in evaluation.items() if d.year==2021}
    combined={**validation,**books[16]}
    # "all" in PERIODS refers to the original discovery period only.
    cases=[("2022-26" if p=="all" else p,a,b,t,books[t])
           for p,(a,b) in PERIODS.items() for t in (16,15)]
    cases += [("holdout_2021",date(2021,1,1),date(2021,12,31),16,validation),
              ("2021-26",date(2021,1,1),PERIODS["all"][1],16,combined)]
    raw,results,years=[],[],[]
    for name,a,b,target,source in cases:
        for policy in POLICIES:
            label=dict(period=name,target=target,policy=policy)
            book={d:select(g,policy) for d,g in source.items() if a<=d<=b}
            raw.append(dict(**label,**stats(book)))
            for tick in (0,1,2):
                for guard in (False,True):
                    for step in (1,30):
                        line=windows(book,a,b,tick,guard,step)
                        assert sum(line[k] for k in ["passed","breach","blocked","unresolved"])==line["starts"]
                        results.append(dict(**label,ticks=tick,guard=int(guard),step=step,**line))
    for y in range(2021,2027):
        for target in ((16,) if y==2021 else (16,15)):
            source=combined if target==16 else books[target]
            for policy in POLICIES:
                groups={d:select(g,policy) for d,g in source.items() if d.year==y}
                years.append(dict(year=y,target=target,policy=policy,**stats(groups)))
    save(ROOT/"KTAB_04_years.csv",years)
    save(ROOT/"KTAB_04_sessions.csv",raw)
    save(ROOT/"KTAB_04_combine.csv",results)
    print("OK",len(raw),"session rows,",len(results),"account rows")
if __name__=="__main__": build()

