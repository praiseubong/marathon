import java.util.Scanner;

public class Mission08 {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int coins = Integer.parseInt(input.nextLine());
        if (coins >= 10) {
            System.out.println("Potion");
        } else if (coins >= 5) {
            System.out.println("Bandage");
        } else {
            System.out.println("Save");
        }
    }
}
