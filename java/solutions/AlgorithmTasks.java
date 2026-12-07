public class AlgorithmTasks {
    public static int sumThrough(int limit) {
        int total = 0;
        for (int value = 1; value <= limit; value++) total += value;
        return total;
    }
    public static int minimumOfThree(int first, int second, int third) {
        int smallest = first;
        if (second < smallest) smallest = second;
        if (third < smallest) smallest = third;
        return smallest;
    }
    public static int maximumOfThree(int first, int second, int third) {
        int largest = first;
        if (second > largest) largest = second;
        if (third > largest) largest = third;
        return largest;
    }
    public static String eventLabel(int value) {
        if (value % 4 == 0 && value % 6 == 0) return "FourSix";
        if (value % 4 == 0) return "Four";
        if (value % 6 == 0) return "Six";
        return Integer.toString(value);
    }
    public static int digitSum(int value) {
        int sum = 0;
        do { sum += value % 10; value /= 10; } while (value > 0);
        return sum;
    }
    public static int digitCount(int value) {
        int count = 0;
        do { count++; value /= 10; } while (value > 0);
        return count;
    }
    public static int factorial(int value) {
        int product = 1;
        for (int factor = 2; factor <= value; factor++) product *= factor;
        return product;
    }
    public static boolean isPrime(int value) {
        if (value < 2) return false;
        for (int divisor = 2; divisor * divisor <= value; divisor++) {
            if (value % divisor == 0) return false;
        }
        return true;
    }
    public static int gcd(int first, int second) {
        while (second != 0) {
            int remainder = first % second;
            first = second;
            second = remainder;
        }
        return first;
    }
    public static String firstPair(int rows, int seats, int target) {
        int foundRow = 0;
        int foundSeat = 0;
        search:
        for (int row = 1; row <= rows; row++) {
            for (int seat = 1; seat <= seats; seat++) {
                if (row * seat == target) {
                    foundRow = row; foundSeat = seat;
                    break search;
                }
            }
        }
        return foundRow == 0 ? "none" : foundRow + "," + foundSeat;
    }
    public static void printStairs(int rows) {
        for (int row = 1; row <= rows; row++) {
            for (int digit = 1; digit <= row; digit++) System.out.print(digit);
            System.out.println();
        }
    }
    public static int bodyVisits(int limit, boolean nested) {
        int visits = 0;
        if (nested) {
            for (int row = 1; row <= limit; row++) {
                for (int seat = 1; seat <= limit; seat++) visits++;
            }
        } else {
            for (int item = 1; item <= limit; item++) visits++;
            for (int item = 1; item <= limit; item++) visits++;
        }
        return visits;
    }
}
