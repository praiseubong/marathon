import java.util.Scanner;

public class BasketPlanner {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Fruit label:");
        String fruitLabel = input.nextLine();
        System.out.println("Number of fruit:");
        String countText = input.nextLine();
        int fruitCount = Integer.parseInt(countText.trim());
        System.out.println("Fruit per basket:");
        String sizeText = input.nextLine();
        int fruitPerBasket = Integer.parseInt(sizeText.trim());
        int fullBaskets = fruitCount / fruitPerBasket;
        int leftoverFruit = fruitCount % fruitPerBasket;
        System.out.println("Basket plan:");
        System.out.println(fruitLabel);
        System.out.println(fullBaskets);
        System.out.println(leftoverFruit);
    }
}
