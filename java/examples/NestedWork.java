public class NestedWork {
    public static void main(String[] args) {
        int limit = 3;
        int visits = 0;
        int tests = 0;
        int row = 1;
        tests++;
        while (row <= limit) {
            int seat = 1;
            tests++;
            while (seat <= limit) {
                visits++;
                seat++;
                tests++;
            }
            row++;
            tests++;
        }
        System.out.println("Body visits: " + visits);
        System.out.println("Condition tests: " + tests);
    }
}
