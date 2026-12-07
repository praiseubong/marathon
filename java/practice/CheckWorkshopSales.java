import java.nio.charset.StandardCharsets;
import java.io.IOException;
import java.nio.file.Path;
import java.util.concurrent.TimeUnit;

// Supplied infrastructure: each case runs in a separate, time-limited process.
// Students are assessed on WorkshopSales, not on reproducing this checker.
public class CheckWorkshopSales {
    public static void main(String[] args) throws Exception {
        String[][] cases = {
            {"0\n", "1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nTransactions: 0\nTickets: 0\nCredits: 0\nSales finished"},
            {"2\n2\n0\n", "1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nTransactions: 0\nTickets: 0\nCredits: 0\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nTransactions: 0\nTickets: 0\nCredits: 0\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nTransactions: 0\nTickets: 0\nCredits: 0\nSales finished"},
            {"1\n0\n0\n", "1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nQuantity:\nSale saved\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nTransactions: 1\nTickets: 0\nCredits: 0\nSales finished"},
            {"1\n5\n0\n", "1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nQuantity:\nSale saved\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nTransactions: 1\nTickets: 5\nCredits: 35\nSales finished"},
            {"1\n2\n2\n0\n", "1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nQuantity:\nSale saved\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nTransactions: 1\nTickets: 2\nCredits: 14\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nTransactions: 1\nTickets: 2\nCredits: 14\nSales finished"},
            {"1\n2\n1\n3\n0\n", "1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nQuantity:\nSale saved\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nQuantity:\nSale saved\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nTransactions: 2\nTickets: 5\nCredits: 35\nSales finished"},
            {"1\n-1\n1\n6\n1\n3\n0\n", "1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nQuantity:\nQuantity must be 0 to 5\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nQuantity:\nQuantity must be 0 to 5\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nQuantity:\nSale saved\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nTransactions: 1\nTickets: 3\nCredits: 21\nSales finished"},
            {"9\n2\n0\n", "1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nChoose 0, 1 or 2\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nTransactions: 0\nTickets: 0\nCredits: 0\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nTransactions: 0\nTickets: 0\nCredits: 0\nSales finished"},
            {"-1\n1\n1\n0\n", "1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nChoose 0, 1 or 2\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nQuantity:\nSale saved\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nTransactions: 1\nTickets: 1\nCredits: 7\nSales finished"},
            {"1\n5\n1\n0\n2\n1\n1\n0\n", "1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nQuantity:\nSale saved\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nQuantity:\nSale saved\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nTransactions: 2\nTickets: 5\nCredits: 35\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nQuantity:\nSale saved\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nTransactions: 3\nTickets: 6\nCredits: 42\nSales finished"},
            {"1\n1\n2\n2\n1\n4\n0\n", "1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nQuantity:\nSale saved\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nTransactions: 1\nTickets: 1\nCredits: 7\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nTransactions: 1\nTickets: 1\nCredits: 7\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nQuantity:\nSale saved\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nTransactions: 2\nTickets: 5\nCredits: 35\nSales finished"},
            {"1\n6\n9\n1\n5\n0\n", "1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nQuantity:\nQuantity must be 0 to 5\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nChoose 0, 1 or 2\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nQuantity:\nSale saved\n1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\nTransactions: 1\nTickets: 5\nCredits: 35\nSales finished"}
        };
        String executable = System.getProperty("os.name").startsWith("Windows")
                ? "java.exe" : "java";
        String java = Path.of(System.getProperty("java.home"), "bin", executable).toString();
        for (int index = 0; index < cases.length; index++) {
            Process process = new ProcessBuilder(java, "-cp",
                    System.getProperty("java.class.path"), "WorkshopSales")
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
        System.out.println("PASS: all 12 original sales sequences match.");
        System.out.println("Now explain your helpers, show debugger evidence and test a fresh fee rule.");
    }
}
