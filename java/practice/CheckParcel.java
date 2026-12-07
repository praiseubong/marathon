import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;

// Supplied test infrastructure: students do not need to reproduce this code.
public class CheckParcel {
    public static void main(String[] args) {
        String[][] cases = {
            {"1\nlocal\n", "true\ntrue\ntrue\nfalse"},
            {"2000\nnearby\n", "true\ntrue\ntrue\nfalse"},
            {"0\nlocal\n", "false\ntrue\nfalse\ntrue"},
            {"2001\nnearby\n", "false\ntrue\nfalse\ntrue"},
            {"500\nfar\n", "true\nfalse\nfalse\ntrue"},
            {"500\nLocal\n", "true\nfalse\nfalse\ntrue"},
            {"-1\nfar\n", "false\nfalse\nfalse\ntrue"}
        };
        for (int index = 0; index < cases.length; index++) {
            InputStream originalInput = System.in;
            PrintStream originalOutput = System.out;
            ByteArrayOutputStream captured = new ByteArrayOutputStream();
            try (PrintStream capture = new PrintStream(captured, true, StandardCharsets.UTF_8)) {
                System.setIn(new ByteArrayInputStream(cases[index][0].getBytes(StandardCharsets.UTF_8)));
                System.setOut(capture);
                ParcelCheck.main(new String[0]);
            } finally {
                System.setIn(originalInput);
                System.setOut(originalOutput);
            }
            String actual = captured.toString(StandardCharsets.UTF_8).replace("\r\n", "\n").trim();
            String expected = "Weight in grams:\nDestination:\nParcel checks:\n" + cases[index][1];
            if (!actual.equals(expected)) {
                System.out.println("NOT YET: case " + (index + 1));
                System.out.println("Input lines:\n" + cases[index][0].trim());
                System.out.println("Expected output:\n" + expected);
                System.out.println("Your output:\n" + (actual.isEmpty() ? "(no output)" : actual));
                System.exit(1);
            }
        }
        System.out.println("PASS: all 7 parcel cases match.");
        System.out.println("Now explain the boundaries and test a fresh requirement.");
    }
}
