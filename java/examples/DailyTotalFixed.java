public class DailyTotalFixed {
    public static void main(String[] args) {
        int days = 3;
        int minutesPerDay = 10;
        int total = 0;
        for (int day = 1; day <= days; day = day + 1) {
            // Preserve the total from earlier days.
            total = total + minutesPerDay;
        }
        System.out.println("Total minutes: " + total);
    }
}
