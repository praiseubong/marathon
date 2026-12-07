import java.util.Scanner;

public class Mission06 {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        String name = input.nextLine();
        int first = Integer.parseInt(input.nextLine());
        int second = Integer.parseInt(input.nextLine());
        System.out.println(name);
        System.out.println(first + second);
    }
}
