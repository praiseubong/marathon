import java.util.Scanner;

public class Mission12 {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int count = Integer.parseInt(input.nextLine());
        for (int beacon = 1; beacon <= count; beacon = beacon + 1) {
            System.out.println(beacon * 2);
        }
    }
}
