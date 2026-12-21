from datetime import datetime, date, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
import csv

ROOT = Path(__file__).resolve().parent
def save(path, rows):
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

def ingest(paths,holdout=False):
    out=[]
    for file in paths:
        with open(file,encoding="utf-8-sig") as f:
            data=list(csv.DictReader(f))
        assert len(data)%2==0
        tps={int(float(r['Net PnL USD'])) for r in data if r["Signal"]=="TP"}
        target={(1439,):15,(1539,):16}[tuple(tps)]
        running=0
        for i in range(0,len(data),2):
            ex,en=data[i:i+2]
            assert ex["Type"].startswith("Exit") and en["Type"].startswith("Entry")
            assert ex["Trade number"]==en["Trade number"]==str(1+i//2)
            assert float(en['Size (qty)'])==50 and float(en['Commission USD'])==61
            amt=float(en['Net PnL USD'])
            assert amt==float(ex['Net PnL USD']) and amt.is_integer()
            px=(float(ex['Price USD'])-float(en['Price USD']))*(1 if "long" in en["Type"] else -1)
            assert px*100-61==amt
            running+=amt
            assert running==float(ex["Cumulative PnL USD"])
            # The export is in the chart timezone, not exchange time.
            vn=datetime.fromisoformat(en["Date and time"]).replace(tzinfo=ZoneInfo("Asia/Ho_Chi_Minh"))
            ct=vn.astimezone(ZoneInfo("America/Chicago"))
            tag=en["Signal"]
            assert (17<=ct.hour<20 if tag=="AM" else 9<=ct.hour<11 and tag in ("PMout","PMin"))
            day=ct.date()+timedelta(days=int(ct.hour>=17))
            out.append(dict(day=str(day),session=tag,target=target,id=1+i//2,
                exit=ex["Signal"],net=int(amt),adverse=float(ex["Adverse excursion USD"])))
        print(file.name, target, len(data)//2, running)
    out.sort(key=lambda r:(r['day'],r['session'],r['target']))
    if holdout:
        assert all("2020-01-01" <= r["day"] <= "2021-12-31" and r["target"]==16 for r in out)
    else:
        assert all(r["day"] >= "2022-01-01" for r in out)
    save(ROOT/("KTAB_04_holdout.csv" if holdout else "KTAB_04_trades.csv"),out)

if __name__=="__main__":
    import sys
    if len(sys.argv)==3 and sys.argv[1]=="--holdout":
        ingest([Path(sys.argv[2])],True)
    elif len(sys.argv)!=5:
        raise SystemExit("Pass four TradingView CSV trade lists, each with UTC+7 chart time.")
    else:
        ingest(list(map(Path,sys.argv[1:])))


