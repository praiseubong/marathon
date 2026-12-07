import java.util.Scanner;

public class TicketMenu {
    /** Returns a ticket's whole-credit price, or zero for another choice. */
    public static int ticketPrice(int choice) {
        return switch (choice) {
            case 1 -> 6;
            case 2 -> {
                int standardPrice = 6;
                yield standardPrice - 2;
            }
            default -> 0;
        };
    }

    public static String ticketLabel(int tickets) {
        return tickets == 1 ? "First ticket" : "Another ticket";
    }

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int tickets = 0;
        int totalCredits = 0;
        System.out.println("Choice (1=standard, 2=student, 3=summary, 0=finish):");
        int choice = Integer.parseInt(input.nextLine().trim());
        while (choice != 0) {
            switch (choice) {
                case 1, 2 -> {
                    totalCredits += ticketPrice(choice);
                    tickets++;
                    System.out.println(ticketLabel(tickets));
                }
                case 3 -> {
                    System.out.println("Tickets: " + tickets);
                    System.out.println("Credits: " + totalCredits);
                }
                default -> System.out.println("Check choice");
            }
            // Refresh once after every continuing action, including rejection.
            System.out.println("Choice (1=standard, 2=student, 3=summary, 0=finish):");
            choice = Integer.parseInt(input.nextLine().trim());
        }
        System.out.println("Finished");
    }
}
