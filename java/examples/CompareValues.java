public class CompareValues {
    public static int smaller(int first, int second) {
        return first < second ? first : second;
    }

    public static int larger(int first, int second) {
        return first > second ? first : second;
    }

    public static void main(String[] args) {
        int first = -8;
        int second = -2;
        int third = -5;
        int minimum = smaller(smaller(first, second), third);
        int maximum = larger(larger(first, second), third);
        System.out.println("Minimum: " + minimum);
        System.out.println("Maximum: " + maximum);
        int temporary = first;
        first = second;
        second = temporary;
        System.out.println("After swap: " + first + "," + second);
    }
}
