public class GateRepairA {
    public static void main(String[] args) {
        int count = 3;
        boolean ready = true;
        int subtotal = 0;
        for (int item = 1; item <= count; item++) {
            subtotal += item;
        }
        if (ready) {
            System.out.println(subtotal);
        }
    }
}
