import java.nio.charset.StandardCharsets;
import java.io.IOException;
import java.nio.file.Path;
import java.util.concurrent.TimeUnit;

// Supplied infrastructure; the assessed student program is StockReport.
public class CheckStockReport {
    public static void main(String[] args) throws Exception {
        long[][] totals = {{0, 2000000, 0}, {1, 2, 2}, {2000, 2000000, 4000000000L}};
        for (long[] values : totals) {
            if (StockReport.totalUnits((int) values[0], (int) values[1]) != values[2]) {
                System.out.println("NOT YET: totalUnits for " + values[0] + ", " + values[1]);
                System.exit(1);
            }
        }
        for (int flags = 0; flags <= 3; flags++) {
            for (int mask = 1; mask <= 2; mask++) {
                boolean expected = flags == 3 || flags == mask;
                if (StockReport.hasFlag(flags, mask) != expected) {
                    System.out.println("NOT YET: hasFlag for " + flags + ", " + mask);
                    System.exit(1);
                }
            }
        }
        String[][] cases = {
            {"Ada\n2000\n2000000\n0.25\n3\n", "Item:\nLots:\nUnits per lot:\nMass per unit:\nFlags:\nStock for: Ada\nUnits: 4000000000\nMass: 1000000000.00 kg\nFragile: true\nExpress: true\nReport finished"},
            {"Box\n0\n12\n0.5\n0\n", "Item:\nLots:\nUnits per lot:\nMass per unit:\nFlags:\nStock for: Box\nUnits: 0\nMass: 0.00 kg\nFragile: false\nExpress: false\nReport finished"},
            {"Box\n1\n2\n0.25\n1\n", "Item:\nLots:\nUnits per lot:\nMass per unit:\nFlags:\nStock for: Box\nUnits: 2\nMass: 0.50 kg\nFragile: true\nExpress: false\nReport finished"},
            {"Box\n1\n2\n0.25\n2\n", "Item:\nLots:\nUnits per lot:\nMass per unit:\nFlags:\nStock for: Box\nUnits: 2\nMass: 0.50 kg\nFragile: false\nExpress: true\nReport finished"},
            {"\n1\n1\n100\n0\n", "Item:\nLots:\nUnits per lot:\nMass per unit:\nFlags:\nStock for: \nUnits: 1\nMass: 100.00 kg\nFragile: false\nExpress: false\nReport finished"},
            {" Ada \n +2 \n 3 \n 0.5 \n 3 \n", "Item:\nLots:\nUnits per lot:\nMass per unit:\nFlags:\nStock for:  Ada \nUnits: 6\nMass: 3.00 kg\nFragile: true\nExpress: true\nReport finished"},
            {"Box\n2001\n-1\n101\n4\n", "Item:\nLots:\nUnits per lot:\nMass per unit:\nFlags:\nLots must be 0 to 2000\nReport finished"},
            {"Box\n-1\n2\n0.5\n0\n", "Item:\nLots:\nUnits per lot:\nMass per unit:\nFlags:\nLots must be 0 to 2000\nReport finished"},
            {"Box\n0\n2000001\n0.5\n0\n", "Item:\nLots:\nUnits per lot:\nMass per unit:\nFlags:\nUnits per lot must be 0 to 2000000\nReport finished"},
            {"Box\n0\n0\nNaN\n0\n", "Item:\nLots:\nUnits per lot:\nMass per unit:\nFlags:\nMass must be 0 to 100\nReport finished"},
            {"Box\n1\n2\n-0.5\n0\n", "Item:\nLots:\nUnits per lot:\nMass per unit:\nFlags:\nMass must be 0 to 100\nReport finished"},
            {"Box\n0\n0\n0\n4\n", "Item:\nLots:\nUnits per lot:\nMass per unit:\nFlags:\nFlags must be 0 to 3\nReport finished"}
        };
        String executable = System.getProperty("os.name").startsWith("Windows")
                ? "java.exe" : "java";
        String java = Path.of(System.getProperty("java.home"), "bin", executable).toString();
        for (int index = 0; index < cases.length; index++) {
            Process process = new ProcessBuilder(java, "-cp",
                    System.getProperty("java.class.path"), "StockReport")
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
                System.out.println("Check program flow and input reads.");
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
        System.out.println("PASS: helpers and all 12 stock report cases match.");
        System.out.println("Now explain the types, formatting and a fresh bound.");
    }
}
