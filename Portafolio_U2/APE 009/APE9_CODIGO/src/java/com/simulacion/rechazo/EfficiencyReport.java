package com.simulacion.rechazo;
import java.util.List;
import java.util.Locale;

public final class EfficiencyReport {
    public static String csvHeader() {
        return "distribution,N,accepted,rejected,experimental_pct,theoretical_pct,difference_pp";
    }
    public static String csvRow(SimulationResult r) {
        double t = r.distribution.theoreticalEfficiency();
        return String.format(Locale.ROOT, "%s,%d,%d,%d,%.8f,%.8f,%.8f", r.distribution.label(), r.candidates, r.accepted, r.rejected(), 100*r.efficiency(), 100*t, 100*(r.efficiency()-t));
    }
    public static void print(List<SimulationResult> results) {
        System.out.printf("%-18s %7s %10s %11s %9s %9s%n", "Distribución", "N", "Aceptados", "Rechazados", "Exp. %", "Teo. %");
        for (SimulationResult r : results) {
            System.out.printf(Locale.ROOT, "%-18s %7d %10d %11d %9.2f %9.2f%n", r.distribution.label(), r.candidates, r.accepted, r.rejected(), 100*r.efficiency(), 100*r.distribution.theoreticalEfficiency());
        }
    }
}
