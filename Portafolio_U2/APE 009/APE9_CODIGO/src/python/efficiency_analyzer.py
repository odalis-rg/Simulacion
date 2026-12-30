import csv
from pathlib import Path


class EfficiencyAnalyzer:
    @staticmethod
    def summarize(result):
        n = len(result.candidates)
        accepted = len(result.accepted)
        theory = result.distribution.theoretical_efficiency
        return {'distribution': result.distribution.label, 'N': n,
                'accepted': accepted, 'rejected': n - accepted,
                'experimental_pct': 100 * accepted / n,
                'theoretical_pct': 100 * theory,
                'difference_pp': 100 * (accepted / n - theory)}

    @staticmethod
    def export(rows, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)

    @staticmethod
    def print_table(rows):
        print(f"{'Distribución':18} {'N':>7} {'Aceptados':>10} {'Rechazados':>11} {'Exp. %':>9} {'Teo. %':>9}")
        for r in rows:
            print(f"{r['distribution']:18} {r['N']:7} {r['accepted']:10} {r['rejected']:11} {r['experimental_pct']:9.2f} {r['theoretical_pct']:9.2f}")
