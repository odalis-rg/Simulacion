import argparse
from distributions import TargetDistribution
from rejection_sampler import RejectionSampler
from efficiency_analyzer import EfficiencyAnalyzer
from plotter import Plotter


def main():
    parser = argparse.ArgumentParser(description='Método de aceptación-rechazo')
    parser.add_argument('--seed', type=int, default=12345)
    parser.add_argument('--sizes', type=int, nargs='+', default=[1000, 5000, 10000])
    parser.add_argument('--output', default='output/python')
    parser.add_argument('--no-plots', action='store_true')
    args = parser.parse_args()
    if args.seed < 0 or any(n <= 0 for n in args.sizes):
        parser.error('Semilla no negativa y tamaños positivos requeridos')
    sampler = RejectionSampler(args.seed)
    analyzer = EfficiencyAnalyzer()
    plotter = None if args.no_plots else Plotter(args.output)
    rows = []
    for power in (1, 2):
        for n in args.sizes:
            result = sampler.sample(TargetDistribution(power), n)
            rows.append(analyzer.summarize(result))
            if plotter:
                plotter.plot(result)
    analyzer.print_table(rows)
    analyzer.export(rows, f'{args.output}/eficiencia.csv')


if __name__ == '__main__':
    main()
