package com.simulacion.buffon.chart;

import com.simulacion.buffon.model.SimulationResult;

import javax.imageio.ImageIO;
import java.awt.BasicStroke;
import java.awt.Color;
import java.awt.Font;
import java.awt.FontMetrics;
import java.awt.Graphics2D;
import java.awt.RenderingHints;
import java.awt.geom.AffineTransform;
import java.awt.image.BufferedImage;
import java.io.File;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

/**
 * Genera las gráficas del experimento como imágenes PNG usando solo la
 * biblioteca estándar de Java (java.awt), sin dependencias externas.
 */
public class ChartGenerator {
    // Carpeta java/graficas (Maven ejecuta desde java/).
    public static final Path OUTPUT_DIR = Paths.get("graficas");

    private static final int WIDTH = 1000;
    private static final int HEIGHT = 650;
    private static final int LEFT = 110;
    private static final int RIGHT = 50;
    private static final int TOP = 70;
    private static final int BOTTOM = 90;

    private final List<SimulationResult> results;
    private final List<Double> errors;
    private final List<Double> timesMs;

    public ChartGenerator(List<SimulationResult> results, List<Double> errors, List<Double> timesMs) {
        this.results = results;
        this.errors = errors;
        this.timesMs = timesMs;
    }

    /** Genera las tres gráficas y devuelve las rutas de los archivos. */
    public List<Path> generateAll() throws IOException {
        System.setProperty("java.awt.headless", "true");
        Files.createDirectories(OUTPUT_DIR);

        double[] n = new double[results.size()];
        double[] estimates = new double[results.size()];
        for (int i = 0; i < results.size(); i++) {
            n[i] = results.get(i).getN();
            estimates[i] = results.get(i).getPiEstimate();
        }

        List<Path> files = new ArrayList<>();
        files.add(draw("Convergencia de la estimación de π (Java)", "π estimado",
                n, estimates, false, Math.PI, "π real = " + String.format(Locale.US, "%.6f", Math.PI),
                new Color(31, 119, 180), "%.5f", "pi_estimado.png"));
        files.add(draw("Error absoluto frente a N (Java)", "Error absoluto |π − π estimado|",
                n, toArray(errors), true, null, null,
                new Color(44, 160, 44), "%.5f", "error_absoluto.png"));
        files.add(draw("Tiempo de ejecución frente a N (Java)", "Tiempo (ms)",
                n, toArray(timesMs), true, null, null,
                new Color(255, 127, 14), "%.2f ms", "tiempo_ejecucion.png"));
        return files;
    }

    private static double[] toArray(List<Double> list) {
        double[] array = new double[list.size()];
        for (int i = 0; i < array.length; i++) {
            array[i] = list.get(i);
        }
        return array;
    }

