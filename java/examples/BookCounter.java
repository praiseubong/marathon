public class BookCounter {
    public static void main(String[] args) {
        int availableBooks = 8;
        int borrowedBooks = 3;
        int remainingBooks = availableBooks - borrowedBooks;
        availableBooks = 10;
        System.out.println(remainingBooks);
    }
}
