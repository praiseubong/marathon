public class SkipSeat {
    public static void main(String[] args) {
        int unavailableSeat = 2;
        int printed = 0;
        for (int seat = 1; seat <= 4; seat = seat + 1) {
            if (seat == unavailableSeat) {
                continue;
            }
            System.out.println("Seat " + seat);
            printed = printed + 1;
        }
        System.out.println("Printed: " + printed);
    }
}
