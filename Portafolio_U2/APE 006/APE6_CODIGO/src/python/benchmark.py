import csv
from pathlib import Path
from time import perf_counter
from lcg_generator import LCGGenerator
from chi_square_test import ChiSquareTest
from ks_test import KolmogorovSmirnovTest

class Benchmark:
    def run(self, args):
        rows=[]
        for n in (1000,10000,100000,1000000):
            start=perf_counter()
            values=LCGGenerator(args.seed,args.a,args.c,args.m).generate(n)
            elapsed=perf_counter()-start
            _,_,chi,cp,cr=ChiSquareTest().run(values)
            ks,kp,kr=KolmogorovSmirnovTest().run(values)
            rows.append(dict(n=n,seed=args.seed,a=args.a,c=args.c,m=args.m,chi2=chi,chi_p=cp,chi_reject=cr,ks_d=ks,ks_p=kp,ks_reject=kr,generation_seconds=elapsed))
        path=Path(args.output)/'python_benchmark.csv'; path.parent.mkdir(parents=True,exist_ok=True)
        with path.open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
        return rows
