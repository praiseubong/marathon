import java.util.Scanner;

public class InteractiveReadingSummary {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Reader name:");
        String readerName = input.nextLine();
        System.out.println("Pages read:");
        String pagesText = input.nextLine();
        int pagesRead = Integer.parseInt(pagesText.trim());
        System.out.println("Reading sessions:");
        String sessionsText = input.nextLine();
        int readingSessions = Integer.parseInt(sessionsText.trim());
        double averagePages = (double) pagesRead / readingSessions;
        System.out.println("Reading summary:");
        System.out.println(readerName);
        System.out.println(averagePages);
    }
}
