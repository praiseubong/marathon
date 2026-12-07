import java.util.Scanner;

public class Mission09 {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int groupSize = Integer.parseInt(input.nextLine());
        if (groupSize >= 1 && groupSize <= 5) {
            System.out.println("Ready");
        } else {
            System.out.println("Try again");
        }
    }
}
