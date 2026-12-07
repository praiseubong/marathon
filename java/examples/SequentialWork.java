public class SequentialWork {
    public static void main(String[] args) {
        int limit = 3;
        int visits = 0;
        int tests = 0;
        int item = 1;
        tests++;
        while (item <= limit) {
            visits++;
            item++;
            tests++;
        }
        item = 1;
        tests++;
        while (item <= limit) {
            visits++;
            item++;
            tests++;
        }
        System.out.println("Body visits: " + visits);
        System.out.println("Condition tests: " + tests);
    }
}
