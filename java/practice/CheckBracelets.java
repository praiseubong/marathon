import java.io.ByteArrayOutputStream;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;

// Supplied checker for the original 29-bead, 6-per-bracelet task.
public class CheckBracelets {
    public static void main(String[] args) {
        PrintStream originalOutput = System.out;
        ByteArrayOutputStream captured = new ByteArrayOutputStream();
        try (PrintStream capture = new PrintStream(captured, true, StandardCharsets.UTF_8)) {
            System.setOut(capture);
            BraceletPlanner.main(new String[0]);
        } finally {
            System.setOut(originalOutput);
        }
        String actual = captured.toString(StandardCharsets.UTF_8)
                .replace("\r\n", "\n").trim();
        if (actual.equals("4\n5")) {
            System.out.println("PASS: 4 complete bracelets and 5 beads left.");
            System.out.println("Now change the counts and explain both operators.");
        } else {
            System.out.println("NOT YET. Expected two lines:\n4\n5");
            System.out.println("Your output:\n" + (actual.isEmpty() ? "(no output)" : actual));
            System.out.println("Use / for full groups and % for leftovers. Restore inputs to 29 and 6.");
            System.exit(1);
        }
    }
}
