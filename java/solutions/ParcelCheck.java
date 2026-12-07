import java.util.Scanner;

public class ParcelCheck {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Weight in grams:");
        String weightText = input.nextLine();
        int weightGrams = Integer.parseInt(weightText.trim());
        System.out.println("Destination:");
        String destination = input.nextLine();

        boolean weightInRange = weightGrams >= 1 && weightGrams <= 2000;
        boolean destinationSupported = destination.equals("local")
                || destination.equals("nearby");
        boolean canSend = weightInRange && destinationSupported;
        boolean needsChange = !canSend;

        System.out.println("Parcel checks:");
        System.out.println(weightInRange);
        System.out.println(destinationSupported);
        System.out.println(canSend);
        System.out.println(needsChange);
    }
}
