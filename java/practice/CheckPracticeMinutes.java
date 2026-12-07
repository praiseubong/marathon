import java.nio.charset.StandardCharsets;
import java.io.IOException;
import java.nio.file.Path;
import java.util.concurrent.TimeUnit;

// Supplied infrastructure: each case runs in a separate, time-limited process.
// Students are assessed on PracticeMinutes, not on reproducing this checker.
public class CheckPracticeMinutes {
    public static void main(String[] args) throws Exception {
        String[][] cases = {
            {"0\n", "Total minutes:\n0"},
            {"1\n25\n", "Minutes practised:\nTotal minutes:\n25"},
            {"3\n10\n20\n30\n", "Minutes practised:\nMinutes practised:\nMinutes practised:\nTotal minutes:\n60"},
            {"5\n120\n120\n120\n120\n120\n", "Minutes practised:\nMinutes practised:\nMinutes practised:\nMinutes practised:\nMinutes practised:\nTotal minutes:\n600"},
            {"-1\n", "Check sessions"},
            {"6\n", "Check sessions"},
            {"1\n0\n", "Minutes practised:\nTotal minutes:\n0"},
            {"1\n120\n", "Minutes practised:\nTotal minutes:\n120"},
            {"1\n-1\n", "Minutes practised:\nSkipped invalid minutes\nTotal minutes:\n0"},
            {"1\n121\n", "Minutes practised:\nSkipped invalid minutes\nTotal minutes:\n0"},
            {"3\n-1\n15\n121\n", "Minutes practised:\nSkipped invalid minutes\nMinutes practised:\nMinutes practised:\nSkipped invalid minutes\nTotal minutes:\n15"},
            {"2\n-5\n130\n", "Minutes practised:\nSkipped invalid minutes\nMinutes practised:\nSkipped invalid minutes\nTotal minutes:\n0"}
        };
        String executable = System.getProperty("os.name").startsWith("Windows")
                ? "java.exe" : "java";
        String java = Path.of(System.getProperty("java.home"), "bin", executable).toString();
        for (int index = 0; index < cases.length; index++) {
            Process process = new ProcessBuilder(java, "-cp",
                    System.getProperty("java.class.path"), "PracticeMinutes")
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
            String expected = "Sessions to record:\n" + cases[index][1] + "\nPractice finished";
            if (process.exitValue() != 0 || !actual.equals(expected)) {
                System.out.println("NOT YET: case " + (index + 1));
                System.out.println("Input lines:\n" + cases[index][0].trim());
                System.out.println("Expected output:\n" + expected);
                System.out.println("Your output:\n" + (actual.isEmpty() ? "(no output)" : actual));
                System.exit(1);
            }
        }
        System.out.println("PASS: all 12 practice minutes cases match.");
        System.out.println("Now explain progress, skipped inputs and a fresh limit.");
    }
}
