public class BreakTargets {
    public static void main(String[] args) {
        search:
        for (int row = 1; row <= 2; row++) {
            for (int seat = 1; seat <= 3; seat++) {
                switch (seat) {
                    case 1:
                        System.out.println("Switch at " + row + "," + seat);
                        break; // Leaves this switch only.
                    case 2:
                        System.out.println("Search stops at " + row + "," + seat);
                        break search; // Leaves the labelled outer loop.
                    default:
                        System.out.println("Other seat");
                        break;
                }
                System.out.println("After switch");
            }
            System.out.println("After row");
        }
        System.out.println("After search");
    }
}
