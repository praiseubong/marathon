import java.util.Scanner;

public class PracticePlanner {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Learner name:");
        String learnerName = input.nextLine();
        System.out.println("Questions available:");
        int questions = Integer.parseInt(input.nextLine().trim());
        System.out.println("Practice sessions:");
        int sessions = Integer.parseInt(input.nextLine().trim());

        boolean questionsValid = questions >= 0 && questions <= 60;
        boolean sessionsValid = sessions >= 1 && sessions <= 6;
        if (!questionsValid) {
            System.out.println("Check questions");
        } else if (!sessionsValid) {
            System.out.println("Check sessions");
        } else {
            int questionsPerSession = questions / sessions;
            int spareQuestions = questions % sessions;
            double averageQuestions = (double) questions / sessions;
            System.out.println("Practice plan:");
            System.out.println(learnerName);
            System.out.println(questionsPerSession);
            System.out.println(spareQuestions);
            System.out.println(averageQuestions);
        }
        System.out.println("Plan finished");
    }
}
