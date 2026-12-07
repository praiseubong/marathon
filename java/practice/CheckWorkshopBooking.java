import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;

// Supplied infrastructure: tests the original maximum of four requested seats.
public class CheckWorkshopBooking {
    public static void main(String[] args) {
        String[][] cases = {
            {"6\n0\n", "Check request"},
            {"6\n1\n", "Booked\n5"},
            {"6\n4\n", "Booked\n2"},
            {"6\n5\n", "Check request"},
            {"1\n2\n", "Not enough seats"},
            {"2\n2\n", "Booked\n0"},
            {"3\n2\n", "Booked\n1"},
            {"-1\n1\n", "Check availability"},
            {"0\n1\n", "Not enough seats"},
            {"1\n1\n", "Booked\n0"},
            {"-1\n0\n", "Check availability"},
            {"0\n0\n", "Check request"}
        };
        for (int index = 0; index < cases.length; index++) {
            InputStream originalInput = System.in;
            PrintStream originalOutput = System.out;
            ByteArrayOutputStream captured = new ByteArrayOutputStream();
            try (PrintStream capture = new PrintStream(captured, true, StandardCharsets.UTF_8)) {
                System.setIn(new ByteArrayInputStream(cases[index][0].getBytes(StandardCharsets.UTF_8)));
                System.setOut(capture);
                WorkshopBooking.main(new String[0]);
            } finally {
                System.setIn(originalInput);
                System.setOut(originalOutput);
            }
            String actual = captured.toString(StandardCharsets.UTF_8).replace("\r\n", "\n").trim();
            String expected = "Seats available:\nSeats requested:\n" + cases[index][1] + "\nCheck finished";
            if (!actual.equals(expected)) {
                System.out.println("NOT YET: case " + (index + 1));
                System.out.println("Input lines:\n" + cases[index][0].trim());
                System.out.println("Expected output:\n" + expected);
                System.out.println("Your output:\n" + (actual.isEmpty() ? "(no output)" : actual));
                System.exit(1);
            }
        }
        System.out.println("PASS: all 12 workshop cases match.");
        System.out.println("Now explain each repair and test a fresh requirement.");
    }
}
