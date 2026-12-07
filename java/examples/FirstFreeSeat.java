public class FirstFreeSeat {
    public static void main(String[] args) {
        int firstFree = 3;
        for (int seat = 1; seat <= 4; seat = seat + 1) {
            if (seat >= firstFree) {
                System.out.println("Choose seat " + seat);
                break;
            }
            System.out.println("Unavailable seat " + seat);
        }
        System.out.println("Search finished");
    }
}
