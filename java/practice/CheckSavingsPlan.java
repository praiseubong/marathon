import java.nio.charset.StandardCharsets;
import java.io.IOException;
import java.nio.file.Path;
import java.util.concurrent.TimeUnit;

// Supplied infrastructure: each case runs in a separate, time-limited process.
// Students are assessed on SavingsPlan, not on reproducing this checker.
public class CheckSavingsPlan {
    public static void main(String[] args) throws Exception {
        String[][] cases = {
            {"0\n10\n", "Total saved:\n0"},
            {"1\n25\n", "Week:\n1\nSaved:\n25\nTotal saved:\n25"},
            {"3\n10\n", "Week:\n1\nSaved:\n10\nWeek:\n2\nSaved:\n20\nWeek:\n3\nSaved:\n30\nTotal saved:\n30"},
            {"5\n100\n", "Week:\n1\nSaved:\n100\nWeek:\n2\nSaved:\n200\nWeek:\n3\nSaved:\n300\nWeek:\n4\nSaved:\n400\nWeek:\n5\nSaved:\n500\nTotal saved:\n500"},
            {"-1\n10\n", "Check weeks"},
            {"6\n10\n", "Check weeks"},
            {"2\n0\n", "Week:\n1\nSaved:\n0\nWeek:\n2\nSaved:\n0\nTotal saved:\n0"},
            {"1\n100\n", "Week:\n1\nSaved:\n100\nTotal saved:\n100"},
            {"2\n-1\n", "Check deposit"},
            {"2\n101\n", "Check deposit"},
            {"-1\n101\n", "Check weeks"},
            {"0\n-1\n", "Check deposit"}
        };
        String executable = System.getProperty("os.name").startsWith("Windows")
                ? "java.exe" : "java";
        String java = Path.of(System.getProperty("java.home"), "bin", executable).toString();
        for (int index = 0; index < cases.length; index++) {
            Process process = new ProcessBuilder(java, "-cp",
                    System.getProperty("java.class.path"), "SavingsPlan")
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
            String expected = "Weeks to plan:\nWeekly deposit:\n" + cases[index][1] + "\nPlan finished";
            if (process.exitValue() != 0 || !actual.equals(expected)) {
                System.out.println("NOT YET: case " + (index + 1));
                System.out.println("Input lines:\n" + cases[index][0].trim());
                System.out.println("Expected output:\n" + expected);
                System.out.println("Your output:\n" + (actual.isEmpty() ? "(no output)" : actual));
                System.exit(1);
            }
        }
        System.out.println("PASS: all 12 savings plan cases match.");
        System.out.println("Now explain the header order, running total and a fresh limit.");
    }
}
