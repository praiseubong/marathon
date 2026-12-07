public class GateTraceB {
    public static void main(String[] args) {
        int total = 0;

        outer:
        for (int row = 1; row <= 3; row++) {
            for (int seat = 1; seat <= 4; seat++) {
                if (seat == 3) {
                    continue;
                }
                total += seat;
                System.out.println(row + ":" + seat + "=" + total);
                if (total >= 9) {
                    break outer;
                }
            }
        }
        System.out.println("Total=" + total);
    }
}
