import java.io.File;
import java.io.FileWriter;
import java.io.PrintWriter;
import java.util.List;
import java.util.Locale;

public class Main {
    private static final int N = 10000;

    private static void saveCSV(String filename, List<double[]> values) throws Exception {
        File file = new File(filename);
        File parent = file.getParentFile();
        if (parent != null) parent.mkdirs();

        try (PrintWriter writer = new PrintWriter(new FileWriter(file))) {
            writer.println("n,X(n),U(n)");
            for (int i = 0; i < values.size(); i++) {
                double[] row = values.get(i);
                writer.printf(Locale.US, "%d,%.0f,%.12f%n", i + 1, row[0], row[1]);
            }
        }
    }

    private static void showTable(List<double[]> values, String title) {
        System.out.println("\n" + title);
        System.out.printf("%-6s %-20s %-20s%n", "n", "X(n)", "U(n)");
        for (int i = 0; i < Math.min(20, values.size()); i++) {
            double[] row = values.get(i);
            System.out.printf(Locale.US, "%-6d %-20.0f %-20.12f%n", i + 1, row[0], row[1]);
        }
    }

    public static void main(String[] args) throws Exception {
        LCGGenerator generator = new LCGGenerator(12345L);
        List<double[]> values = generator.generate(N);
        showTable(values, "SECUENCIA PRINCIPAL (semilla 12345)");
        saveCSV("../resultados/java.csv", values);
        System.out.println("\nPeriodo teorico: " + generator.theoreticalPeriod());
        System.out.println("Valores generados: " + values.size());

        LCGGenerator generator2 = new LCGGenerator(9999L);
        List<double[]> values2 = generator2.generate(N);
        showTable(values2, "SECUENCIA ADICIONAL (semilla 9999)");
        saveCSV("../resultados/java_seed9999.csv", values2);
        System.out.println("\nSecuencias iguales: " + sameSequence(values, values2));
    }

    private static boolean sameSequence(List<double[]> first, List<double[]> second) {
        if (first.size() != second.size()) return false;
        for (int i = 0; i < first.size(); i++) {
            if (first.get(i)[0] != second.get(i)[0]) return false;
        }
        return true;
    }
}
