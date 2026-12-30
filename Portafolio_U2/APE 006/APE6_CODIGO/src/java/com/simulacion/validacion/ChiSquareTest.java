package com.simulacion.validacion;
public class ChiSquareTest {
 public record Result(int[] observed,double expected,double statistic,double p,boolean reject){}
 public Result run(double[] x){int[] o=new int[10];for(double v:x)o[(int)(v*10)]++;double e=x.length/10.0,s=0;for(int v:o)s+=(v-e)*(v-e)/e;double z=s/2, q=1-erf(Math.sqrt(z)); double[] shapes={0.5,1.5,2.5,3.5}; double gamma=Math.sqrt(Math.PI); for(double shape:shapes){q+=Math.exp(-z)*Math.pow(z,shape)/gamma;gamma*=shape;}double p=Math.min(1,Math.max(0,q));return new Result(o,e,s,Math.min(1,Math.max(0,p)),p<.05);}
 private double erf(double x){double t=1/(1+0.3275911*x);return 1-(((((1.061405429*t-1.453152027)*t)+1.421413741)*t-0.284496736)*t+0.254829592)*t*Math.exp(-x*x);}
}
