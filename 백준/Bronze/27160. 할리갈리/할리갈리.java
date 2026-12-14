import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        int n = Integer.parseInt(br.readLine());

        Map<String, Integer> sum = new HashMap<>();

        for (int i = 0; i < n; i++) {
            StringTokenizer st = new StringTokenizer(br.readLine());
            String fruit = st.nextToken();
            int cnt = Integer.parseInt(st.nextToken());
            sum.put(fruit, sum.getOrDefault(fruit, 0) + cnt);
        }

        boolean bell = false;
        for (int v : sum.values()) {
            if (v == 5) {
                bell = true;
                break;
            }
        }

        System.out.println(bell ? "YES" : "NO");
    }
}