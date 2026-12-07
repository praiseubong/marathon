import java.io.ByteArrayOutputStream;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;

// Supplied check runner. Students write ToolCheck.java in IntelliJ, not this helper.
public class CheckToolCheck {
    public static void main(String[] args) {
        PrintStream originalOutput = System.out;
        ByteArrayOutputStream captured = new ByteArrayOutputStream();
        try (PrintStream capture = new PrintStream(captured, true, StandardCharsets.UTF_8)) {
            System.setOut(capture);
            ToolCheck.main(new String[0]);
        } finally {
            System.setOut(originalOutput);
        }
        String actual = captured.toString(StandardCharsets.UTF_8)
                .replace("\r\n", "\n").trim();
        String expected = "Built by IntelliJ\nCompiled by javac\nRun by the JVM";
        if (actual.equals(expected)) {
            System.out.println("PASS: all three lines match.");
            System.out.println("Now complete the error drill and debugger predictions in IdeRecord.md.");
        } else {
            System.out.println("NOT YET. Expected three lines:\n" + expected);
            System.out.println("Your output:\n" + (actual.isEmpty() ? "(no output)" : actual));
            System.out.println("Check the run configuration ran ToolCheck, then compare each line.");
            System.exit(1);
        }
    }
}
