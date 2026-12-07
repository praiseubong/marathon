import java.nio.charset.StandardCharsets;
import java.io.IOException;
import java.nio.file.Path;
import java.util.concurrent.TimeUnit;

// Supplied infrastructure; assessed student code is TicketMenu.
public class CheckTicketMenu {
    public static void main(String[] args) throws Exception {
        int[] choices = {0, 1, 2, 3, -1, Integer.MAX_VALUE};
        int[] prices = {0, 6, 4, 0, 0, 0};
        for (int i = 0; i < choices.length; i++) {
            if (TicketMenu.ticketPrice(choices[i]) != prices[i]) {
                System.out.println("NOT YET: ticketPrice for " + choices[i]);
                System.exit(1);
            }
        }
        int[] counts = {0, 1, 2, 100};
        for (int count : counts) {
            String expected = count == 1 ? "First ticket" : "Another ticket";
            if (!expected.equals(TicketMenu.ticketLabel(count))) {
                System.out.println("NOT YET: ticketLabel for " + count);
                System.exit(1);
            }
        }
        String[][] cases = {
            {"0\n", "Choice (1=standard, 2=student, 3=summary, 0=finish):\nFinished"},
            {"3\n0\n", "Choice (1=standard, 2=student, 3=summary, 0=finish):\nTickets: 0\nCredits: 0\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nFinished"},
            {"1\n3\n0\n", "Choice (1=standard, 2=student, 3=summary, 0=finish):\nFirst ticket\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nTickets: 1\nCredits: 6\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nFinished"},
            {"2\n3\n0\n", "Choice (1=standard, 2=student, 3=summary, 0=finish):\nFirst ticket\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nTickets: 1\nCredits: 4\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nFinished"},
            {"1\n2\n3\n0\n", "Choice (1=standard, 2=student, 3=summary, 0=finish):\nFirst ticket\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nAnother ticket\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nTickets: 2\nCredits: 10\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nFinished"},
            {"2\n1\n3\n3\n0\n", "Choice (1=standard, 2=student, 3=summary, 0=finish):\nFirst ticket\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nAnother ticket\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nTickets: 2\nCredits: 10\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nTickets: 2\nCredits: 10\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nFinished"},
            {"9\n3\n0\n", "Choice (1=standard, 2=student, 3=summary, 0=finish):\nCheck choice\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nTickets: 0\nCredits: 0\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nFinished"},
            {"-1\n1\n3\n0\n", "Choice (1=standard, 2=student, 3=summary, 0=finish):\nCheck choice\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nFirst ticket\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nTickets: 1\nCredits: 6\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nFinished"},
            {"1\n9\n2\n3\n0\n", "Choice (1=standard, 2=student, 3=summary, 0=finish):\nFirst ticket\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nCheck choice\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nAnother ticket\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nTickets: 2\nCredits: 10\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nFinished"},
            {"3\n1\n3\n2\n3\n0\n", "Choice (1=standard, 2=student, 3=summary, 0=finish):\nTickets: 0\nCredits: 0\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nFirst ticket\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nTickets: 1\nCredits: 6\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nAnother ticket\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nTickets: 2\nCredits: 10\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nFinished"},
            {"2147483647\n-2147483648\n3\n0\n", "Choice (1=standard, 2=student, 3=summary, 0=finish):\nCheck choice\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nCheck choice\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nTickets: 0\nCredits: 0\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nFinished"},
            {"2\n2\n2\n3\n0\n", "Choice (1=standard, 2=student, 3=summary, 0=finish):\nFirst ticket\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nAnother ticket\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nAnother ticket\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nTickets: 3\nCredits: 12\nChoice (1=standard, 2=student, 3=summary, 0=finish):\nFinished"}
        };
        String executable = System.getProperty("os.name").startsWith("Windows")
                ? "java.exe" : "java";
        String java = Path.of(System.getProperty("java.home"), "bin", executable).toString();
        for (int index = 0; index < cases.length; index++) {
            Process process = new ProcessBuilder(java, "-cp",
                    System.getProperty("java.class.path"), "TicketMenu")
                    .redirectErrorStream(true).start();
            try (var studentInput = process.getOutputStream()) {
                studentInput.write(cases[index][0].getBytes(StandardCharsets.UTF_8));
            } catch (IOException endedEarly) {
                // A student program may exit before reading. Inspect its result below.
            }
            if (!process.waitFor(10, TimeUnit.SECONDS)) {
                process.destroyForcibly().waitFor();
                process.getInputStream().close();
                System.out.println("NOT YET: case " + (index + 1));
                System.out.println("The program did not finish within 10 seconds.");
                System.out.println("Check the loop condition, counter update and input reads.");
                System.exit(1);
            }
            // Read a bounded amount only after exit; excessive output also times out.
            String actual;
            try (var studentOutput = process.getInputStream()) {
                actual = new String(studentOutput.readNBytes(8192), StandardCharsets.UTF_8)
                        .replace("\r\n", "\n").trim();
            }
            String expected = cases[index][1];
            if (process.exitValue() != 0 || !actual.equals(expected)) {
                System.out.println("NOT YET: case " + (index + 1));
                System.out.println("Input lines:\n" + cases[index][0].trim());
                System.out.println("Expected output:\n" + expected);
                System.out.println("Your output:\n" + (actual.isEmpty() ? "(no output)" : actual));
                System.exit(1);
            }
        }
        System.out.println("PASS: helpers and all 12 ticket sequences match.");
        System.out.println("Now explain your choices and test a fresh price rule.");
    }
}
