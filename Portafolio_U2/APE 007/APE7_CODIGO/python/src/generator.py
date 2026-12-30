"""Generador Congruencial Lineal (LCG) reproducible."""

class LinearCongruentialGenerator:
    """LCG con aritmética entera exacta."""

    MODULUS = 2**31
    MULTIPLIER = 1_103_515_245
    INCREMENT = 12_345
    DEFAULT_SEED = 12345
    def __init__(self, seed: int = DEFAULT_SEED) -> None:
        if not 0 <= seed < self.MODULUS:
            raise ValueError(f"La semilla debe estar entre 0 y {self.MODULUS - 1}.")
        self.state = seed

    def next_int(self) -> int:
        self.state = (
            self.MULTIPLIER * self.state + self.INCREMENT
        ) % self.MODULUS
        return self.state

    def next_float(self) -> float:
        """Devuelve un valor en [0, 1)."""
        return self.next_int() / self.MODULUS
