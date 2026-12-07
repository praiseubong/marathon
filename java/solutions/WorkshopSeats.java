import java.util.Scanner;

public class WorkshopSeats {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Rows:");
        int rows = Integer.parseInt(input.nextLine().trim());
        System.out.println("Seats per row:");
        int seatsPerRow = Integer.parseInt(input.nextLine().trim());
        System.out.println("Unavailable seat (0 for none):");
        int unavailableSeat = Integer.parseInt(input.nextLine().trim());
        System.out.println("Maximum per row:");
        int maximumPerRow = Integer.parseInt(input.nextLine().trim());
        if (rows < 0 || rows > 3 || seatsPerRow < 0 || seatsPerRow > 4
                || unavailableSeat < 0 || unavailableSeat > 4
                || maximumPerRow < 0 || maximumPerRow > 4) {
            System.out.println("Check plan");
        } else {
            int totalAssigned = 0;
            for (int row = 1; row <= rows; row = row + 1) {
                int assignedInRow = 0;
                System.out.println("Row " + row);
                for (int seat = 1; seat <= seatsPerRow; seat = seat + 1) {
                    if (assignedInRow >= maximumPerRow) {
                        break;
                    }
                    if (seat == unavailableSeat) {
                        continue;
                    }
                    System.out.println("Seat " + seat);
                    assignedInRow = assignedInRow + 1;
                    totalAssigned = totalAssigned + 1;
                }
                System.out.println("Assigned: " + assignedInRow);
            }
            System.out.println("Total assigned: " + totalAssigned);
        }
        System.out.println("Plan finished");
    }
}
