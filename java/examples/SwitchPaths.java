public class SwitchPaths {
    public static void main(String[] args) {
        int choice = 1;
        switch (choice) {
            case 1:
                System.out.println("First");
                // Deliberately continue into the next case for comparison.
            case 2:
                System.out.println("Second");
                break;
            default:
                System.out.println("Other");
        }
        switch (choice) {
            case 1 -> System.out.println("First only");
            case 2 -> System.out.println("Second only");
            default -> System.out.println("Other only");
        }
        System.out.println("After both choices");
    }
}
