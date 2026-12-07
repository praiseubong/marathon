public class ReadingSummary {
    public static void main(String[] args) {
        String readerName = "Mina";
        int pagesRead = 11;
        int readingSessions = 2;
        boolean logComplete = false;
        double averagePages = (double) pagesRead / readingSessions;
        System.out.println(readerName);
        System.out.println(averagePages);
        System.out.println(logComplete);
    }
}
