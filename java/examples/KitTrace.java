public class KitTrace {
    public static void main(String[] args) {
        int supplies = 14;
        int itemsPerKit = 4;
        int fullKits = supplies / itemsPerKit;
        int spareItems = supplies % itemsPerKit;
        double kitsAsDecimal = (double) supplies / itemsPerKit;
        boolean fitsExactly = spareItems == 0;

        supplies = supplies + 2;
        System.out.println(fullKits);
        System.out.println(spareItems);
        System.out.println(kitsAsDecimal);
        if (fitsExactly) {
            System.out.println("Exact fit");
        } else {
            System.out.println("Pack extras");
        }
        System.out.println(supplies);
    }
}
