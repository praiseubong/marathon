import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Path;
import java.util.concurrent.TimeUnit;

// Supplied infrastructure: each case runs in a separate, time-limited process.
// Students are assessed on UnitConverter, not on reproducing this checker.
public class CheckUnitConverter {
    public static void main(String[] args) throws Exception {
        String[][] cases = {
            {"1\n125\n", "Amount:\nHours:\n2\nMinutes:\n5"},
            {"1\n0\n", "Amount:\nHours:\n0\nMinutes:\n0"},
            {"1\n59\n", "Amount:\nHours:\n0\nMinutes:\n59"},
            {"1\n60\n", "Amount:\nHours:\n1\nMinutes:\n0"},
            {"1\n100000\n", "Amount:\nHours:\n1666\nMinutes:\n40"},
            {"2\n250\n", "Amount:\nMetres:\n2\nCentimetres:\n50"},
            {"2\n99\n", "Amount:\nMetres:\n0\nCentimetres:\n99"},
            {"2\n100\n", "Amount:\nMetres:\n1\nCentimetres:\n0"},
            {"3\n", "Check choice"},
            {"0\n", "Check choice"},
            {"1\n-1\n", "Amount:\nCheck amount"},
            {"2\n100001\n", "Amount:\nCheck amount"}
        };
        for (int index = 0; index < cases.length; index++) {
            String expected = "Converter: 1 minutes to hours, 2 centimetres to metres\nChoice:\n"
                    + cases[index][1] + "\nConverter finished";
            String actual = run(cases[index][0], index);
            if (!actual.equals(expected)) {
                report(index, cases[index][0], expected, actual);
            }
        }
        System.out.println("PASS: all 12 converter cases match.");
        System.out.println("Now explain / and % for 100000 minutes, and add a third conversion of your own.");
    }

    static String run(String lines, int index) throws Exception {
        String executable = System.getProperty("os.name").startsWith("Windows") ? "java.exe" : "java";
        String java = Path.of(System.getProperty("java.home"), "bin", executable).toString();
        Process process = new ProcessBuilder(java, "-cp", System.getProperty("java.class.path"), "UnitConverter")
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

    static void report(int index, String lines, String expected, String actual) {
        System.out.println("NOT YET: case " + (index + 1));
        System.out.println("Input lines:\n" + lines.trim());
        System.out.println("Expected output:\n" + expected);
        System.out.println("Your output:\n" + (actual.isEmpty() ? "(no output)" : actual));
        System.exit(1);
    }
}
