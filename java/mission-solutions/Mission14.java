import java.util.Scanner;

public class Mission14 {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int rows = Integer.parseInt(input.nextLine());
        int seats = Integer.parseInt(input.nextLine());
        for (int row = 1; row <= rows; row = row + 1) {
            for (int seat = 1; seat <= seats; seat = seat + 1) {
                System.out.println(row + "," + seat);
            }
        }
    }
}
