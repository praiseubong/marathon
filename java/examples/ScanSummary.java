import java.util.Locale;
import java.util.Scanner;

public class ScanSummary {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Records (1-5):");
        int records = Integer.parseInt(input.nextLine().trim());
        if (records < 1 || records > 5) {
            System.out.println("Records must be 1 to 5");
            return;
        }
        int total = 0;
        int matching = 0;
        for (int record = 1; record <= records; record++) {
            System.out.println("Points (0-1000):");
            int points = Integer.parseInt(input.nextLine().trim());
            if (points < 0 || points > 1000) {
                System.out.println("Points must be 0 to 1000");
                return;
            }
            total += points;
            if (points >= 500) {
                matching++;
            }
        }
        double average = (double) total / records;
        System.out.println("Total: " + total);
        System.out.println("At least 500: " + matching);
        System.out.printf(Locale.ROOT, "Average: %.2f%n", average);
    }
}
