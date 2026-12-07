public class WideTotals {
    public static void main(String[] args) {
        int lots = 2_000;
        int unitsPerLot = 2_000_000;
        long tooLate = lots * unitsPerLot;
        long early = (long) lots * unitsPerLot;
        byte count = 127;
        count += 1;
        System.out.println(tooLate);
        System.out.println(early);
        System.out.println(count);
    }
}
