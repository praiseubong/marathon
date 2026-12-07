public class SeatLabels {
    public static void main(String[] args) {
        int rows = 2;
        int seatsPerRow = 3;
        int labels = 0;
        for (int row = 1; row <= rows; row = row + 1) {
            for (int seat = 1; seat <= seatsPerRow; seat = seat + 1) {
                System.out.println("Row " + row + " seat " + seat);
                labels = labels + 1;
            }
        }
        System.out.println("Labels: " + labels);
    }
}