    private Path draw(String title, String yLabel, double[] xs, double[] ys, boolean logY,
                      Double reference, String referenceLabel, Color color,
                      String valueFormat, String fileName) throws IOException {
        BufferedImage image = new BufferedImage(WIDTH, HEIGHT, BufferedImage.TYPE_INT_RGB);
        Graphics2D g = image.createGraphics();
        g.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
        g.setRenderingHint(RenderingHints.KEY_TEXT_ANTIALIASING, RenderingHints.VALUE_TEXT_ANTIALIAS_ON);
        g.setColor(Color.WHITE);
        g.fillRect(0, 0, WIDTH, HEIGHT);

        int plotW = WIDTH - LEFT - RIGHT;
        int plotH = HEIGHT - TOP - BOTTOM;

        // Rango del eje X (logarítmico en potencias de 10).
        // Se deja un margen de 0.3 décadas para que los puntos extremos no toquen el borde.
        double xMin = Math.log10(xs[0]) - 0.3;
        double xMax = Math.log10(xs[xs.length - 1]) + 0.3;

        // Rango del eje Y.
        double min = Double.MAX_VALUE;
        double max = -Double.MAX_VALUE;
        for (double y : ys) {
            min = Math.min(min, y);
            max = Math.max(max, y);
        }
        if (reference != null) {
            min = Math.min(min, reference);
            max = Math.max(max, reference);
        }
        double yMin;
        double yMax;
        List<Double> yTicks = new ArrayList<>();
        if (logY) {
            yMin = Math.floor(Math.log10(min));
            yMax = Math.ceil(Math.log10(max));
            if (yMax == yMin) {
                yMax += 1;
            }
            for (double e = yMin; e <= yMax; e++) {
                yTicks.add(e);
            }
        } else {
            double pad = (max - min) * 0.12;
            double step = niceStep((max - min + 2 * pad) / 6.0);
            yMin = Math.floor((min - pad) / step) * step;
            yMax = Math.ceil((max + pad) / step) * step;
            for (double v = yMin; v <= yMax + step / 2; v += step) {
                yTicks.add(v);
            }
        }

        // Cuadrícula y ejes.
        Font base = new Font(Font.SANS_SERIF, Font.PLAIN, 14);
        g.setFont(base);
        FontMetrics fm = g.getFontMetrics();
        g.setStroke(new BasicStroke(1f, BasicStroke.CAP_BUTT, BasicStroke.JOIN_MITER, 10f,
                new float[]{4f, 4f}, 0f));
        for (double tick : yTicks) {
            int py = mapY(tick, yMin, yMax, plotH);
            g.setColor(new Color(220, 220, 220));
            g.drawLine(LEFT, py, LEFT + plotW, py);
            g.setColor(Color.DARK_GRAY);
            String label = logY ? "10^" + (int) tick : String.format(Locale.US, "%.3f", tick);
            g.drawString(label, LEFT - 10 - fm.stringWidth(label), py + fm.getAscent() / 2 - 2);
        }
        for (double x : xs) {
            int px = mapX(Math.log10(x), xMin, xMax, plotW);
            g.setColor(new Color(220, 220, 220));
            g.drawLine(px, TOP, px, TOP + plotH);
            g.setColor(Color.DARK_GRAY);
            String label = String.format(Locale.US, "%,d", (long) x).replace(',', ' ');
            g.drawString(label, px - fm.stringWidth(label) / 2, TOP + plotH + 22);
        }
        g.setStroke(new BasicStroke(1.5f));
        g.setColor(Color.BLACK);
        g.drawRect(LEFT, TOP, plotW, plotH);

        // Línea de referencia (π real).
        if (reference != null) {
            int py = mapY(reference, yMin, yMax, plotH);
            g.setColor(new Color(214, 39, 40));
            g.setStroke(new BasicStroke(2f, BasicStroke.CAP_BUTT, BasicStroke.JOIN_MITER, 10f,
                    new float[]{8f, 6f}, 0f));
            g.drawLine(LEFT, py, LEFT + plotW, py);
            g.drawString(referenceLabel, LEFT + 10, py - 8);
        }

        // Serie de datos.
        int[] px = new int[xs.length];
        int[] py = new int[xs.length];
        for (int i = 0; i < xs.length; i++) {
            px[i] = mapX(Math.log10(xs[i]), xMin, xMax, plotW);
            double yv = logY ? Math.log10(ys[i]) : ys[i];
            py[i] = mapY(yv, yMin, yMax, plotH);
        }
        g.setColor(color);
        g.setStroke(new BasicStroke(2.5f));
        for (int i = 0; i < xs.length - 1; i++) {
            g.drawLine(px[i], py[i], px[i + 1], py[i + 1]);
        }
        Font small = new Font(Font.SANS_SERIF, Font.PLAIN, 12);
        for (int i = 0; i < xs.length; i++) {
            g.setColor(color);
            g.fillOval(px[i] - 6, py[i] - 6, 12, 12);
            g.setColor(Color.BLACK);
            g.setFont(small);
            String value = String.format(Locale.US, valueFormat, ys[i]);
            g.drawString(value, px[i] - g.getFontMetrics().stringWidth(value) / 2, py[i] - 14);
        }

        // Títulos y etiquetas.
        g.setColor(Color.BLACK);
        g.setFont(new Font(Font.SANS_SERIF, Font.BOLD, 20));
        String t = title;
        g.drawString(t, (WIDTH - g.getFontMetrics().stringWidth(t)) / 2, 38);

        g.setFont(new Font(Font.SANS_SERIF, Font.PLAIN, 15));
        String xl = "Tamaño de muestra N (escala logarítmica)";
        g.drawString(xl, LEFT + (plotW - g.getFontMetrics().stringWidth(xl)) / 2, HEIGHT - 25);

        AffineTransform old = g.getTransform();
        g.rotate(-Math.PI / 2);
        g.drawString(yLabel, -(TOP + (plotH + g.getFontMetrics().stringWidth(yLabel)) / 2), 30);
        g.setTransform(old);

        g.dispose();
        Path out = OUTPUT_DIR.resolve(fileName);
        ImageIO.write(image, "png", new File(out.toString()));
        return out;
    }

    private static int mapX(double v, double min, double max, int plotW) {
        return LEFT + (int) Math.round((v - min) / (max - min) * plotW);
    }

    private static int mapY(double v, double min, double max, int plotH) {
        return TOP + plotH - (int) Math.round((v - min) / (max - min) * plotH);
    }

    private static double niceStep(double raw) {
        double exp = Math.pow(10, Math.floor(Math.log10(raw)));
        double f = raw / exp;
        double nice = f < 1.5 ? 1 : f < 3 ? 2 : f < 7 ? 5 : 10;
        return nice * exp;
    }
}
