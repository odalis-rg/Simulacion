import argparse
from pathlib import Path
from lcg_generator import LCGGenerator
from chi_square_test import ChiSquareTest
from ks_test import KolmogorovSmirnovTest
from benchmark import Benchmark
from plotter import Plotter

def main():
    p=argparse.ArgumentParser()
    for name,default in [('seed',12345),('a',1664525),('c',1013904223),('m',2**32),('n',10000)]: p.add_argument('--'+name,type=int,default=default)
    p.add_argument('--output',default='results'); p.add_argument('--benchmark',action='store_true')
    args=p.parse_args()
    if args.n<1: p.error('n debe ser positivo')
    values=LCGGenerator(args.seed,args.a,args.c,args.m).generate(args.n)
    observed,expected,stat,pv,reject=ChiSquareTest().run(values)
    print('Frecuencias observadas:',observed,'esperada:',expected,'chi²:',stat,'p:',pv,'rechazar H0:',reject)
    d,pv,reject=KolmogorovSmirnovTest().run(values)
    print('KS D:',d,'p:',pv,'rechazar H0:',reject)
    Plotter().ecdf(values,Path(args.output)/'ks_ecdf.png')
    if args.benchmark:
        for row in Benchmark().run(args): print(row)
if __name__=='__main__': main()
