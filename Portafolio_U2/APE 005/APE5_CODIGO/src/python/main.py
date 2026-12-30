import argparse
import csv
from pathlib import Path
from lcg_generator import LCG
from comparator import Comparator
from analyzer import Analyzer
from plotter import Plotter

def main():
    p = argparse.ArgumentParser(description='Práctica 05: LCG')
    p.add_argument('--seed', type=int, default=12345)
    p.add_argument('--alternate-seed', type=int, default=54321)
    p.add_argument('--count', type=int, default=10000)
    p.add_argument('--period-limit', type=int, default=10000)
    p.add_argument('--output', type=Path, default=Path('out'))
    p.add_argument('--java-csv', type=Path)
    args = p.parse_args()
    if args.count < 20 or args.period_limit < 1:
        p.error('count debe ser al menos 20 y period-limit positivo')
    if any(not -(2**63) <= s < 2**63 for s in (args.seed,args.alternate_seed)):
        p.error('Las semillas deben caber en un entero Java de 64 bits')
    first = LCG(args.seed).generate(args.count)
    second = LCG(args.alternate_seed).generate(args.count)
    comparator, analyzer = Comparator(), Analyzer()
    args.output.mkdir(parents=True, exist_ok=True)
    with (args.output/'python.csv').open('w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f); writer.writerow(['index','base','alternate'])
        writer.writerows((i,a,b) for i,(a,b) in enumerate(zip(first,second),1))
    print('Primeras 20 observaciones (base, alternativa):')
    for row in comparator.compare(first,second): print(*row)
    for seed, values in ((args.seed,first),(args.alternate_seed,second)):
        print('Semilla',seed, analyzer.metrics(values))
        print('Período observado:', analyzer.period(seed,args.period_limit) or f'no retorna en {args.period_limit} pasos')
    print('Período teórico:', analyzer.theoretical_period())
    if args.java_csv:
        with args.java_csv.open(newline='', encoding='utf-8') as f:
            rows = list(csv.reader(f))
        expected = [['index','base','alternate']] + [[str(i),str(a),str(b)] for i,(a,b) in enumerate(zip(first,second),1)]
        if rows != expected:
            print('ERROR: Python y Java no coinciden'); raise SystemExit(1)
        print('Python y Java coinciden en las primeras 20 y en toda la secuencia de ambas semillas.')
    Plotter().save(first,second,args.output)

if __name__ == '__main__':
    main()
