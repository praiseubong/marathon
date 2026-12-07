import java.nio.charset.StandardCharsets;
import java.io.IOException;
import java.nio.file.Path;
import java.util.concurrent.TimeUnit;

// Supplied infrastructure: each case runs in a separate, time-limited process.
// Students are assessed on PracticeLog, not on reproducing this checker.
public class CheckPracticeLog {
    public static void main(String[] args) throws Exception {
        String[][] cases = {
            {"-1\n", "Minutes (-1 to finish):\nAccepted entries:\n0\nTotal minutes:\n0\nLog finished"},
            {"0\n-1\n", "Minutes (-1 to finish):\nMinutes (-1 to finish):\nAccepted entries:\n1\nTotal minutes:\n0\nLog finished"},
            {"25\n-1\n", "Minutes (-1 to finish):\nMinutes (-1 to finish):\nAccepted entries:\n1\nTotal minutes:\n25\nLog finished"},
            {"10\n20\n30\n-1\n", "Minutes (-1 to finish):\nMinutes (-1 to finish):\nMinutes (-1 to finish):\nMinutes (-1 to finish):\nAccepted entries:\n3\nTotal minutes:\n60\nLog finished"},
            {"120\n-1\n", "Minutes (-1 to finish):\nMinutes (-1 to finish):\nAccepted entries:\n1\nTotal minutes:\n120\nLog finished"},
            {"-2\n-1\n", "Minutes (-1 to finish):\nCheck minutes\nMinutes (-1 to finish):\nAccepted entries:\n0\nTotal minutes:\n0\nLog finished"},
            {"121\n-1\n", "Minutes (-1 to finish):\nCheck minutes\nMinutes (-1 to finish):\nAccepted entries:\n0\nTotal minutes:\n0\nLog finished"},
            {"-2\n0\n15\n121\n120\n-1\n", "Minutes (-1 to finish):\nCheck minutes\nMinutes (-1 to finish):\nMinutes (-1 to finish):\nMinutes (-1 to finish):\nCheck minutes\nMinutes (-1 to finish):\nMinutes (-1 to finish):\nAccepted entries:\n3\nTotal minutes:\n135\nLog finished"},
            {"-2\n999\n-1\n", "Minutes (-1 to finish):\nCheck minutes\nMinutes (-1 to finish):\nCheck minutes\nMinutes (-1 to finish):\nAccepted entries:\n0\nTotal minutes:\n0\nLog finished"},
            {"0\n1\n119\n120\n-1\n", "Minutes (-1 to finish):\nMinutes (-1 to finish):\nMinutes (-1 to finish):\nMinutes (-1 to finish):\nMinutes (-1 to finish):\nAccepted entries:\n4\nTotal minutes:\n240\nLog finished"},
            {"5\n5\n-1\n", "Minutes (-1 to finish):\nMinutes (-1 to finish):\nMinutes (-1 to finish):\nAccepted entries:\n2\nTotal minutes:\n10\nLog finished"},
            {"25\n-1\n80\n", "Minutes (-1 to finish):\nMinutes (-1 to finish):\nAccepted entries:\n1\nTotal minutes:\n25\nLog finished"}
        };
        String executable = System.getProperty("os.name").startsWith("Windows")
                ? "java.exe" : "java";
        String java = Path.of(System.getProperty("java.home"), "bin", executable).toString();
        for (int index = 0; index < cases.length; index++) {
            Process process = new ProcessBuilder(java, "-cp",
                    System.getProperty("java.class.path"), "PracticeLog")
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
        System.out.println("PASS: all 12 practice log cases match.");
        System.out.println("Now explain the stop value, rejected inputs and a fresh stopping rule.");
    }
}
