import java.util.Scanner;

public class Mission11 {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int steps = Integer.parseInt(input.nextLine());
        int step = 1;
        int total = 0;
        while (step <= steps) {
            total = total + step;
            step = step + 1;
        }
        System.out.println(total);
    }
}
