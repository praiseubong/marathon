import java.util.Locale;
import java.util.Scanner;

public class StockReport {
    public static long totalUnits(int lots, int unitsPerLot) {
        return (long) lots * unitsPerLot;
    }

    public static boolean hasFlag(int flags, int mask) {
        return (flags & mask) != 0;
    }

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Item:");
        String item = input.nextLine();
        System.out.println("Lots:");
        int lots = Integer.parseInt(input.nextLine().trim());
        System.out.println("Units per lot:");
        int unitsPerLot = Integer.parseInt(input.nextLine().trim());
        System.out.println("Mass per unit:");
        double massPerUnit = Double.parseDouble(input.nextLine().trim());
        System.out.println("Flags:");
        int flags = Integer.parseInt(input.nextLine().trim());
        if (lots < 0 || lots > 2000) {
            System.out.println("Lots must be 0 to 2000");
        } else if (unitsPerLot < 0 || unitsPerLot > 2000000) {
            System.out.println("Units per lot must be 0 to 2000000");
        } else if (!(massPerUnit >= 0 && massPerUnit <= 100)) {
            System.out.println("Mass must be 0 to 100");
        } else if (flags < 0 || flags > 3) {
            System.out.println("Flags must be 0 to 3");
        } else {
            long units = totalUnits(lots, unitsPerLot);
            double mass = units * massPerUnit;
            boolean fragile = hasFlag(flags, 1);
            boolean express = hasFlag(flags, 2);
            System.out.printf(Locale.ROOT, "Stock for: %s%n", item);
            System.out.printf(Locale.ROOT, "Units: %d%n", units);
            System.out.printf(Locale.ROOT, "Mass: %.2f kg%n", mass);
            System.out.printf(Locale.ROOT, "Fragile: %b%n", fragile);
            System.out.printf(Locale.ROOT, "Express: %b%n", express);
        }
        System.out.println("Report finished");
    }
}
