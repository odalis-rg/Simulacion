import java.util.ArrayList;
import java.util.List;

public class LCGGenerator {
    private final long seed;
    private final long a = 1664525L;
    private final long c = 1013904223L;
    private final long m = 4294967296L;

    public LCGGenerator(long seed) {
        this.seed = seed;
    }

    public List<double[]> generate(int n) {
        List<double[]> values = new ArrayList<>();
        long x = seed;
        for (int i = 0; i < n; i++) {
            // El producto y la suma caben en long (64 bits).
            x = (a * x + c) % m;
            double u = (double) x / (double) m;
            values.add(new double[]{(double) x, u});
        }
        return values;
    }

    public long theoreticalPeriod() {
        // Para m=2^32, las condiciones de Hull-Dobell se cumplen
        // si c es impar y a-1 es divisible por 4.
        if (c % 2 == 1 && (a - 1) % 4 == 0) {
            return m;
        }
        return -1;
    }
}
