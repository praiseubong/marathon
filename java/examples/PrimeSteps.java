public class PrimeSteps {
    // Contract: value is 0-10000, inclusive.
    public static boolean isPrime(int value) {
        if (value < 2) {
            return false;
        }
        for (int divisor = 2; divisor * divisor <= value; divisor++) {
            if (value % divisor == 0) {
                return false;
            }
        }
        return true;
    }

    public static void main(String[] args) {
        System.out.println(isPrime(0));
        System.out.println(isPrime(2));
        System.out.println(isPrime(49));
        System.out.println(isPrime(97));
    }
}
