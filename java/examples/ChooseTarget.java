import java.util.Scanner;

public class ChooseTarget {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Daily target (0-20):");
        int target = Integer.parseInt(input.nextLine().trim());
        while (target < 0 || target > 20) {
            System.out.println("Check target");
            System.out.println("Daily target (0-20):");
            target = Integer.parseInt(input.nextLine().trim());
        }
        System.out.println("Target:");
        System.out.println(target);
    }
}
