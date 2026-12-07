import java.util.Scanner;

public class ReadingClub {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int entries = 0;
        int totalPages = 0;
        printMenu();
        int choice = Integer.parseInt(input.nextLine().trim());

        while (choice != 0) {
            if (choice == 1) {
                System.out.println("Pages:");
                int pages = Integer.parseInt(input.nextLine().trim());
                if (isValidPages(pages)) {
                    entries = entries + 1;
                    totalPages = totalPages + pages;
                    System.out.println("Entry saved");
                } else {
                    System.out.println("Pages must be 0 to 50");
                }
            } else if (choice == 2) {
                printSummary(entries, totalPages);
            } else {
                System.out.println("Choose 0, 1 or 2");
            }
            printMenu();
            choice = Integer.parseInt(input.nextLine().trim());
        }
        printSummary(entries, totalPages);
        System.out.println("Log finished");
    }

    static void printMenu() {
        System.out.println("1 - Add pages");
        System.out.println("2 - Show summary");
        System.out.println("0 - Finish");
        System.out.println("Choice:");
    }

    static boolean isValidPages(int pages) {
        return pages >= 0 && pages <= 50;
    }

    static void printSummary(int entries, int totalPages) {
        System.out.println("Entries: " + entries);
        System.out.println("Total pages: " + totalPages);
    }
}
