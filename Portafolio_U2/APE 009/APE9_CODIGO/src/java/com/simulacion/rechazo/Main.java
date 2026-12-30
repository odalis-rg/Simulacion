package com.simulacion.rechazo;
import java.nio.file.*;
import java.util.*;

public final class Main {
    public static void main(String[] args) throws Exception {
        long seed = 12345;
        List<Integer> sizes = new ArrayList<>();
        Path output = Paths.get("output", "java");
        for (int i=0; i<args.length; i++) {
            switch(args[i]) {
                case "--seed": seed = Long.parseLong(args[++i]); break;
                case "--sizes":
                    while (i+1<args.length && !args[i+1].startsWith("--")) sizes.add(Integer.parseInt(args[++i]));
                    if (sizes.isEmpty()) throw new IllegalArgumentException("Faltan tamaños");
                    break;
                case "--output": output = Paths.get(args[++i]); break;
                default: throw new IllegalArgumentException("Opción desconocida: " + args[i]);
            }
        }
        if (sizes.isEmpty()) sizes.addAll(Arrays.asList(1000,5000,10000));
        RejectionSampler sampler = new RejectionSampler(seed);
        List<SimulationResult> results = new ArrayList<>();
        for (TargetDistribution d : TargetDistribution.values())
            for (int n : sizes) results.add(sampler.sample(d,n));
        EfficiencyReport.print(results);
        Files.createDirectories(output);
        List<String> lines = new ArrayList<>();
        lines.add(EfficiencyReport.csvHeader());
        for (SimulationResult r : results) lines.add(EfficiencyReport.csvRow(r));
        Files.write(output.resolve("eficiencia.csv"), lines);
    }
}
