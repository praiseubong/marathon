public class GateTraceA {
    public static void main(String[] args) {
        int total = 0;

        outer:
        for (int row = 1; row <= 3; row++) {
            for (int seat = 1; seat <= 3; seat++) {
                if (seat == 2) {
                    continue;
                }
                total += row;
                System.out.println(row + ":" + seat + "=" + total);
                if (total >= 5) {
                    break outer;
                }
            }
        }
        System.out.println("Total=" + total);
    }
}
