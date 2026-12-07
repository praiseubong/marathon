import java.util.Scanner;

public class SavingsPlan {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Weeks to plan:");
        int weeks = Integer.parseInt(input.nextLine().trim());
        System.out.println("Weekly deposit:");
        int deposit = Integer.parseInt(input.nextLine().trim());
        if (weeks < 0 || weeks > 5) {
            System.out.println("Check weeks");
        } else if (deposit < 0 || deposit > 100) {
            System.out.println("Check deposit");
        } else {
            int total = 0;
            for (int week = 1; week <= weeks; week = week + 1) {
                total = total + deposit;
                System.out.println("Week:");
                System.out.println(week);
                System.out.println("Saved:");
                System.out.println(total);
            }
            System.out.println("Total saved:");
            System.out.println(total);
        }
        System.out.println("Plan finished");
    }
}
