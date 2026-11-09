"""Generador Congruencial Lineal (LCG) vectorizado con NumPy.

    X_{n+1} = (a * X_n + c) mod m ,   U_n = X_n / m

Vectorizacion por "salto" (jump-ahead): si se conocen A_L y C_L tales que
X_{n+L} = (A_L * X_n + C_L) mod m, entonces una secuencia de longitud L se
duplica con una sola operacion vectorial:
    A_{2L} = A_L^2 mod m ,   C_{2L} = (A_L * C_L + C_L) mod m
Asi se generan N numeros en ~log2(N) pasos vectoriales.
"""
import numpy as np


class LCGGenerator:
    DEFAULT_A = 1664525
    DEFAULT_C = 1013904223
    DEFAULT_M = 2 ** 32
    DEFAULT_SEED = 12345

    def __init__(self, a=DEFAULT_A, c=DEFAULT_C, m=DEFAULT_M, seed=DEFAULT_SEED):
        if not (1 < m <= 2 ** 32):
            raise ValueError("Se requiere 1 < m <= 2^32 (aritmetica exacta en uint64).")
        if not (0 < a < m):
            raise ValueError("Se requiere 0 < a < m.")
        if not (0 <= c < m):
            raise ValueError("Se requiere 0 <= c < m.")
        if not (0 <= seed < m):
            raise ValueError("Se requiere 0 <= semilla < m.")
        self.a, self.c, self.m, self.seed = int(a), int(c), int(m), int(seed)

    def generate_integers(self, n):
        """Devuelve X_1..X_n (uint64) de forma vectorizada."""
        if n < 1:
            raise ValueError("n debe ser >= 1")
        m = self.m
        seq = np.array([(self.a * self.seed + self.c) % m], dtype=np.uint64)
        A, C = self.a, self.c            # salto de longitud L = len(seq) = 1
        mod = np.uint64(m)
        while seq.size < n:
            # (seq*A + C) puede envolver mod 2^64: es exacto porque m divide 2^64
            # cuando m = 2^32; para m < 2^32 el producto nunca desborda.
            nxt = (seq * np.uint64(A) + np.uint64(C)) % mod
            seq = np.concatenate((seq, nxt))
            A, C = (A * A) % m, (A * C + C) % m
        return seq[:n]

    def generate(self, n):
        """Devuelve U_1..U_n en [0,1) (float64)."""
        return self.generate_integers(n).astype(np.float64) / self.m

    def generate_sequential(self, n):
        """Version secuencial de referencia (para verificar la vectorizada)."""
        x = self.seed
        out = np.empty(n, dtype=np.float64)
        for i in range(n):
            x = (self.a * x + self.c) % self.m
            out[i] = x / self.m
        return out

    def __repr__(self):
        return f"LCG(a={self.a}, c={self.c}, m={self.m}, semilla={self.seed})"
