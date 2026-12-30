package com.simulacion.lcg;
public class LCGGenerator {
    public static final long A=1664525L, C=1013904223L, M=1L<<32;
    private long state;
    public LCGGenerator(long seed){state=Math.floorMod(seed,M);}
    public static long next(long state){return (A*state+C)%M;}
    public long[] generate(int count){long[] values=new long[count]; for(int i=0;i<count;i++){state=next(state);values[i]=state;} return values;}
}
