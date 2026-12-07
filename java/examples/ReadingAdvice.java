import java.util.Scanner;

public class ReadingAdvice {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Pages read:");
        String pagesText = input.nextLine();
        int pagesRead = Integer.parseInt(pagesText.trim());

        if (pagesRead < 0) {
            System.out.println("Enter zero or more pages");
        } else if (pagesRead >= 20) {
            System.out.println("Stretch target met");
        } else if (pagesRead >= 10) {
            System.out.println("Target met");
        } else {
            System.out.println("Keep reading");
        }
        System.out.println("Check finished");
    }
}
