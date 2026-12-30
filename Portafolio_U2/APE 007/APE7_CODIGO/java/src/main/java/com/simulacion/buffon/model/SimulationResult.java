package com.simulacion.buffon.model;

/** Resultado inmutable de una ejecución de Buffon. */
public class SimulationResult {
    private final long n;
    private final long crossings;
    private final double piEstimate;

    public SimulationResult(long n, long crossings, double piEstimate) {
        this.n = n;
        this.crossings = crossings;
        this.piEstimate = piEstimate;
    }

    public long getN() { return n; }
    public long getCrossings() { return crossings; }
    public double getPiEstimate() { return piEstimate; }
}
