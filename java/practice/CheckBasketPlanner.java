import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;

// Supplied checker: feeds input automatically and compares the original output.
public class CheckBasketPlanner {
    public static void main(String[] args) {
        InputStream originalInput = System.in;
        PrintStream originalOutput = System.out;
        ByteArrayOutputStream captured = new ByteArrayOutputStream();
        try (PrintStream capture = new PrintStream(captured, true, StandardCharsets.UTF_8)) {
            System.setIn(new ByteArrayInputStream("Red apples\n17\n5\n".getBytes(StandardCharsets.UTF_8)));
            System.setOut(capture);
            BasketPlanner.main(new String[0]);
        } finally {
            System.setIn(originalInput);
            System.setOut(originalOutput);
        }
        String actual = captured.toString(StandardCharsets.UTF_8).replace("\r\n", "\n").trim();
        String expected = "Fruit label:\nNumber of fruit:\nFruit per basket:\nBasket plan:\nRed apples\n3\n2";
        if (actual.equals(expected)) {
            System.out.println("PASS: prompts, label and basket results match.");
            System.out.println("Now run fresh inputs and explain each read and parse.");
        } else {
            System.out.println("NOT YET. Expected output:\n" + expected);
            System.out.println("Your output:\n" + (actual.isEmpty() ? "(no output)" : actual));
            System.out.println("Check prompt order, parsing and the two calculations.");
            System.exit(1);
        }
    }
}
