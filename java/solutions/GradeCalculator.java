import java.util.Scanner;

public class GradeCalculator {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Score 1:");
        int first = Integer.parseInt(input.nextLine().trim());
        System.out.println("Score 2:");
        int second = Integer.parseInt(input.nextLine().trim());
        System.out.println("Score 3:");
        int third = Integer.parseInt(input.nextLine().trim());

        boolean firstValid = first >= 0 && first <= 100;
        boolean secondValid = second >= 0 && second <= 100;
        boolean thirdValid = third >= 0 && third <= 100;

        if (!firstValid || !secondValid || !thirdValid) {
            System.out.println("Check scores");
        } else {
            int total = first + second + third;
            int average = total / 3;
            String grade;
            if (average >= 70) {
                grade = "A";
            } else if (average >= 60) {
                grade = "B";
            } else if (average >= 50) {
                grade = "C";
            } else if (average >= 45) {
                grade = "D";
            } else if (average >= 40) {
                grade = "E";
            } else {
                grade = "F";
            }
            System.out.println("Total:");
            System.out.println(total);
            System.out.println("Average:");
            System.out.println(average);
            System.out.println("Grade:");
            System.out.println(grade);
        }
        System.out.println("Grades finished");
    }
}
