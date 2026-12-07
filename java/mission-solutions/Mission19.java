import java.util.Scanner;

public class Mission19 {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int choice = Integer.parseInt(input.nextLine());
        String quest = switch (choice) {
            case 1 -> "Train";
            case 2 -> "Rest";
            case 3 -> "Review";
            default -> "Unknown";
        };
        System.out.println(quest);
    }
}
