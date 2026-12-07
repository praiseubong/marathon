import java.util.Scanner;

public class Mission15 {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int delivery = 1;
        int total = 0;
        while (delivery <= 3) {
            total = 0;
            int amount = Integer.parseInt(input.nextLine());
            total = total + amount;
            delivery = delivery + 1;
        }
        System.out.println(total);
    }
}
