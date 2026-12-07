public class DigitWalk {
    public static void main(String[] args) {
        int original = 9070;
        int remaining = original;
        int sum = 0;
        int digits = 0;
        do {
            int digit = remaining % 10;
            System.out.println("Digit: " + digit);
            sum += digit;
            digits++;
            remaining /= 10;
        } while (remaining > 0);
        System.out.println("Original: " + original);
        System.out.println("Sum: " + sum);
        System.out.println("Digits: " + digits);
    }
}
