package com.simulacion.lcg;
public class SequenceComparator {
    public void print(long[] a,long[] b){System.out.println("Primeras 20 observaciones (base, alternativa):");for(int i=0;i<Math.min(20,Math.min(a.length,b.length));i++)System.out.printf("%d %d %d%n",i+1,a[i],b[i]);}
}
