package ui;

import model.LCGGenerator;
import statistics.ChiSquareTest;
import statistics.KolmogorovSmirnovTest;

import java.util.Scanner;

/** Menu interactivo por consola (solo ASCII, compatible con cualquier terminal). */
public class ConsoleMenu {

    private static final int[] SIZES = {1_000, 10_000, 100_000, 1_000_000};
    private static final double ALPHA = 0.05;
    private static final int INTERVALS = 10;

    private final Scanner in = new Scanner(System.in);
    private LCGGenerator generator = new LCGGenerator();

    public void start() {
        boolean running = true;
        while (running) {
            printMenu();
            String opt = prompt("Opcion: ");
            if (opt == null) break; // fin de entrada
            switch (opt.trim()) {
                case "1": configureGenerator(); break;
                case "2": runChi(askSize()); break;
                case "3": runKs(askSize()); break;
                case "4": { int n = askSize(); runChi(n); runKs(n); break; }
                case "5": summaryAllSizes(); break;
                case "6": showSample(); break;
                case "0": running = false; break;
                default: System.out.println("\n[!] Opcion invalida.");
            }
        }
        System.out.println("\nHasta luego.");
    }

    private void printMenu() {
        System.out.println();
        System.out.println("==============================================================");
        System.out.println("  PRACTICA 6 - VALIDACION ESTADISTICA DE NUMEROS PSEUDOALEATORIOS");
        System.out.println("  Chi-cuadrado y Kolmogorov-Smirnov (Java)");
        System.out.println("==============================================================");
        System.out.println("  Generador actual: " + generator);
        System.out.println("--------------------------------------------------------------");
        System.out.println("  1) Configurar parametros del LCG (a, c, m, semilla)");
        System.out.println("  2) Prueba Chi-cuadrado");
        System.out.println("  3) Prueba Kolmogorov-Smirnov");
        System.out.println("  4) Ejecutar ambas pruebas");
        System.out.println("  5) Resumen para N = 1000, 10000, 100000, 1000000");
        System.out.println("  6) Mostrar los primeros 10 numeros generados");
        System.out.println("  0) Salir");
        System.out.println("--------------------------------------------------------------");
    }

    private String prompt(String msg) {
        System.out.print(msg);
        System.out.flush();
        return in.hasNextLine() ? in.nextLine() : null;
    }

    private int askSize() {
        System.out.println("\nTamano de muestra N:");
        for (int i = 0; i < SIZES.length; i++) {
            System.out.printf("  %d) %,d%n", i + 1, SIZES[i]);
        }
        System.out.println("  5) Otro valor");
        String s = prompt("Elija: ");
        if (s == null) return SIZES[0];
        switch (s.trim()) {
            case "1": return SIZES[0];
            case "2": return SIZES[1];
            case "3": return SIZES[2];
            case "4": return SIZES[3];
            case "5": {
                String v = prompt("N (entero >= 10): ");
                try {
                    int n = Integer.parseInt(v.trim());
                    if (n >= 10) return n;
                } catch (Exception ignored) { }
                System.out.println("[!] Valor invalido, se usa N = 1000.");
                return SIZES[0];
            }
            default:
                System.out.println("[!] Opcion invalida, se usa N = 1000.");
                return SIZES[0];
        }
    }

    private void configureGenerator() {
        System.out.println("\nDeje vacio para usar el valor por defecto.");
        try {
            long a = readLong("a", LCGGenerator.DEFAULT_A);
            long c = readLong("c", LCGGenerator.DEFAULT_C);
            long m = readLong("m", LCGGenerator.DEFAULT_M);
            long seed = readLong("semilla", LCGGenerator.DEFAULT_SEED);
            generator = new LCGGenerator(a, c, m, seed);
            System.out.println("[OK] " + generator);
        } catch (IllegalArgumentException ex) {
            System.out.println("[!] Parametros invalidos: " + ex.getMessage());
        }
    }

    private long readLong(String name, long def) {
        String s = prompt("  " + name + " [" + def + "]: ");
        if (s == null || s.trim().isEmpty()) return def;
        try {
            return Long.parseLong(s.trim());
        } catch (NumberFormatException e) {
            throw new IllegalArgumentException(name + " no es un entero valido");
        }
    }

    private void runChi(int n) {
        long t0 = System.nanoTime();
        double[] data = generator.generate(n);
        ChiSquareTest.Result r = new ChiSquareTest(INTERVALS, ALPHA).run(data);
        double ms = (System.nanoTime() - t0) / 1e6;
        printChi(r, ms);
    }

