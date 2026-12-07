public class FactorialSteps {
    // Contract: value is 0-12, inclusive.
    public static int factorial(int value) {
        int product = 1;
        for (int factor = 2; factor <= value; factor++) {
            product *= factor;
        }
        return product;
    }

    public static void main(String[] args) {
        System.out.println(factorial(0));
        System.out.println(factorial(5));
        System.out.println(factorial(12));
    }
}
