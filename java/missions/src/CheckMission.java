import java.io.ByteArrayOutputStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Base64;
import java.util.concurrent.TimeUnit;

// Supplied checker infrastructure. Implement the MissionXX class, not this file.
public class CheckMission {
    private static String normalise(String text) {
        return text.replace("\r\n", "\n").replace("\r", "\n").stripTrailing();
    }

    public static void main(String[] args) throws Exception {
        if (args.length != 1 || !args[0].matches("Mission[0-9]{2}")) {
            System.out.println("Usage: java -cp out CheckMission Mission03");
            System.exit(1);
        }
        Path tests = Path.of("mission-tests.tsv");
        if (!Files.isRegularFile(tests)) {
            System.out.println("Put mission-tests.tsv in the project root and run the checker from that folder.");
            System.exit(1);
        }
        String executable = System.getProperty("os.name").startsWith("Windows") ? "java.exe" : "java";
        String java = Path.of(System.getProperty("java.home"), "bin", executable).toString();
        int count = 0;
        for (String line : Files.readAllLines(tests, StandardCharsets.UTF_8)) {
            if (line.startsWith("#") || line.isBlank()) continue;
            String[] fields = line.split("\t", -1);
            if (fields.length != 3) throw new IllegalArgumentException("Invalid mission-tests.tsv row");
            if (!fields[0].equals(args[0])) continue;
            count++;
            byte[] input = Base64.getDecoder().decode(fields[1]);
            String expected = new String(Base64.getDecoder().decode(fields[2]), StandardCharsets.UTF_8);
            Process process = new ProcessBuilder(java, "-Duser.language=en", "-Duser.country=US",
                    "-cp", System.getProperty("java.class.path"), args[0]).redirectErrorStream(true).start();
            ByteArrayOutputStream captured = new ByteArrayOutputStream();
            Thread reader = new Thread(() -> {
                try (var stream = process.getInputStream()) {
                    byte[] buffer = new byte[1024];
                    int received;
                    while ((received = stream.read(buffer)) != -1) {
                        if (captured.size() + received > 65536) {
                            process.destroyForcibly();
                            break;
                        }
                        captured.write(buffer, 0, received);
                    }
                } catch (java.io.IOException ignored) {
                    // A timeout or excessive-output stop may close the stream.
                }
            });
            reader.start();
            try (var stream = process.getOutputStream()) { stream.write(input); }
            if (!process.waitFor(10, TimeUnit.SECONDS)) {
                process.destroyForcibly().waitFor();
                reader.join(2000);
                System.out.println("NOT YET: case " + count + " did not stop within ten seconds.");
                System.exit(1);
            }
            reader.join(2000);
            String actual = captured.toString(StandardCharsets.UTF_8);
            if (reader.isAlive() || process.exitValue() != 0 || !normalise(actual).equals(normalise(expected))) {
                System.out.println("NOT YET: case " + count);
                System.out.println("Expected:\n" + expected);
                System.out.println("Actual:\n" + actual);
                System.exit(1);
            }
        }
        if (count == 0) {
            System.out.println("No cases found for " + args[0] + ". Check the class name and test file.");
            System.exit(1);
        }
        System.out.println("PASS: " + count + " cases match for " + args[0] + ".");
        System.out.println("Now explain your code and try the remix. Output alone does not prove understanding.");
    }
}
