// Deliberately faulty investigation starter for Unit 15.
public class WeekTotals {
    public static void main(String[] args) {
        int weeks = 2;
        int sessionsPerWeek = 3;
        int minutesPerSession = 5;
        int totalMinutes = 0;
        int weekMinutes = 0;
        for (int week = 1; week <= weeks; week = week + 1) {
            for (int session = 1; session <= sessionsPerWeek; session = session + 1) {
                weekMinutes = weekMinutes + minutesPerSession;
                totalMinutes = totalMinutes + minutesPerSession;
            }
            System.out.println("Week " + week + " minutes: " + weekMinutes);
        }
        System.out.println("Total minutes: " + totalMinutes);
        System.out.println("Plan finished");
    }
}
