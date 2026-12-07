import java.util.Scanner;

public class Mission20 {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int crates = Integer.parseInt(input.nextLine());
        int itemsPerCrate = Integer.parseInt(input.nextLine());
        long totalItems = (long) crates * itemsPerCrate;
        System.out.println(totalItems);
        System.out.printf("%.2f%n", totalItems * 0.25);
    }
}
