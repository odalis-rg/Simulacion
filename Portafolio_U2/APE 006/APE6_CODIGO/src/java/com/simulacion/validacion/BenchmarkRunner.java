package com.simulacion.validacion;
import java.nio.file.*;
import java.util.*;
public class BenchmarkRunner {
 public static void run(long seed,long a,long c,long m,String output)throws Exception{StringBuilder csv=new StringBuilder("n,seed,a,c,m,chi2,chi_p,chi_reject,ks_d,ks_p,ks_reject,generation_seconds\n");for(int n:new int[]{1000,10000,100000,1000000}){long t=System.nanoTime();double[] x=new LCGGenerator(seed,a,c,m).generate(n);double sec=(System.nanoTime()-t)/1e9;var ch=new ChiSquareTest().run(x);var ks=new KolmogorovSmirnovTest().run(x);String row=String.format(Locale.ROOT,"%d,%d,%d,%d,%d,%.17g,%.17g,%b,%.17g,%.17g,%b,%.9f%n",n,seed,a,c,m,ch.statistic(),ch.p(),ch.reject(),ks.d(),ks.p(),ks.reject(),sec);System.out.print(row);csv.append(row);}Path p=Path.of(output,"java_benchmark.csv");Files.createDirectories(p.getParent());Files.writeString(p,csv);}
}
