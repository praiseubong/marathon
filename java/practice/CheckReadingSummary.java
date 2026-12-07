import java.io.ByteArrayOutputStream;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;

// Supplied output checker for Mina, 11 pages, 2 sessions, log incomplete.
public class CheckReadingSummary {
    public static void main(String[] args) {
        PrintStream originalOutput = System.out;
        ByteArrayOutputStream captured = new ByteArrayOutputStream();
        try (PrintStream capture = new PrintStream(captured, true, StandardCharsets.UTF_8)) {
            System.setOut(capture);
            ReadingSummary.main(new String[0]);
        } finally {
            System.setOut(originalOutput);
        }
        String actual = captured.toString(StandardCharsets.UTF_8)
                .replace("\r\n", "\n").trim();
        if (actual.equals("Mina\n5.5\nfalse")) {
            System.out.println("PASS: name, fractional average and completion fact match.");
            System.out.println("Now change the data and explain your types and conversion.");
        } else {
            System.out.println("NOT YET. Expected three lines:\nMina\n5.5\nfalse");
            System.out.println("Your output:\n" + (actual.isEmpty() ? "(no output)" : actual));
            System.out.println("Check the types, conversion before division and output order.");
            System.exit(1);
        }
    }
}
