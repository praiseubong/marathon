public class GateSignals {
    public static String label(int value) {
        if (value % 3 == 0 && value % 5 == 0) return "TriFive";
        if (value % 3 == 0) return "Tri";
        if (value % 5 == 0) return "Five";
        return Integer.toString(value);
    }
}
