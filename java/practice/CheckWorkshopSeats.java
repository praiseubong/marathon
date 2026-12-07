import java.nio.charset.StandardCharsets;
import java.io.IOException;
import java.nio.file.Path;
import java.util.concurrent.TimeUnit;

// Supplied infrastructure: each case runs in a separate, time-limited process.
// Students are assessed on PracticeLog, not on reproducing this checker.
public class CheckWorkshopSeats {
    public static void main(String[] args) throws Exception {
        String[][] cases = {
            {"2\n3\n0\n3\n", "Rows:\nSeats per row:\nUnavailable seat (0 for none):\nMaximum per row:\nRow 1\nSeat 1\nSeat 2\nSeat 3\nAssigned: 3\nRow 2\nSeat 1\nSeat 2\nSeat 3\nAssigned: 3\nTotal assigned: 6\nPlan finished"},
            {"0\n4\n2\n2\n", "Rows:\nSeats per row:\nUnavailable seat (0 for none):\nMaximum per row:\nTotal assigned: 0\nPlan finished"},
            {"2\n0\n0\n3\n", "Rows:\nSeats per row:\nUnavailable seat (0 for none):\nMaximum per row:\nRow 1\nAssigned: 0\nRow 2\nAssigned: 0\nTotal assigned: 0\nPlan finished"},
            {"2\n4\n2\n2\n", "Rows:\nSeats per row:\nUnavailable seat (0 for none):\nMaximum per row:\nRow 1\nSeat 1\nSeat 3\nAssigned: 2\nRow 2\nSeat 1\nSeat 3\nAssigned: 2\nTotal assigned: 4\nPlan finished"},
            {"2\n4\n2\n0\n", "Rows:\nSeats per row:\nUnavailable seat (0 for none):\nMaximum per row:\nRow 1\nAssigned: 0\nRow 2\nAssigned: 0\nTotal assigned: 0\nPlan finished"},
            {"3\n4\n0\n4\n", "Rows:\nSeats per row:\nUnavailable seat (0 for none):\nMaximum per row:\nRow 1\nSeat 1\nSeat 2\nSeat 3\nSeat 4\nAssigned: 4\nRow 2\nSeat 1\nSeat 2\nSeat 3\nSeat 4\nAssigned: 4\nRow 3\nSeat 1\nSeat 2\nSeat 3\nSeat 4\nAssigned: 4\nTotal assigned: 12\nPlan finished"},
            {"1\n1\n1\n4\n", "Rows:\nSeats per row:\nUnavailable seat (0 for none):\nMaximum per row:\nRow 1\nAssigned: 0\nTotal assigned: 0\nPlan finished"},
            {"1\n3\n4\n4\n", "Rows:\nSeats per row:\nUnavailable seat (0 for none):\nMaximum per row:\nRow 1\nSeat 1\nSeat 2\nSeat 3\nAssigned: 3\nTotal assigned: 3\nPlan finished"},
            {"1\n4\n1\n2\n", "Rows:\nSeats per row:\nUnavailable seat (0 for none):\nMaximum per row:\nRow 1\nSeat 2\nSeat 3\nAssigned: 2\nTotal assigned: 2\nPlan finished"},
            {"1\n4\n4\n4\n", "Rows:\nSeats per row:\nUnavailable seat (0 for none):\nMaximum per row:\nRow 1\nSeat 1\nSeat 2\nSeat 3\nAssigned: 3\nTotal assigned: 3\nPlan finished"},
            {"-1\n3\n0\n3\n", "Rows:\nSeats per row:\nUnavailable seat (0 for none):\nMaximum per row:\nCheck plan\nPlan finished"},
            {"2\n4\n0\n5\n", "Rows:\nSeats per row:\nUnavailable seat (0 for none):\nMaximum per row:\nCheck plan\nPlan finished"}
        };
        String executable = System.getProperty("os.name").startsWith("Windows")
                ? "java.exe" : "java";
        String java = Path.of(System.getProperty("java.home"), "bin", executable).toString();
        for (int index = 0; index < cases.length; index++) {
            Process process = new ProcessBuilder(java, "-cp",
                    System.getProperty("java.class.path"), "WorkshopSeats")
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
        System.out.println("PASS: all 12 workshop seating cases match.");
        System.out.println("Now explain both counters, inner loop control and a fresh seating rule.");
    }
}
