public class GcdSubtract {
    // Nonnegative inputs 0-100; gcd(0, 0) is defined as 0 here.
    public static int gcd(int first, int second) {
        if (first == 0) return second;
        if (second == 0) return first;
        while (first != second) {
            if (first > second) first -= second;
            else second -= first;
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
