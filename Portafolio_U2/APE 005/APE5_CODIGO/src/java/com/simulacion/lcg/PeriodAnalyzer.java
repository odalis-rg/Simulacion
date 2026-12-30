package com.simulacion.lcg;
public class PeriodAnalyzer {
    public Long observed(long seed,int limit){long initial=Math.floorMod(seed,LCGGenerator.M), state=initial;for(int i=1;i<=limit;i++){state=LCGGenerator.next(state);if(state==initial)return (long)i;}return null;}
    public void report(long seed,long[] values,int limit){double mean=0,variance=0;long min=values[0],max=values[0];for(long v:values){mean+=v;min=Math.min(min,v);max=Math.max(max,v);}mean/=values.length;for(long v:values)variance+=(v-mean)*(v-mean);variance/=values.length;Long period=observed(seed,limit);System.out.printf("Semilla %d: count=%d min=%d max=%d mean=%.6f variance=%.6f%n",seed,values.length,min,max,mean,variance);System.out.println("Período observado: "+(period==null?"no retorna en "+limit+" pasos":period));}
    public long theoretical(){return LCGGenerator.M;}
}
