import java.util.Scanner;

public class WorkshopSales {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int transactions = 0;
        int tickets = 0;
        int credits = 0;
        printMenu();
        int choice = Integer.parseInt(input.nextLine().trim());

        while (choice != 0) {
            if (choice == 1) {
                System.out.println("Quantity:");
                int quantity = Integer.parseInt(input.nextLine().trim());
                if (isValidQuantity(quantity)) {
                    transactions = transactions + 1;
                    tickets = tickets + quantity;
                    credits = credits + saleCredits(quantity);
                    System.out.println("Sale saved");
                } else {
                    System.out.println("Quantity must be 0 to 5");
                }
            } else if (choice == 2) {
                printTotals(transactions, tickets, credits);
            } else {
                System.out.println("Choose 0, 1 or 2");
            }
            printMenu();
            choice = Integer.parseInt(input.nextLine().trim());
        }
        printTotals(transactions, tickets, credits);
        System.out.println("Sales finished");
    }

    static void printMenu() {
        System.out.println("1 - Record sale");
        System.out.println("2 - Show totals");
        System.out.println("0 - Finish");
        System.out.println("Choice:");
    }

    static boolean isValidQuantity(int quantity) {
        return quantity >= 0 && quantity <= 5;
    }

    static int saleCredits(int quantity) {
        return quantity * 7;
    }

    static void printTotals(int transactions, int tickets, int credits) {
        System.out.println("Transactions: " + transactions);
        System.out.println("Tickets: " + tickets);
        System.out.println("Credits: " + credits);
    }
}
