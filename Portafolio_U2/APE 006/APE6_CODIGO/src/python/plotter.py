import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

class Plotter:
    def ecdf(self, values, path):
        x = np.sort(values)
        y = np.arange(1, len(x)+1)/len(x)
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        fig, ax = plt.subplots()
        ax.step(x, y, where='post', label='FDA empírica')
        ax.plot([0,1],[0,1], '--', label='FDA teórica U(0,1)')
        ax.set(xlabel='u', ylabel='F(u)', title='Kolmogorov-Smirnov')
        ax.legend(); fig.savefig(path, dpi=150, bbox_inches='tight'); plt.close(fig)
