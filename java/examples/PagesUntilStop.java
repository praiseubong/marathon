import java.util.Scanner;

public class PagesUntilStop {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int entries = 0;
        int totalPages = 0;
        System.out.println("Pages (-1 to finish):");
        int pages = Integer.parseInt(input.nextLine().trim());
        while (pages != -1) {
            totalPages = totalPages + pages;
            entries = entries + 1;
            System.out.println("Pages (-1 to finish):");
            pages = Integer.parseInt(input.nextLine().trim());
        }
        System.out.println("Entries:");
        System.out.println(entries);
        System.out.println("Total pages:");
        System.out.println(totalPages);
        System.out.println("Log finished");
    }
}
