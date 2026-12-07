public class PairSearch {
    // rows/seats: 0-6; target: 1-36. First means row, then seat order.
    public static String firstPair(int rows, int seats, int target) {
        int foundRow = 0;
        int foundSeat = 0;
        search:
        for (int row = 1; row <= rows; row++) {
            for (int seat = 1; seat <= seats; seat++) {
                if (row * seat == target) {
                    foundRow = row;
                    foundSeat = seat;
                    break search;
                }
            }
        }
        return foundRow == 0 ? "none" : foundRow + "," + foundSeat;
    }

    public static void main(String[] args) {
        System.out.println(firstPair(3, 3, 6));
        System.out.println(firstPair(2, 2, 3));
        System.out.println("After search");
    }
}
