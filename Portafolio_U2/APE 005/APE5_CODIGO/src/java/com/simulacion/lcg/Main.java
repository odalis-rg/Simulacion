package com.simulacion.lcg;
import java.nio.file.Path;
public class Main {
    public static void main(String[] args)throws Exception{
        long seed=12345,alternate=54321;int count=10000,limit=10000;Path output=Path.of("out/java.csv");
        try{for(int i=0;i<args.length;i++){switch(args[i]){case "--seed":seed=Long.parseLong(args[++i]);break;case "--alternate-seed":alternate=Long.parseLong(args[++i]);break;case "--count":count=Integer.parseInt(args[++i]);break;case "--period-limit":limit=Integer.parseInt(args[++i]);break;case "--output":output=Path.of(args[++i]);break;default:throw new IllegalArgumentException(args[i]);}}}catch(RuntimeException e){System.err.println("Argumentos inválidos: "+e.getMessage());System.exit(1);}
        if(count<20||limit<1){System.err.println("count debe ser al menos 20 y period-limit positivo");System.exit(1);}
        long[] a=new LCGGenerator(seed).generate(count),b=new LCGGenerator(alternate).generate(count);
        new SequenceComparator().print(a,b);PeriodAnalyzer analyzer=new PeriodAnalyzer();analyzer.report(seed,a,limit);analyzer.report(alternate,b,limit);System.out.println("Período teórico: "+analyzer.theoretical());new CsvExporter().save(output,a,b);
    }
}
