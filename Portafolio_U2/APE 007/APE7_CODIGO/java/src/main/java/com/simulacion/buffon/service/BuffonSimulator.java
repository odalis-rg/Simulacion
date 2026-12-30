package com.simulacion.buffon.service;

import com.simulacion.buffon.generator.LinearCongruentialGenerator;
import com.simulacion.buffon.model.SimulationResult;

/** Lógica del experimento de la aguja de Buffon. */
public class BuffonSimulator {
    private static final double NEEDLE_LENGTH = 1.0;
    private static final double LINE_DISTANCE = 2.0;

    private final LinearCongruentialGenerator generator;

    public BuffonSimulator(LinearCongruentialGenerator generator) {
        this.generator = generator;
    }

    /**
     * Genera sin(theta) mediante rechazo en el cuadrante unitario.
     * Cada intento consume exactamente dos estados del LCG.
     */
    private double randomSine() {
        while (true) {
            double u = generator.nextDouble();
            double v = generator.nextDouble();
            double radiusSquared = u * u + v * v;

            if (radiusSquared > 0.0 && radiusSquared <= 1.0) {
                return v / Math.sqrt(radiusSquared);
            }
            // Se rechaza también el origen para evitar división entre cero.
        }
    }

    public SimulationResult run(long n) {
        if (n <= 0) {
            throw new IllegalArgumentException("N debe ser positivo.");
        }

        long crossings = 0;
        double halfLength = NEEDLE_LENGTH / 2.0;

        for (long i = 0; i < n; i++) {
            double x = generator.nextDouble();
            double sine = randomSine();

            if (x <= halfLength * sine) {
                crossings++;
            }
        }

        double estimate = crossings == 0 ? Double.POSITIVE_INFINITY : (double) n / crossings;
        return new SimulationResult(n, crossings, estimate);
    }
}
