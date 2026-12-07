public class GcdSteps {
    // Nonnegative inputs 0-10000; this task defines gcd(0, 0) as 0.
    public static int gcd(int first, int second) {
        while (second != 0) {
            int remainder = first % second;
            first = second;
            second = remainder;
        }
        return first;
    }

    public static void main(String[] args) {
        System.out.println(gcd(18, 12));
        System.out.println(gcd(0, 12));
        System.out.println(gcd(7, 5));
        System.out.println(gcd(0, 0));
    }
}
