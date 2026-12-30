package com.simulacion.rechazo;
import java.util.Random;

public final class RejectionSampler {
    private final Random random;
    public RejectionSampler(long seed) { random = new Random(seed); }
    public SimulationResult sample(TargetDistribution distribution, int n) {
        if (n <= 0) throw new IllegalArgumentException("N debe ser positivo");
        int accepted = 0;
        for (int i = 0; i < n; i++) {
            double x = random.nextDouble();
            double u = random.nextDouble();
            if (u <= distribution.threshold(x)) accepted++;
        }
        return new SimulationResult(distribution, n, accepted);
    }
}
