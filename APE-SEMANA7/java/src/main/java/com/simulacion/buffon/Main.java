package com.simulacion.buffon;

import com.simulacion.buffon.chart.ChartGenerator;
import com.simulacion.buffon.generator.LinearCongruentialGenerator;
import com.simulacion.buffon.model.SimulationResult;
import com.simulacion.buffon.service.BuffonSimulator;

import java.io.IOException;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;

/** Ejecuta las simulaciones y presenta la tabla comparativa. */
public class Main {
    private static final long[] SAMPLE_SIZES = {1_000L, 10_000L, 100_000L, 1_000_000L};

    public static void main(String[] args) throws IOException {
        System.out.println("EXPERIMENTO DE LA AGUJA DE BUFFON");
        System.out.println("L = 1, D = 2 | Semilla = " + LinearCongruentialGenerator.DEFAULT_SEED);
        System.out.printf("π de referencia = %.12f%n", Math.PI);
        System.out.println("-----------------------------------------------------------------------------------");
        System.out.printf("%12s %12s %18s %18s %14s%n",
                "N", "Cruces", "π estimado", "Error absoluto", "Tiempo (ms)");
        System.out.println("-----------------------------------------------------------------------------------");

        List<SimulationResult> results = new ArrayList<>();
        List<Double> errors = new ArrayList<>();
        List<Double> times = new ArrayList<>();

        for (long n : SAMPLE_SIZES) {
            // Misma semilla para cada N: las muestras quedan anidadas.
            LinearCongruentialGenerator generator = new LinearCongruentialGenerator();
            BuffonSimulator simulator = new BuffonSimulator(generator);

            long start = System.nanoTime();
            SimulationResult result = simulator.run(n);
            double elapsedMs = (System.nanoTime() - start) / 1_000_000.0;
            double error = Math.abs(Math.PI - result.getPiEstimate());
            results.add(result);
            errors.add(error);
            times.add(elapsedMs);

            System.out.printf("%12d %12d %18.10f %18.10f %14.3f%n",
                    result.getN(), result.getCrossings(), result.getPiEstimate(), error, elapsedMs);
        }

        System.out.println("-----------------------------------------------------------------------------------");
        System.out.println("Nota: cada tamaño comienza desde la misma semilla para facilitar la comparación.");

        System.out.println("\nGENERANDO GRÁFICAS");
        for (Path path : new ChartGenerator(results, errors, times).generateAll()) {
            System.out.println("Gráfica guardada en: " + path.toAbsolutePath());
        }
    }
}
