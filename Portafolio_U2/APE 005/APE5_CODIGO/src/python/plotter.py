import matplotlib.pyplot as plt
from lcg_generator import LCG

class Plotter:
    def save(self, values, alternate, directory):
        directory.mkdir(parents=True, exist_ok=True)
        u, v = LCG.normalize(values), LCG.normalize(alternate)
        fig, ax = plt.subplots()
        ax.plot(range(1, len(u)+1), u, label='Semilla original', linewidth=.6)
        ax.plot(range(1, len(v)+1), v, label='Semilla alternativa', linewidth=.6, alpha=.65)
        ax.set(xlabel='Observación', ylabel='U', title='Secuencia LCG')
        ax.legend(); fig.tight_layout(); fig.savefig(directory/'secuencia.png'); plt.close(fig)
        fig, ax = plt.subplots()
        ax.scatter(u[:-1], u[1:], s=4)
        ax.set(xlabel='U(i)', ylabel='U(i+1)', title='Pares consecutivos', xlim=(0,1), ylim=(0,1))
        fig.tight_layout(); fig.savefig(directory/'dispersion.png'); plt.close(fig)
