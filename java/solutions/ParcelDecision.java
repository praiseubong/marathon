import java.util.Scanner;

public class ParcelDecision {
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

        if (!weightInRange) {
            System.out.println("Check the weight");
        } else if (!destinationSupported) {
            System.out.println("Destination unavailable");
        } else {
            System.out.println("Ready to send");
        }
        System.out.println("Check finished");
    }
}
