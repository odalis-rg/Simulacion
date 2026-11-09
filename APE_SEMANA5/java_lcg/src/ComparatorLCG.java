import java.io.BufferedReader;
import java.io.FileReader;
import java.io.FileWriter;
import java.io.PrintWriter;
import java.util.ArrayList;
import java.util.List;

public class ComparatorLCG {
    private static List<String[]> readCSV(String filename) throws Exception {
        List<String[]> rows = new ArrayList<>();
        try (BufferedReader reader = new BufferedReader(new FileReader(filename))) {
            reader.readLine(); // encabezado
            String line;
            while ((line = reader.readLine()) != null) rows.add(line.split(",", -1));
        }
        return rows;
    }

    public static void main(String[] args) throws Exception {
        List<String[]> python = readCSV("../resultados/python.csv");
        List<String[]> java = readCSV("../resultados/java.csv");

        if (python.size() != java.size()) {
            System.out.println("Las cantidades de datos son diferentes.");
            return;
        }

        boolean equal = true;
        System.out.println("\nCOMPARACION PYTHON VS JAVA (primeras 20)");
        System.out.printf("%-6s %-20s %-20s %-20s %-20s%n",
                "n", "X Python", "X Java", "U Python", "U Java");

        try (PrintWriter writer = new PrintWriter(new FileWriter("../resultados/comparacion.csv"))) {
            writer.println("n,X_python,U_python,X_java,U_java,coincide");
            for (int i = 0; i < python.size(); i++) {
                String[] p = python.get(i);
                String[] j = java.get(i);
                boolean rowEqual = p[1].equals(j[1]);
                if (!rowEqual) equal = false;

                if (i < 20) {
                    System.out.printf("%-6s %-20s %-20s %-20s %-20s%n",
                            p[0], p[1], j[1], p[2], j[2]);
                }
                writer.printf("%s,%s,%s,%s,%s,%s%n",
                        p[0], p[1], p[2], j[1], j[2], rowEqual);
            }
        }

        System.out.println("\n¿Secuencias iguales?: " + equal);
        System.out.println("Archivo generado: ../resultados/comparacion.csv");
    }
}
