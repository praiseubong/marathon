import java.io.ByteArrayOutputStream;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;

// Supplied check runner. Students edit ReadingTracker.java, not this helper.
public class CheckPractice {
    public static void main(String[] args) {
        PrintStream originalOutput = System.out;
        ByteArrayOutputStream captured = new ByteArrayOutputStream();
        try (PrintStream capture = new PrintStream(captured, true, StandardCharsets.UTF_8)) {
            System.setOut(capture);
            ReadingTracker.main(new String[0]);
        } finally {
            System.setOut(originalOutput);
        }
        String actual = captured.toString(StandardCharsets.UTF_8)
                .replace("\r\n", "\n").trim();
        String expected = "17\n17\n15";
        if (actual.equals(expected)) {
            System.out.println("PASS: all three outputs match.");
            System.out.println("Now explain why the middle value stays 17.");
        } else {
            System.out.println("NOT YET. Expected three lines:\n" + expected);
            System.out.println("Your output:\n" + (actual.isEmpty() ? "(no output)" : actual));
            System.out.println("Trace pagesLeft before and after each assignment.");
            System.exit(1);
        }
    }
}
