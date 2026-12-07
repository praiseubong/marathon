public class ReadingMethods {
    public static void main(String[] args) {
        int pages = totalPages(3, 5);
        printReading("Ada", pages);
        printReading("Ben", totalPages(2, 4));
    }

    static int totalPages(int days, int pagesPerDay) {
        int total = 0;
        for (int day = 1; day <= days; day = day + 1) {
            total = total + pagesPerDay;
        }
        return total;
    }

    static void printReading(String reader, int pages) {
        System.out.println(reader + " pages: " + pages);
    }
}
