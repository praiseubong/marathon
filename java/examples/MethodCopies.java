public class MethodCopies {
    public static void main(String[] args) {
        int points = 4;
        addBonus(points);
        System.out.println("Main points: " + points);
        addBonus(7);
        System.out.println("Finished");
    }

    static void addBonus(int points) {
        points = points + 2;
        System.out.println("Method points: " + points);
    }
}
