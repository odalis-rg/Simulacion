package com.simulacion.lcg;
import java.io.*;
import java.nio.file.*;
public class CsvExporter {
    public void save(Path path,long[] a,long[] b)throws IOException{if(path.getParent()!=null)Files.createDirectories(path.getParent());try(BufferedWriter w=Files.newBufferedWriter(path)){w.write("index,base,alternate\n");for(int i=0;i<a.length;i++)w.write((i+1)+","+a[i]+","+b[i]+"\n");}}
}
