from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


class Plotter:
    def __init__(self, output_dir):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def plot(self, result):
        d = result.distribution
        x = np.linspace(0, 1, 400)
        stem = f'p{d.power}_n{len(result.candidates)}'
        fig, ax = plt.subplots()
        ax.hist(result.accepted, bins=25, range=(0, 1), density=True,
                alpha=.5, label='Histograma de aceptados')
        ax.plot(x, d.density(x), color='black', label='Densidad teórica')
        ax.set(xlabel='x', ylabel='Densidad', title=d.label)
        ax.legend()
        fig.tight_layout()
        fig.savefig(self.output_dir / f'{stem}_histograma.png', dpi=150)
        plt.close(fig)
        fig, ax = plt.subplots()
        mask = result.accepted_mask
        ax.scatter(result.candidates[~mask], result.uniforms[~mask], s=5, alpha=.35, label='Rechazados')
        ax.scatter(result.candidates[mask], result.uniforms[mask], s=5, alpha=.35, label='Aceptados')
        ax.plot(x, d.acceptance_probability(x), color='black', label='Umbral')
        ax.set(xlabel='Candidato X', ylabel='Uniforme U', title=d.label, xlim=(0,1), ylim=(0,1))
        ax.legend()
        fig.tight_layout()
        fig.savefig(self.output_dir / f'{stem}_puntos.png', dpi=150)
        plt.close(fig)
