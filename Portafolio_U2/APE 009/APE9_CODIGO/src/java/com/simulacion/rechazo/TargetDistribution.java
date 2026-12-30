package com.simulacion.rechazo;

public enum TargetDistribution {
    LINEAR(1), QUADRATIC(2);
    private final int power;
    TargetDistribution(int power) { this.power = power; }
    public double threshold(double x) { return Math.pow(x, power); }
    public double density(double x) { return (power + 1) * threshold(x); }
    public double theoreticalEfficiency() { return 1.0 / (power + 1); }
    public String label() { return "f(x)=" + (power + 1) + "x^" + power; }
}
