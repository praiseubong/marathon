import java.util.Scanner;

public class PracticeMinutes {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Sessions to record:");
        int sessions = Integer.parseInt(input.nextLine().trim());

        if (sessions < 0 || sessions > 5) {
            System.out.println("Check sessions");
        } else {
            int session = 1;
            int totalMinutes = 0;
            while (session <= sessions) {
                System.out.println("Minutes practised:");
                int minutes = Integer.parseInt(input.nextLine().trim());
                if (minutes >= 0 && minutes <= 120) {
                    totalMinutes = totalMinutes + minutes;
                } else {
                    System.out.println("Skipped invalid minutes");
                }
                session = session + 1;
            }
            System.out.println("Total minutes:");
            System.out.println(totalMinutes);
        }
        System.out.println("Practice finished");
    }
}
