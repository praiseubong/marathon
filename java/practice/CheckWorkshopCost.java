import java.nio.charset.StandardCharsets;
import java.io.IOException;
import java.nio.file.Path;
import java.util.concurrent.TimeUnit;

// Supplied infrastructure: each case runs in a separate, time-limited process.
// Students are assessed on WorkshopCost, not on reproducing this checker.
public class CheckWorkshopCost {
    public static void main(String[] args) throws Exception {
        int[] seatInputs = {-1, 0, 1, 5, 6, 7};
        boolean[] seatExpected = {false, true, true, true, true, false};
        for (int i = 0; i < seatInputs.length; i++) {
            if (WorkshopCost.isValidSeats(seatInputs[i]) != seatExpected[i]) {
                System.out.println("NOT YET: isValidSeats for " + seatInputs[i]);
                System.exit(1);
            }
        }
        int[][] costs = {{0,20,0}, {2,5,10}, {6,20,120}, {1,1,1}, {3,4,12}};
        for (int[] values : costs) {
            if (WorkshopCost.totalCost(values[0], values[1]) != values[2]) {
                System.out.println("NOT YET: totalCost for " + values[0] + ", " + values[1]);
                System.exit(1);
            }
        }
        String[][] cases = {
            {"Ada\n2\n5\n", "Name:\nSeats:\nPrice per seat:\nBooking for: Ada\nCost: 10\nBooking finished"},
            {"Ben\n0\n20\n", "Name:\nSeats:\nPrice per seat:\nBooking for: Ben\nCost: 0\nBooking finished"},
            {"Ada\n6\n20\n", "Name:\nSeats:\nPrice per seat:\nBooking for: Ada\nCost: 120\nBooking finished"},
            {"Ada\n1\n1\n", "Name:\nSeats:\nPrice per seat:\nBooking for: Ada\nCost: 1\nBooking finished"},
            {"Ada\n-1\n5\n", "Name:\nSeats:\nPrice per seat:\nSeats must be 0 to 6\nBooking finished"},
            {"Ada\n7\n5\n", "Name:\nSeats:\nPrice per seat:\nSeats must be 0 to 6\nBooking finished"},
            {"Ada\n2\n0\n", "Name:\nSeats:\nPrice per seat:\nPrice must be 1 to 20\nBooking finished"},
            {"Ada\n2\n21\n", "Name:\nSeats:\nPrice per seat:\nPrice must be 1 to 20\nBooking finished"},
            {"Ada\n7\n0\n", "Name:\nSeats:\nPrice per seat:\nSeats must be 0 to 6\nBooking finished"},
            {"\n3\n4\n", "Name:\nSeats:\nPrice per seat:\nBooking for: \nCost: 12\nBooking finished"},
            {" Ada \n2\n5\n", "Name:\nSeats:\nPrice per seat:\nBooking for:  Ada \nCost: 10\nBooking finished"},
            {"Ada\n0\n1\n", "Name:\nSeats:\nPrice per seat:\nBooking for: Ada\nCost: 0\nBooking finished"}
        };
        String executable = System.getProperty("os.name").startsWith("Windows")
                ? "java.exe" : "java";
        String java = Path.of(System.getProperty("java.home"), "bin", executable).toString();
        for (int index = 0; index < cases.length; index++) {
            Process process = new ProcessBuilder(java, "-cp",
                    System.getProperty("java.class.path"), "WorkshopCost")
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
        System.out.println("PASS: helper checks and all 12 booking cases match.");
        System.out.println("Now explain the calls and test a fresh fee rule.");
    }
}
