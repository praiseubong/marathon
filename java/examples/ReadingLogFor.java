import java.util.Scanner;

public class ReadingLogFor {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Days to record:");
        int days = Integer.parseInt(input.nextLine().trim());

        if (days < 0 || days > 3) {
            System.out.println("Check days");
        } else {
            int totalPages = 0;
            for (int day = 1; day <= days; day = day + 1) {
                System.out.println("Pages today:");
                int pages = Integer.parseInt(input.nextLine().trim());
                totalPages = totalPages + pages;
            }
            System.out.println("Total pages:");
            System.out.println(totalPages);
        }
        System.out.println("Log finished");
    }
}
