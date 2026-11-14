
package com.simulacion.buffon.generator;

/** Generador Congruencial Lineal (LCG). */
public class LinearCongruentialGenerator {

    public static final long MODULUS = 1L << 31;
    public static final long MULTIPLIER = 1_103_515_245L;
    public static final long INCREMENT = 12_345L;

    // Semilla diferente a Python para obtener otra secuencia.
    public static final long DEFAULT_SEED = 12_345L;

    private long state;

    public LinearCongruentialGenerator() {
        this(DEFAULT_SEED);
    }

    public LinearCongruentialGenerator(long seed) {
        if (seed < 0 || seed >= MODULUS) {
            throw new IllegalArgumentException(
                "La semilla está fuera del rango permitido."
            );
        }
        this.state = seed;
    }

    public long nextInt() {
        state = (MULTIPLIER * state + INCREMENT) % MODULUS;
        return state;
    }

    public double nextDouble() {
        return nextInt() / (double) MODULUS;
    }
}

