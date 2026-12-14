import java.util.*;
import java.io.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        int n = Integer.parseInt(br.readLine());
        long fac = 1;
        for  (int i = 1; i < n + 1; i++) {
            fac *= i;
        }

        System.out.println(fac);
    }
}