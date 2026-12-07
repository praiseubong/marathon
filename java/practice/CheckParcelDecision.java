import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;

// Supplied checker: automatically tests messages, priority and shared output.
public class CheckParcelDecision {
    public static void main(String[] args) {
        String[][] cases = {
            {"1\nlocal\n", "Ready to send"},
            {"2000\nnearby\n", "Ready to send"},
            {"0\nlocal\n", "Check the weight"},
            {"2001\nnearby\n", "Check the weight"},
            {"500\nfar\n", "Destination unavailable"},
            {"500\nLocal\n", "Destination unavailable"},
            {"-1\nfar\n", "Check the weight"}
        };
        for (int index = 0; index < cases.length; index++) {
            InputStream originalInput = System.in;
            PrintStream originalOutput = System.out;
            ByteArrayOutputStream captured = new ByteArrayOutputStream();
            try (PrintStream capture = new PrintStream(captured, true, StandardCharsets.UTF_8)) {
                System.setIn(new ByteArrayInputStream(cases[index][0].getBytes(StandardCharsets.UTF_8)));
                System.setOut(capture);
                ParcelDecision.main(new String[0]);
            } finally {
                System.setIn(originalInput);
                System.setOut(originalOutput);
            }
            String actual = captured.toString(StandardCharsets.UTF_8).replace("\r\n", "\n").trim();
            String expected = "Weight in grams:\nDestination:\n" + cases[index][1] + "\nCheck finished";
            if (!actual.equals(expected)) {
                System.out.println("NOT YET: case " + (index + 1));
                System.out.println("Input lines:\n" + cases[index][0].trim());
                System.out.println("Expected output:\n" + expected);
                System.out.println("Your output:\n" + (actual.isEmpty() ? "(no output)" : actual));
                System.exit(1);
            }
        }
        System.out.println("PASS: all 7 parcel decision cases match.");
        System.out.println("Now explain branch priority and test a fresh change.");
    }
}
