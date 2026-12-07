import java.util.Scanner;

public class ChooseTargetDo {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int target;
        do {
            System.out.println("Daily target (0-20):");
            target = Integer.parseInt(input.nextLine().trim());
            if (target < 0 || target > 20) {
                System.out.println("Check target");
            }
        } while (target < 0 || target > 20);
        System.out.println("Target:");
        System.out.println(target);
    }
}
