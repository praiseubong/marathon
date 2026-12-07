import java.util.Scanner;

public class AccessDecision {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Exercises completed:");
        int completed = Integer.parseInt(input.nextLine().trim());

        if (completed < 0) {
            System.out.println("Check count");
        } else if (completed >= 5) {
            System.out.println("Ready for review");
        } else {
            System.out.println("Keep practising");
        }
        System.out.println("Check finished");
    }
}
