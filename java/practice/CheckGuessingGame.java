import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Path;
import java.util.concurrent.TimeUnit;

// Supplied infrastructure: each case runs in a separate, time-limited process with
// the secret number fixed (-Dsecret=N) so results are repeatable.
// Students are assessed on GuessingGame, not on reproducing this checker.
public class CheckGuessingGame {
    static final String G = "Guess:\n";

    public static void main(String[] args) throws Exception {
        String[][] cases = {
            {"42", "42\n", G + "Correct! Guesses used:\n1"},
            {"42", "50\n25\n42\n", G + "Lower\n" + G + "Higher\n" + G + "Correct! Guesses used:\n3"},
            {"1", "1\n", G + "Correct! Guesses used:\n1"},
            {"100", "50\n75\n88\n94\n97\n99\n100\n",
                G + "Higher\n" + G + "Higher\n" + G + "Higher\n" + G + "Higher\n" + G + "Higher\n" + G + "Higher\n" + G + "Correct! Guesses used:\n7"},
            {"42", "1\n1\n1\n1\n1\n1\n1\n",
                G + "Higher\n" + G + "Higher\n" + G + "Higher\n" + G + "Higher\n" + G + "Higher\n" + G + "Higher\n" + G + "Higher\nOut of guesses. The number was:\n42"},
            {"42", "0\n101\n42\n", G + "Out of range\n" + G + "Out of range\n" + G + "Correct! Guesses used:\n1"},
            {"37", "50\n25\n37\n", G + "Lower\n" + G + "Higher\n" + G + "Correct! Guesses used:\n3"},
            {"42", "-5\n42\n", G + "Out of range\n" + G + "Correct! Guesses used:\n1"},
            {"99", "100\n99\n", G + "Lower\n" + G + "Correct! Guesses used:\n2"},
            {"42", "1\n2\n3\n4\n5\n6\n42\n",
                G + "Higher\n" + G + "Higher\n" + G + "Higher\n" + G + "Higher\n" + G + "Higher\n" + G + "Higher\n" + G + "Correct! Guesses used:\n7"},
            {"42", "200\n100\n99\n98\n97\n96\n95\n94\n",
                G + "Out of range\n" + G + "Lower\n" + G + "Lower\n" + G + "Lower\n" + G + "Lower\n" + G + "Lower\n" + G + "Lower\n" + G + "Lower\nOut of guesses. The number was:\n42"},
            {"50", "50\n", G + "Correct! Guesses used:\n1"}
        };
        for (int index = 0; index < cases.length; index++) {
            String expected = "I am thinking of a number from 1 to 100.\n" + cases[index][2] + "\nGame finished";
            String actual = run(cases[index][0], cases[index][1], index);
            if (!actual.equals(expected)) {
                System.out.println("NOT YET: case " + (index + 1) + " (secret number " + cases[index][0] + ")");
                System.out.println("Input lines:\n" + cases[index][1].trim());
                System.out.println("Expected output:\n" + expected);
                System.out.println("Your output:\n" + (actual.isEmpty() ? "(no output)" : actual));
                System.exit(1);
            }
        }
        System.out.println("PASS: all 12 game cases match, including the 7-guess limit.");
        System.out.println("Now play it for real, and explain why halving always finds 1-100 within 7 guesses.");
    }

    static String run(String secret, String lines, int index) throws Exception {
        String executable = System.getProperty("os.name").startsWith("Windows") ? "java.exe" : "java";
        String java = Path.of(System.getProperty("java.home"), "bin", executable).toString();
        Process process = new ProcessBuilder(java, "-Dsecret=" + secret, "-cp", System.getProperty("java.class.path"), "GuessingGame")
                .redirectErrorStream(true).start();
        try (var studentInput = process.getOutputStream()) {
            studentInput.write(lines.getBytes(StandardCharsets.UTF_8));
        } catch (IOException endedEarly) {
            // A student program may exit before reading. Inspect its result below.
        }
        if (!process.waitFor(10, TimeUnit.SECONDS)) {
            process.destroyForcibly().waitFor();
            process.getInputStream().close();
            System.out.println("NOT YET: case " + (index + 1));
            System.out.println("The program did not finish within 10 seconds.");
            System.out.println("Check the loop stops on a correct guess and after 7 counted guesses.");
            System.exit(1);
        }
        try (var studentOutput = process.getInputStream()) {
            String text = new String(studentOutput.readNBytes(8192), StandardCharsets.UTF_8).replace("\r\n", "\n").trim();
            return process.exitValue() == 0 ? text : text + "\n(program ended with an error)";
        }
    }
}
