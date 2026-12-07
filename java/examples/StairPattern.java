public class StairPattern {
    public static void main(String[] args) {
        int rows = 4;
        for (int row = 1; row <= rows; row++) {
            for (int mark = 1; mark <= row; mark++) {
                System.out.print("#");
            }
            System.out.println();
        }
    }
}
