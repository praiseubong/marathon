import java.util.Scanner;

public class ReadingDecision {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Pages read:");
        String pagesText = input.nextLine();
        int pagesRead = Integer.parseInt(pagesText.trim());

        if (pagesRead >= 10) {
            System.out.println("Target met");
        } else {
            System.out.println("Keep reading");
        }
        System.out.println("Check finished");
    }
}
