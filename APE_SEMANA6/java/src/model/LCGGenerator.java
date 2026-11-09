package model;

/**
 * Generador Congruencial Lineal (LCG):
 *     X_{n+1} = (a * X_n + c) mod m
 * Los numeros U_n = X_n / m se distribuyen (idealmente) U(0,1).
 *
 * Por defecto usa los parametros de Numerical Recipes:
 *     a = 1664525, c = 1013904223, m = 2^32
 */
public class LCGGenerator {

    public static final long DEFAULT_A = 1664525L;
    public static final long DEFAULT_C = 1013904223L;
    public static final long DEFAULT_M = 1L << 32;
    public static final long DEFAULT_SEED = 12345L;

    private final long a;
    private final long c;
    private final long m;
    private final long seed;
    private long state;

    public LCGGenerator() {
        this(DEFAULT_A, DEFAULT_C, DEFAULT_M, DEFAULT_SEED);
    }

    public LCGGenerator(long a, long c, long m, long seed) {
        if (m <= 1) throw new IllegalArgumentException("m debe ser > 1");
        if (a <= 0 || a >= m) throw new IllegalArgumentException("Se requiere 0 < a < m");
        if (c < 0 || c >= m) throw new IllegalArgumentException("Se requiere 0 <= c < m");
        if (seed < 0 || seed >= m) throw new IllegalArgumentException("Se requiere 0 <= semilla < m");
        try {
            Math.addExact(Math.multiplyExact(a, m - 1), c); // evita desbordamiento de long
        } catch (ArithmeticException ex) {
            throw new IllegalArgumentException("a*(m-1)+c desborda un long; use parametros menores");
        }
        this.a = a;
        this.c = c;
        this.m = m;
        this.seed = seed;
        this.state = seed;
    }

    /** Reinicia el generador a la semilla original. */
    public void reset() {
        state = seed;
    }

    /** Siguiente numero pseudoaleatorio en [0,1). */
    public double next() {
        state = (a * state + c) % m;
        return (double) state / (double) m;
    }

    /** Genera n numeros desde la semilla (reinicia antes de generar). */
    public double[] generate(int n) {
        reset();
        double[] u = new double[n];
        for (int i = 0; i < n; i++) {
            u[i] = next();
        }
        return u;
    }

    public long getA() { return a; }
    public long getC() { return c; }
    public long getM() { return m; }
    public long getSeed() { return seed; }

    @Override
    public String toString() {
        return String.format("LCG(a=%d, c=%d, m=%d, semilla=%d)", a, c, m, seed);
    }
}
