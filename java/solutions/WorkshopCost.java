import java.util.Scanner;

public class WorkshopCost {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Name:");
        String name = input.nextLine();
        System.out.println("Seats:");
        int seats = Integer.parseInt(input.nextLine().trim());
        System.out.println("Price per seat:");
        int pricePerSeat = Integer.parseInt(input.nextLine().trim());

        if (!isValidSeats(seats)) {
            System.out.println("Seats must be 0 to 6");
        } else if (pricePerSeat < 1 || pricePerSeat > 20) {
            System.out.println("Price must be 1 to 20");
        } else {
            int cost = totalCost(seats, pricePerSeat);
            printBooking(name, cost);
        }
        System.out.println("Booking finished");
    }

    static boolean isValidSeats(int seats) {
        return seats >= 0 && seats <= 6;
    }

    static int totalCost(int seats, int pricePerSeat) {
        return seats * pricePerSeat;
    }

    static void printBooking(String name, int cost) {
        System.out.println("Booking for: " + name);
        System.out.println("Cost: " + cost);
    }
}
