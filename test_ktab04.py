import unittest
from datetime import date,timedelta
from ktab04_sim import Trade, replay, read, stats, select, windows, PERIODS

d=date(2026,2,2)
def path(*days):
    return {d+timedelta(days=i):day for i,day in enumerate(days)}
win=Trade("AM",1539,-180.5,"TP")
loss=Trade("AM",-1561,-1530.5,"SL")
pm=Trade("PMout",1539,-780.5,"TP")

class Rules(unittest.TestCase):
    def test_two_wins(self):
        b=path([win],[win])
        self.assertEqual(replay(b,d),("passed",2,2))
        self.assertEqual(replay(b,d,ticks=1)[0],"passed")
        self.assertEqual(replay(b,d,ticks=2)[0],"open")
        short=win._replace(net=1439)
        self.assertEqual(replay(path([short],[short]),d)[0],"open")
    def test_consistency(self):
        self.assertEqual(replay(path([win,pm],[win]),d)[0],"open")
        self.assertEqual(replay(path([win,pm],[win],[win]),d),("passed",3,4))
    def test_intraday(self):
        self.assertEqual(replay(path([loss,pm]),d)[0],"breach")
        self.assertEqual(replay(path([loss],[pm]),d,guard=True)[0],"blocked")
        self.assertEqual(replay(path([loss],[win._replace(adverse=-439)]),d)[0],"breach")
        self.assertEqual(replay(path([loss],[win._replace(adverse=-438.5)]),d)[0],"open")
    def test_trailing_and_cap(self):
        self.assertEqual(replay(path([win],[loss],[pm]),d)[0],"breach")
        self.assertEqual(replay(path([win,pm],[loss],[pm]),d)[0],"open")
        self.assertEqual(replay(path([win,loss]),d)[0],"open")
    def test_real_trades(self):
        b=read()
        self.assertEqual(b[16][date(2023,7,10)],[loss,pm])
        self.assertEqual(select([win,pm],"first"),[win])
        self.assertEqual(select([pm],"first"),[pm])
        self.assertEqual(select([pm._replace(tag="PMin")],"first_out"),[])
        expected={(16,"2024-26"):(343,179,7402),(16,"2022-23"):(241,118,-16626),
                  (15,"2024-26"):(343,183,4077),(15,"2022-23"):(241,119,-22076)}
        for (target,period),answers in expected.items():
            start,end=PERIODS[period]
            s=stats({t:g for t,g in b[target].items() if start<=t<=end})
            self.assertEqual((s["trades"],s["wins"],s["net"]),answers)
    def test_holdout(self):
        b=read(True)[16]
        s=stats(b)
        self.assertEqual((s["trades"],s["wins"],s["net"]),(120,53,-35145))
        self.assertEqual(min(b),date(2020,12,22))
        g=stats({k:select(v,"pm_free") for k,v in b.items() if k.year==2021})
        self.assertEqual((g["trades"],g["wins"],g["net"]),(29,9,-16394))
        self.assertEqual(select([win,pm],"pm_free"),[])
        self.assertEqual(select([pm],"pm_free"),[pm])
    def test_sessions_partition(self):
        books={**read(True)[16],**read()[16]}
        for group in books.values():
            self.assertEqual(select(group,"AM")+select(group,"pm_free"),select(group,"first"))
            self.assertEqual(select(group,"first")+select(group,"pm_second"),group)
        b={k:select(v,"first") for k,v in books.items() if k.year>=2021}
        result=windows(b,date(2021,1,1),PERIODS["all"][1],0,False,1)
        self.assertEqual(tuple(result[k] for k in ("starts","passed","breach","unresolved")),(1535,456,1065,14))
    def test_window(self):
        self.assertEqual(windows({},d,d+timedelta(days=29),0,False,1)["unresolved"],1)
        self.assertEqual(replay({d:[win],d+timedelta(days=30):[win]},d)[0],"open")

if __name__=="__main__": unittest.main()
