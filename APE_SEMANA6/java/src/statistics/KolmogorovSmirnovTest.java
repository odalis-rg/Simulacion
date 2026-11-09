package statistics;

import java.util.Arrays;

/**
 * Prueba de Kolmogorov-Smirnov frente a U(0,1).
 *   D+ = max_i ( i/n - x_(i) )
 *   D- = max_i ( x_(i) - (i-1)/n )
 *   D  = max(D+, D-)
 */
public class KolmogorovSmirnovTest {

    /** Resultado completo de la prueba. */
    public static class Result {
        public int n;
        public double alpha;
        public double dPlus;
        public double dMinus;
        public double dStatistic;
        public double xAtMax;
        public double criticalValue;
        public double pValue;
        public boolean rejectH0;
    }

    private final double alpha;

    public KolmogorovSmirnovTest() {
        this(0.05);
    }

    public KolmogorovSmirnovTest(double alpha) {
        this.alpha = alpha;
    }

    public Result run(double[] data) {
        int n = data.length;
        double[] x = data.clone();
        Arrays.sort(x);

        double dPlus = 0.0, dMinus = 0.0, xAtMax = x[0];
        double best = -1.0;
        for (int i = 0; i < n; i++) {
            double dp = (i + 1.0) / n - x[i];  // Fn(x_i) - F(x_i)
            double dm = x[i] - (double) i / n; // F(x_i) - Fn(x_i^-)
            if (dp > dPlus) dPlus = dp;
            if (dm > dMinus) dMinus = dm;
            double local = Math.max(dp, dm);
            if (local > best) {
                best = local;
                xAtMax = x[i];
            }
        }
        Result r = new Result();
        r.n = n;
        r.alpha = alpha;
        r.dPlus = dPlus;
        r.dMinus = dMinus;
        r.dStatistic = Math.max(dPlus, dMinus);
        r.xAtMax = xAtMax;
        r.criticalValue = criticalValue(alpha, n);
        r.pValue = pValue(r.dStatistic, n);
        r.rejectH0 = r.dStatistic > r.criticalValue;
        return r;
    }

    /** Valor critico asintotico de D: c(alpha)/sqrt(n), con c = sqrt(-ln(alpha/2)/2). */
    public static double criticalValue(double alpha, int n) {
        return Math.sqrt(-0.5 * Math.log(alpha / 2.0)) / Math.sqrt(n);
    }

    /** p-valor asintotico de Kolmogorov (correccion de Stephens). */
    public static double pValue(double d, int n) {
        double sn = Math.sqrt(n);
        double lambda = (sn + 0.12 + 0.11 / sn) * d;
        if (lambda < 0.27) return 1.0;
        double sum = 0.0;
        for (int k = 1; k <= 100; k++) {
            double term = Math.exp(-2.0 * k * k * lambda * lambda);
            sum += ((k % 2 == 1) ? 1 : -1) * term;
            if (term < 1e-16) break;
        }
        return Math.min(1.0, Math.max(0.0, 2.0 * sum));
    }
}
