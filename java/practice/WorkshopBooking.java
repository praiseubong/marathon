import java.util.Scanner;

// Intentionally faulty starter: reproduce, diagnose and repair the three defects.
public class WorkshopBooking {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Seats available:");
        int seatsAvailable = Integer.parseInt(input.nextLine().trim());
        System.out.println("Seats requested:");
        int seatsRequested = Integer.parseInt(input.nextLine().trim());

        if (seatsAvailable < 0) {
            System.out.println("Check availability");
        } else if (seatsRequested < 1 && seatsRequested > 4) {
            System.out.println("Check request");
        } else if (seatsRequested >= seatsAvailable) {
            System.out.println("Not enough seats");
        } else {
            int seatsRemaining = seatsAvailable + seatsRequested;
            System.out.println("Booked");
            System.out.println(seatsRemaining);
        }
        System.out.println("Check finished");
    }
}
