package com.simulacion.rechazo;

public final class SimulationResult {
    public final TargetDistribution distribution;
    public final int candidates, accepted;
    public SimulationResult(TargetDistribution distribution, int candidates, int accepted) {
        this.distribution = distribution;
        this.candidates = candidates;
        this.accepted = accepted;
    }
    public int rejected() { return candidates - accepted; }
    public double efficiency() { return (double) accepted / candidates; }
}
