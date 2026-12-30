package com.simulacion.validacion;
import java.util.Arrays;
public class KolmogorovSmirnovTest {
 public record Result(double d,double p,boolean reject){}
 public Result run(double[] values){double[] x=values.clone();Arrays.sort(x);int n=x.length;double d=0;for(int i=0;i<n;i++)d=Math.max(d,Math.max((i+1.0)/n-x[i],x[i]-i/(double)n));double z=(Math.sqrt(n)+.12+.11/Math.sqrt(n))*d,p=0;for(int k=1;k<=100;k++){double t=2*Math.exp(-2.0*k*k*z*z);p+=(k%2==1?t:-t);if(t<1e-15)break;}p=Math.max(0,Math.min(1,p));return new Result(d,p,p<.05);}
}
