import java.util.Scanner;

public class TokenLineFixed {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Count:");
        int count = Integer.parseInt(input.nextLine().trim());
        System.out.println("Name:");
        String name = input.nextLine();
        System.out.println("Count: " + count);
        System.out.println("Name: [" + name + "]");
    }
}
