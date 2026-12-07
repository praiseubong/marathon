import java.util.Scanner;

public class ReadingActions {
    /** Returns the contribution for one recognised menu choice. */
    public static int pagesFor(int choice) {
        return switch (choice) {
            case 1 -> 5;
            case 2 -> {
                int shortSession = 5;
                yield shortSession - 3;
            }
            default -> 0;
        };
    }

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int sessions = 0;
        int totalPages = 0;
        System.out.println("Choice (1=5 pages, 2=2 pages, 3=summary, 0=finish):");
        int choice = Integer.parseInt(input.nextLine().trim());
        while (choice != 0) {
            switch (choice) {
                case 1, 2 -> {
                    totalPages += pagesFor(choice);
                    sessions++;
                    System.out.println(sessions == 1 ? "First session" : "Another session");
                }
                case 3 -> {
                    System.out.println("Sessions: " + sessions);
                    System.out.println("Pages: " + totalPages);
                }
                default -> System.out.println("Check choice");
            }
            // Every continuing path must read a fresh choice.
            System.out.println("Choice (1=5 pages, 2=2 pages, 3=summary, 0=finish):");
            choice = Integer.parseInt(input.nextLine().trim());
        }
        System.out.println("Finished");
    }
}
