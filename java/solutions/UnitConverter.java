import java.util.Scanner;

public class UnitConverter {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Converter: 1 minutes to hours, 2 centimetres to metres");
        System.out.println("Choice:");
        int choice = Integer.parseInt(input.nextLine().trim());

        if (choice != 1 && choice != 2) {
            System.out.println("Check choice");
        } else {
            System.out.println("Amount:");
            int amount = Integer.parseInt(input.nextLine().trim());
            if (amount < 0 || amount > 100000) {
                System.out.println("Check amount");
            } else if (choice == 1) {
                System.out.println("Hours:");
                System.out.println(amount / 60);
                System.out.println("Minutes:");
                System.out.println(amount % 60);
            } else {
                System.out.println("Metres:");
                System.out.println(amount / 100);
                System.out.println("Centimetres:");
                System.out.println(amount % 100);
            }
        }
        System.out.println("Converter finished");
    }
}
