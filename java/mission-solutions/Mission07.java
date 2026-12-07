import java.util.Scanner;

public class Mission07 {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int level = Integer.parseInt(input.nextLine());
        int tokens = Integer.parseInt(input.nextLine());
        boolean accepted = level >= 5 && level <= 10 && tokens >= 2;
        System.out.println(accepted);
    }
}
