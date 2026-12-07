import java.util.Scanner;

// Intentionally faulty: Unit 09 uses this program to find a boundary error.
public class ReadingBoundaryBug {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Pages read:");
        int pagesRead = Integer.parseInt(input.nextLine().trim());

        if (pagesRead < 0) {
            System.out.println("Enter zero or more pages");
        } else if (pagesRead >= 20) {
            System.out.println("Stretch target met");
        } else if (pagesRead > 10) {
            System.out.println("Target met");
        } else {
            System.out.println("Keep reading");
        }
        System.out.println("Check finished");
    }
}
