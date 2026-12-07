import java.util.Scanner;

public class TimesTable {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Table size:");
        int size = Integer.parseInt(input.nextLine().trim());

        if (size < 1 || size > 12) {
            System.out.println("Check size");
        } else {
            for (int row = 1; row <= size; row = row + 1) {
                for (int column = 1; column <= size; column = column + 1) {
                    if (column > 1) {
                        System.out.print(" ");
                    }
                    System.out.print(row * column);
                }
                System.out.println();
            }
        }
        System.out.println("Table finished");
    }
}
