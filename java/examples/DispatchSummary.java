import java.util.Locale;
import java.util.Scanner;

public class DispatchSummary {
    public static long totalUnits(int lots, int unitsPerLot) {
        return (long) lots * unitsPerLot;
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
        if (lots < 0 || lots > 2000) {
            System.out.println("Lots must be 0 to 2000");
        } else if (unitsPerLot < 0 || unitsPerLot > 2000000) {
            System.out.println("Units per lot must be 0 to 2000000");
        } else if (!(massPerUnit >= 0 && massPerUnit <= 100)) {
            System.out.println("Mass must be 0 to 100");
        } else {
            long units = totalUnits(lots, unitsPerLot);
            double mass = units * massPerUnit;
            System.out.printf(Locale.ROOT, "Dispatch for: %s%n", item);
            System.out.printf(Locale.ROOT, "Units: %d%n", units);
            System.out.printf(Locale.ROOT, "Mass: %.2f kg%n", mass);
        }
        System.out.println("Dispatch finished");
    }
}
