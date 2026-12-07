import java.util.Scanner;

public class Mission17 {
    static int addMinutes(int total, int minutes) {
        return total + minutes;
    }
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int total = 0;
        int command = Integer.parseInt(input.nextLine());
        while (command != 0) {
            if (command == 1) {
                int minutes = Integer.parseInt(input.nextLine());
                total = addMinutes(total, minutes);
            } else if (command == 2) {
                System.out.println(total);
            } else {
                System.out.println("Unknown choice");
            }
            command = Integer.parseInt(input.nextLine());
        }
    }
}
