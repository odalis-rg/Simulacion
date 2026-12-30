package com.simulacion.validacion;
public class LCGGenerator {
 private long state,a,c,m;
 public LCGGenerator(long seed,long a,long c,long m){if(m<2||m>(1L<<32))throw new IllegalArgumentException("m fuera de rango");this.m=m;this.state=Math.floorMod(seed,m);this.a=Math.floorMod(a,m);this.c=Math.floorMod(c,m);}
 public double[] generate(int n){double[] x=new double[n];for(int i=0;i<n;i++){state=Long.remainderUnsigned(a*state+c,m);x[i]=(double)state/m;}return x;}
}
