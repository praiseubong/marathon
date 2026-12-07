public class ReadingTracker {
    public static void main(String[] args) {
        int totalPages = 24;
        int pagesRead = 7;
        int pagesLeft = totalPages - pagesRead;
        System.out.println(pagesLeft);
        pagesRead = 9;
        System.out.println(pagesLeft);
        pagesLeft = totalPages - pagesRead;
        System.out.println(pagesLeft);
    }
}