    private void runKs(int n) {
        long t0 = System.nanoTime();
        double[] data = generator.generate(n);
        KolmogorovSmirnovTest.Result r = new KolmogorovSmirnovTest(ALPHA).run(data);
        double ms = (System.nanoTime() - t0) / 1e6;
        printKs(r, ms);
    }

    private void printChi(ChiSquareTest.Result r, double ms) {
        System.out.println();
        System.out.println("---------------- PRUEBA CHI-CUADRADO ----------------");
        System.out.printf("N = %,d | intervalos = %d | gl = %d | alpha = %.2f%n",
                r.n, r.k, r.degreesOfFreedom, r.alpha);
        System.out.println("-----------------------------------------------------");
        System.out.printf("%-4s %-16s %12s %12s %12s%n", "#", "Intervalo", "Observada", "Esperada", "(O-E)^2/E");
        for (int i = 0; i < r.k; i++) {
            double lo = (double) i / r.k, hi = (double) (i + 1) / r.k;
            double term = Math.pow(r.observed[i] - r.expected[i], 2) / r.expected[i];
            System.out.printf("%-4d [%.2f, %.2f%s %12d %12.2f %12.4f%n",
                    i + 1, lo, hi, (i == r.k - 1 ? "]" : ")"), r.observed[i], r.expected[i], term);
        }
        System.out.println("-----------------------------------------------------");
        System.out.printf("Estadistico chi2   : %.6f%n", r.statistic);
        System.out.printf("Valor critico      : %.4f  (chi2 %.2f, gl=%d)%n", r.criticalValue, 1 - r.alpha, r.degreesOfFreedom);
        System.out.printf("p-valor            : %.6f%n", r.pValue);
        System.out.printf("Tiempo (gen+prueba): %.3f ms%n", ms);
        System.out.println(r.rejectH0
                ? "DECISION: Se RECHAZA H0 (los datos NO se ajustan a U(0,1))."
                : "DECISION: NO se rechaza H0 (los datos son compatibles con U(0,1)).");
    }

    private void printKs(KolmogorovSmirnovTest.Result r, double ms) {
        System.out.println();
        System.out.println("------------- PRUEBA KOLMOGOROV-SMIRNOV -------------");
        System.out.printf("N = %,d | alpha = %.2f%n", r.n, r.alpha);
        System.out.println("-----------------------------------------------------");
        System.out.printf("D+                 : %.8f%n", r.dPlus);
        System.out.printf("D-                 : %.8f%n", r.dMinus);
        System.out.printf("D = max(D+, D-)    : %.8f  (en x = %.6f)%n", r.dStatistic, r.xAtMax);
        System.out.printf("Valor critico D_a  : %.8f%n", r.criticalValue);
        System.out.printf("p-valor asintotico : %.6f%n", r.pValue);
        System.out.printf("Tiempo (gen+prueba): %.3f ms%n", ms);
        System.out.println(r.rejectH0
                ? "DECISION: Se RECHAZA H0 (los datos NO se ajustan a U(0,1))."
                : "DECISION: NO se rechaza H0 (los datos son compatibles con U(0,1)).");
    }

    private void summaryAllSizes() {
        System.out.println();
        System.out.println("RESUMEN  (" + generator + ", alpha = " + ALPHA + ")");
        String sep = "+-----------+----------+----------+---------+---------+----------+---------+------------+";
        System.out.println(sep);
        System.out.printf("| %9s | %8s | %8s | %7s | %7s | %8s | %7s | %10s |%n",
                "N", "chi2", "crit", "p(chi2)", "H0 chi", "D (KS)", "H0 KS", "tiempo ms");
        System.out.println(sep);
        for (int n : SIZES) {
            long t0 = System.nanoTime();
            double[] data = generator.generate(n);
            ChiSquareTest.Result c = new ChiSquareTest(INTERVALS, ALPHA).run(data);
            KolmogorovSmirnovTest.Result k = new KolmogorovSmirnovTest(ALPHA).run(data);
            double ms = (System.nanoTime() - t0) / 1e6;
            System.out.printf("| %,9d | %8.3f | %8.3f | %7.4f | %7s | %8.6f | %7s | %10.2f |%n",
                    n, c.statistic, c.criticalValue, c.pValue, c.rejectH0 ? "RECHAZA" : "ACEPTA",
                    k.dStatistic, k.rejectH0 ? "RECHAZA" : "ACEPTA", ms);
        }
        System.out.println(sep);
    }

    private void showSample() {
        double[] u = generator.generate(10);
        System.out.println();
        for (int i = 0; i < u.length; i++) {
            System.out.printf("U[%d] = %.10f%n", i + 1, u[i]);
        }
    }
}
