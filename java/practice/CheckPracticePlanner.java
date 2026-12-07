import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;

// Supplied infrastructure: tests the original maximum of six practice sessions.
public class CheckPracticePlanner {
    public static void main(String[] args) {
        String[][] cases = {
            {"Ada Okafor\n11\n2\n", "Practice plan:\nAda Okafor\n5\n1\n5.5"},
            {"Mina\n12\n3\n", "Practice plan:\nMina\n4\n0\n4.0"},
            {"Tobi\n0\n2\n", "Practice plan:\nTobi\n0\n0\n0.0"},
            {"Ada\n60\n6\n", "Practice plan:\nAda\n10\n0\n10.0"},
            {"Ada\n60\n1\n", "Practice plan:\nAda\n60\n0\n60.0"},
            {"Ada\n61\n2\n", "Check questions"},
            {"Ada\n-1\n2\n", "Check questions"},
            {"Ada\n12\n0\n", "Check sessions"},
            {"Ada\n12\n7\n", "Check sessions"},
            {"Ada\n-1\n0\n", "Check questions"},
            {"Mina\n1\n6\n", "Practice plan:\nMina\n0\n1\n0.16666666666666666"},
            {"  Tobi Ade  \n11\n2\n", "Practice plan:\n  Tobi Ade  \n5\n1\n5.5"}
        };
        for (int index = 0; index < cases.length; index++) {
            InputStream originalInput = System.in;
            PrintStream originalOutput = System.out;
            ByteArrayOutputStream captured = new ByteArrayOutputStream();
            try (PrintStream capture = new PrintStream(captured, true, StandardCharsets.UTF_8)) {
                System.setIn(new ByteArrayInputStream(cases[index][0].getBytes(StandardCharsets.UTF_8)));
                System.setOut(capture);
                PracticePlanner.main(new String[0]);
            } finally {
                System.setIn(originalInput);
                System.setOut(originalOutput);
            }
            String actual = captured.toString(StandardCharsets.UTF_8).replace("\r\n", "\n").trim();
            String expected = "Learner name:\nQuestions available:\nPractice sessions:\n" + cases[index][1] + "\nPlan finished";
            if (!actual.equals(expected)) {
                System.out.println("NOT YET: case " + (index + 1));
                System.out.println("Input lines:\n" + cases[index][0].trim());
                System.out.println("Expected output:\n" + expected);
                System.out.println("Your output:\n" + (actual.isEmpty() ? "(no output)" : actual));
                System.exit(1);
            }
        }
        System.out.println("PASS: all 12 practice planner cases match.");
        System.out.println("Now explain your decisions, calculations and a fresh requirement.");
    }
}
