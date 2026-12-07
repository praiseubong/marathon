import java.io.ByteArrayOutputStream;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;

// Supplied check runner. Students write DayOnePlan.java from an empty file, not this helper.
public class CheckDayOnePlan {
    public static void main(String[] args) {
        PrintStream originalOutput = System.out;
        ByteArrayOutputStream captured = new ByteArrayOutputStream();
        try (PrintStream capture = new PrintStream(captured, true, StandardCharsets.UTF_8)) {
            System.setOut(capture);
            DayOnePlan.main(new String[0]);
        } finally {
            System.setOut(originalOutput);
        }
        String actual = captured.toString(StandardCharsets.UTF_8)
                .replace("\r\n", "\n").trim();
        String expected = "Day one plan\n"
                + "1. Write the source file\n"
                + "2. Compile it with javac\n"
                + "3. Run it with java";
        if (actual.equals(expected)) {
            System.out.println("PASS: all four lines match.");
            System.out.println("Now explain every word of your main method.");
        } else {
            System.out.println("NOT YET. Expected four lines:\n" + expected);
            System.out.println("Your output:\n" + (actual.isEmpty() ? "(no output)" : actual));
            System.out.println("Compare spelling, capitals, full stops and line order.");
            System.exit(1);
        }
    }
}
