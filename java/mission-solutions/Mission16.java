import java.util.Scanner;

public class Mission16 {
    static int addBonus(int score, int bonus) {
        return score + bonus;
    }
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int score = Integer.parseInt(input.nextLine());
        int bonus = Integer.parseInt(input.nextLine());
        System.out.println(addBonus(score, bonus));
    }
}
