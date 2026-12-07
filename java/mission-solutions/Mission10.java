import java.util.Scanner;

public class Mission10 {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int points = Integer.parseInt(input.nextLine());
        if (points >= 20) { points = points + 5; }
        System.out.println(points);
    }
}
