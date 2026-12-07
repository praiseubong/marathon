import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Path;
import java.util.concurrent.TimeUnit;

// Supplied infrastructure: each case runs in a separate, time-limited process.
// Students are assessed on GradeCalculator, not on reproducing this checker.
public class CheckGradeCalculator {
    public static void main(String[] args) throws Exception {
        // Each grade band is tested at its edge and one point below it.
        String[][] cases = {
            {"70\n70\n70\n", "210", "70", "A"},
            {"70\n70\n69\n", "209", "69", "B"},
            {"60\n60\n60\n", "180", "60", "B"},
            {"59\n60\n60\n", "179", "59", "C"},
            {"50\n50\n50\n", "150", "50", "C"},
            {"45\n45\n45\n", "135", "45", "D"},
            {"44\n45\n45\n", "134", "44", "E"},
            {"40\n40\n40\n", "120", "40", "E"},
            {"39\n40\n40\n", "119", "39", "F"},
            {"100\n100\n100\n", "300", "100", "A"},
            {"0\n0\n0\n", "0", "0", "F"},
            {"101\n50\n50\n", null, null, null},
            {"50\n-1\n50\n", null, null, null}
        };
        for (int index = 0; index < cases.length; index++) {
            String body = cases[index][1] == null ? "Check scores"
                    : "Total:\n" + cases[index][1] + "\nAverage:\n" + cases[index][2] + "\nGrade:\n" + cases[index][3];
            String expected = "Score 1:\nScore 2:\nScore 3:\n" + body + "\nGrades finished";
            String actual = run(cases[index][0], index);
            if (!actual.equals(expected)) {
                System.out.println("NOT YET: case " + (index + 1));
                System.out.println("Input lines:\n" + cases[index][0].trim());
                System.out.println("Expected output:\n" + expected);
                System.out.println("Your output:\n" + (actual.isEmpty() ? "(no output)" : actual));
                System.exit(1);
            }
        }
        System.out.println("PASS: all 13 grade cases match, including every band edge.");
        System.out.println("Now explain why 70, 70, 69 earns a B, and test a band edge of your own.");
    }

    static String run(String lines, int index) throws Exception {
        String executable = System.getProperty("os.name").startsWith("Windows") ? "java.exe" : "java";
        String java = Path.of(System.getProperty("java.home"), "bin", executable).toString();
        Process process = new ProcessBuilder(java, "-cp", System.getProperty("java.class.path"), "GradeCalculator")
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
            System.exit(1);
        }
        try (var studentOutput = process.getInputStream()) {
            String text = new String(studentOutput.readNBytes(8192), StandardCharsets.UTF_8).replace("\r\n", "\n").trim();
            return process.exitValue() == 0 ? text : text + "\n(program ended with an error)";
        }
    }
}
