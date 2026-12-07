import java.util.Scanner;

public class PracticeLog {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int entries = 0;
        int totalMinutes = 0;
        System.out.println("Minutes (-1 to finish):");
        int minutes = Integer.parseInt(input.nextLine().trim());
        while (minutes != -1) {
            if (minutes >= 0 && minutes <= 120) {
                totalMinutes = totalMinutes + minutes;
                entries = entries + 1;
            } else {
                System.out.println("Check minutes");
            }
            System.out.println("Minutes (-1 to finish):");
            minutes = Integer.parseInt(input.nextLine().trim());
        }
        System.out.println("Accepted entries:");
        System.out.println(entries);
        System.out.println("Total minutes:");
        System.out.println(totalMinutes);
        System.out.println("Log finished");
    }
}
