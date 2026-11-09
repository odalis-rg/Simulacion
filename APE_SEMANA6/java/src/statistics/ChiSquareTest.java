package statistics;

/**
 * Prueba de bondad de ajuste Chi-cuadrado para uniformidad U(0,1).
 * H0: los datos provienen de una distribucion uniforme continua en [0,1).
 *
 * Incluye la gamma incompleta regularizada (sin librerias externas) para
 * calcular el p-valor y el valor critico chi2(1-alpha, gl).
 */
public class ChiSquareTest {

    /** Resultado completo de la prueba. */
    public static class Result {
        public int n;
        public int k;
        public int degreesOfFreedom;
        public double alpha;
        public long[] observed;
        public double[] expected;
        public double statistic;
        public double criticalValue;
        public double pValue;
        public boolean rejectH0;
    }

    private final int intervals;
    private final double alpha;

    public ChiSquareTest() {
        this(10, 0.05);
    }

    public ChiSquareTest(int intervals, double alpha) {
        if (intervals < 2) throw new IllegalArgumentException("Se requieren al menos 2 intervalos");
        this.intervals = intervals;
        this.alpha = alpha;
    }

    public Result run(double[] data) {
        int n = data.length;
        Result r = new Result();
        r.n = n;
        r.k = intervals;
        r.alpha = alpha;
        r.degreesOfFreedom = intervals - 1;
        r.observed = new long[intervals];
        r.expected = new double[intervals];

        for (double x : data) {
            int idx = (int) (x * intervals);
            if (idx >= intervals) idx = intervals - 1;
            r.observed[idx]++;
        }
        double e = (double) n / intervals;
        double chi = 0.0;
        for (int i = 0; i < intervals; i++) {
            r.expected[i] = e;
            double diff = r.observed[i] - e;
            chi += diff * diff / e;
        }
        r.statistic = chi;
        r.criticalValue = criticalValue(alpha, r.degreesOfFreedom);
        r.pValue = survival(chi, r.degreesOfFreedom);
        r.rejectH0 = chi > r.criticalValue;
        return r;
    }

    // ------------------------------------------------------------------
    //  Distribucion chi-cuadrado (gamma incompleta regularizada)
    // ------------------------------------------------------------------

    /** P(X > x) para chi-cuadrado con df grados de libertad. */
    public static double survival(double x, int df) {
        return gammaQ(df / 2.0, x / 2.0);
    }

    /** Valor critico: x tal que P(X > x) = alpha (biseccion). */
    public static double criticalValue(double alpha, int df) {
        double lo = 0.0, hi = 1.0;
        while (survival(hi, df) > alpha) hi *= 2.0;
        for (int i = 0; i < 200; i++) {
            double mid = 0.5 * (lo + hi);
            if (survival(mid, df) > alpha) lo = mid; else hi = mid;
        }
        return 0.5 * (lo + hi);
    }

    /** ln(Gamma(x)) mediante la aproximacion de Lanczos. */
    private static double logGamma(double x) {
        double[] cof = {76.18009172947146, -86.50532032941677, 24.01409824083091,
                -1.231739572450155, 0.1208650973866179e-2, -0.5395239384953e-5};
        double y = x;
        double tmp = x + 5.5;
        tmp -= (x + 0.5) * Math.log(tmp);
        double ser = 1.000000000190015;
        for (double c : cof) {
            ser += c / ++y;
        }
        return -tmp + Math.log(2.5066282746310005 * ser / x);
    }

    /** Q(a,x) = 1 - P(a,x): gamma incompleta regularizada superior. */
    private static double gammaQ(double a, double x) {
        if (x <= 0) return 1.0;
        return (x < a + 1.0) ? 1.0 - gammaPSeries(a, x) : gammaQContinuedFraction(a, x);
    }

    private static double gammaPSeries(double a, double x) {
        double ap = a, sum = 1.0 / a, del = sum;
        for (int n = 0; n < 1000; n++) {
            ap += 1.0;
            del *= x / ap;
            sum += del;
            if (Math.abs(del) < Math.abs(sum) * 1e-15) break;
        }
        return sum * Math.exp(-x + a * Math.log(x) - logGamma(a));
    }

    private static double gammaQContinuedFraction(double a, double x) {
        final double tiny = 1e-300;
        double b = x + 1.0 - a;
        double c = 1.0 / tiny;
        double d = 1.0 / b;
        double h = d;
        for (int i = 1; i <= 1000; i++) {
            double an = -i * (i - a);
            b += 2.0;
            d = an * d + b;
            if (Math.abs(d) < tiny) d = tiny;
            c = b + an / c;
            if (Math.abs(c) < tiny) c = tiny;
            d = 1.0 / d;
            double del = d * c;
            h *= del;
            if (Math.abs(del - 1.0) < 1e-15) break;
        }
        return Math.exp(-x + a * Math.log(x) - logGamma(a)) * h;
    }
}
