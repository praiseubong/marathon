public class RuleLabels {
    public static String label(int value) {
        if (value % 3 == 0 && value % 5 == 0) {
            return "FizzBuzz";
        } else if (value % 3 == 0) {
            return "Fizz";
        } else if (value % 5 == 0) {
            return "Buzz";
        }
        return Integer.toString(value);
    }

    public static void main(String[] args) {
        for (int value = 1; value <= 15; value++) {
            System.out.println(label(value));
        }
    }
}
