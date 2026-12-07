public class RetrySignals {
    public static String label(int value) {
        if (value % 4 == 0 && value % 6 == 0) return "FourSix";
        if (value % 4 == 0) return "Four";
        if (value % 6 == 0) return "Six";
        return Integer.toString(value);
    }
}
