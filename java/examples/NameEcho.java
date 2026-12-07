import java.util.Scanner;

public class NameEcho {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Reader name:");
        String readerName = input.nextLine();
        System.out.println(readerName);
    }
}
