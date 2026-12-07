import java.util.Scanner;

public class Mission13 {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int amount = Integer.parseInt(input.nextLine());
        int count = 0;
        int total = 0;
        while (amount != -1) {
            count = count + 1;
            total = total + amount;
            amount = Integer.parseInt(input.nextLine());
        }
        System.out.println(count);
        System.out.println(total);
    }
}
