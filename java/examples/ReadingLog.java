import java.util.Scanner;

public class ReadingLog {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Days to record:");
        int days = Integer.parseInt(input.nextLine().trim());

        if (days < 0 || days > 3) {
            System.out.println("Check days");
        } else {
            int day = 1;
            int totalPages = 0;
            while (day <= days) {
                System.out.println("Pages today:");
                int pages = Integer.parseInt(input.nextLine().trim());
                totalPages = totalPages + pages;
                day = day + 1;
            }
            System.out.println("Total pages:");
            System.out.println(totalPages);
        }
        System.out.println("Log finished");
    }
}
