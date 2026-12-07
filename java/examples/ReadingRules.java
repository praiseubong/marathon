import java.util.Scanner;

public class ReadingRules {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Pages read:");
        String pagesText = input.nextLine();
        int pagesRead = Integer.parseInt(pagesText.trim());
        System.out.println("Reading sessions:");
        String sessionsText = input.nextLine();
        int readingSessions = Integer.parseInt(sessionsText.trim());

        boolean pagesValid = pagesRead >= 0;
        boolean sessionsValid = readingSessions > 0;
        boolean inputsValid = pagesValid && sessionsValid;
        boolean targetMet = inputsValid
                && (double) pagesRead / readingSessions >= 5;

        System.out.println("Reading checks:");
        System.out.println(pagesValid);
        System.out.println(sessionsValid);
        System.out.println(inputsValid);
        System.out.println(targetMet);
    }
}
