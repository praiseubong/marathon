import java.util.Locale;
import java.util.Scanner;

public class ParcelAudit {
    static final int MAX_RECORDS = 5;
    static final int MAX_VALUE = 80;

    static boolean validValue(int value) {
        return value >= 0 && value <= MAX_VALUE;
    }

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Sender:");
        String name = input.nextLine();
        System.out.println("Records:");
        int records = Integer.parseInt(input.nextLine().trim());

        if (records < 0 || records > MAX_RECORDS) {
            System.out.println("Check records");
            System.out.println("Report finished");
            return;
        }

        int total = 0;
        int matches = 0;
        int peak = 0;

        for (int record = 0; record < records; record++) {
            System.out.println("Weight:");
            int value = Integer.parseInt(input.nextLine().trim());

            while (!validValue(value)) {
                System.out.println("Check weight");
                System.out.println("Weight:");
                value = Integer.parseInt(input.nextLine().trim());
            }

            total += value;
            if (value < 40) {
                matches++;
            }
            if (value > peak) {
                peak = value;
            }
        }

        double average = records == 0 ? 0.0 : (double) total / records;
        System.out.println("Parcel report:");
        System.out.println(name);
        System.out.println("Total weight: " + total);
        System.out.println("Light parcels: " + matches);
        System.out.printf(Locale.ROOT, "Average: %.2f%n", average);
        System.out.println("Peak: " + peak);
        System.out.println("Report finished");
    }
}
