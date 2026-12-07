import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Path;
import java.util.concurrent.TimeUnit;

// Supplied infrastructure: each case runs in a separate, time-limited process.
// Students are assessed on TimesTable, not on reproducing this checker.
public class CheckTimesTable {
    public static void main(String[] args) throws Exception {
        String[] sizes = {"1", "2", "3", "4", "5", "10", "11", "12", "0", "13", "-1", "7"};
        for (int index = 0; index < sizes.length; index++) {
            int size = Integer.parseInt(sizes[index]);
            String expected = "Table size:\n" + table(size) + "Table finished";
            String actual = run(sizes[index] + "\n", index);
            if (!actual.equals(expected)) {
                System.out.println("NOT YET: case " + (index + 1));
                System.out.println("Input line:\n" + sizes[index]);
                System.out.println("Expected output:\n" + expected);
                System.out.println("Your output:\n" + (actual.isEmpty() ? "(no output)" : actual));
                System.out.println("Each row has exactly one space between numbers and none at the end.");
                System.exit(1);
            }
        }
        System.out.println("PASS: all 12 table sizes match, including 0, 13 and the row edges.");
        System.out.println("Now explain how your row avoids a trailing space, and how many products size 12 prints.");
    }

    // The expected grid, built independently of the student's program.
    static String table(int size) {
        if (size < 1 || size > 12) {
            return "Check size\n";
        }
        StringBuilder text = new StringBuilder();
        for (int row = 1; row <= size; row++) {
            StringBuilder line = new StringBuilder();
            for (int column = 1; column <= size; column++) {
                line.append(line.length() == 0 ? "" : " ").append(row * column);
            }
            text.append(line).append('\n');
        }
        return text.toString();
    }

    static String run(String lines, int index) throws Exception {
        String executable = System.getProperty("os.name").startsWith("Windows") ? "java.exe" : "java";
        String java = Path.of(System.getProperty("java.home"), "bin", executable).toString();
        Process process = new ProcessBuilder(java, "-cp", System.getProperty("java.class.path"), "TimesTable")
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
