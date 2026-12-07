import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Path;
import java.util.concurrent.TimeUnit;

// Supplied infrastructure; students own the programs and selected label method.
public class GateChecks {
    public static void main(String[] args) throws Exception {
        String route = args.length == 1 ? args[0] : "";
        String[][] cases;
        String target;
        if (route.equals("sessions")) {
            target = "SessionAudit";
            cases = new String[][] {
            {"Ada\n3\n90\n0\n40\n", "Organiser:\nRecords:\nMinutes:\nMinutes:\nMinutes:\nSession report:\nAda\nTotal minutes: 130\nPositive entries: 2\nAverage: 43.33\nPeak: 90\nReport finished\n"},
            {"Mina\n0\n", "Organiser:\nRecords:\nSession report:\nMina\nTotal minutes: 0\nPositive entries: 0\nAverage: 0.00\nPeak: 0\nReport finished\n"},
            {"Ada\n-1\n", "Organiser:\nRecords:\nCheck records\nReport finished\n"},
            {"Ada\n6\n", "Organiser:\nRecords:\nCheck records\nReport finished\n"},
            {" Ada \n2\n-1\n91\n15\n0\n", "Organiser:\nRecords:\nMinutes:\nCheck minutes\nMinutes:\nCheck minutes\nMinutes:\nMinutes:\nSession report:\n Ada \nTotal minutes: 15\nPositive entries: 1\nAverage: 7.50\nPeak: 15\nReport finished\n"},
            {"\n5\n1\n39\n40\n90\n0\n", "Organiser:\nRecords:\nMinutes:\nMinutes:\nMinutes:\nMinutes:\nMinutes:\nSession report:\n\nTotal minutes: 170\nPositive entries: 4\nAverage: 34.00\nPeak: 90\nReport finished\n"},
            {"Mina\n1\n90\n", "Organiser:\nRecords:\nMinutes:\nSession report:\nMina\nTotal minutes: 90\nPositive entries: 1\nAverage: 90.00\nPeak: 90\nReport finished\n"},
            {"Tobi\n1\n0\n", "Organiser:\nRecords:\nMinutes:\nSession report:\nTobi\nTotal minutes: 0\nPositive entries: 0\nAverage: 0.00\nPeak: 0\nReport finished\n"}
            };
        } else if (route.equals("parcels")) {
            target = "ParcelAudit";
            cases = new String[][] {
            {"Ada\n3\n80\n0\n40\n", "Sender:\nRecords:\nWeight:\nWeight:\nWeight:\nParcel report:\nAda\nTotal weight: 120\nLight parcels: 1\nAverage: 40.00\nPeak: 80\nReport finished\n"},
            {"Mina\n0\n", "Sender:\nRecords:\nParcel report:\nMina\nTotal weight: 0\nLight parcels: 0\nAverage: 0.00\nPeak: 0\nReport finished\n"},
            {"Ada\n-1\n", "Sender:\nRecords:\nCheck records\nReport finished\n"},
            {"Ada\n6\n", "Sender:\nRecords:\nCheck records\nReport finished\n"},
            {" Ada \n2\n-1\n81\n15\n0\n", "Sender:\nRecords:\nWeight:\nCheck weight\nWeight:\nCheck weight\nWeight:\nWeight:\nParcel report:\n Ada \nTotal weight: 15\nLight parcels: 2\nAverage: 7.50\nPeak: 15\nReport finished\n"},
            {"\n5\n1\n39\n40\n80\n0\n", "Sender:\nRecords:\nWeight:\nWeight:\nWeight:\nWeight:\nWeight:\nParcel report:\n\nTotal weight: 160\nLight parcels: 3\nAverage: 32.00\nPeak: 80\nReport finished\n"},
            {"Mina\n1\n80\n", "Sender:\nRecords:\nWeight:\nParcel report:\nMina\nTotal weight: 80\nLight parcels: 0\nAverage: 80.00\nPeak: 80\nReport finished\n"},
            {"Tobi\n1\n0\n", "Sender:\nRecords:\nWeight:\nParcel report:\nTobi\nTotal weight: 0\nLight parcels: 1\nAverage: 0.00\nPeak: 0\nReport finished\n"}
            };
        } else if (route.equals("signals") || route.equals("retry-signals")) {
            target = "CheckGateSignals";
            cases = new String[][] {{"", "PASS: label behavior matches; explain overlap and a fresh value.\n"}};
        } else {
            System.out.println("Use sessions, parcels, signals or retry-signals.");
            System.exit(2);
            return;
        }
        String executable = System.getProperty("os.name").startsWith("Windows") ? "java.exe" : "java";
        String java = Path.of(System.getProperty("java.home"), "bin", executable).toString();
        for (int index=0; index<cases.length; index++) {
            ProcessBuilder launch = new ProcessBuilder(java, "-cp", System.getProperty("java.class.path"), target);
            if (target.equals("CheckGateSignals")) launch.command().add(route);
            Process process = launch.redirectErrorStream(true).start();
            try (var input = process.getOutputStream()) {
                input.write(cases[index][0].getBytes(StandardCharsets.UTF_8));
            } catch (IOException endedEarly) { /* Inspect early exit below. */ }
            if (!process.waitFor(10, TimeUnit.SECONDS)) {
                process.destroyForcibly().waitFor();
                process.getInputStream().close();
                System.out.println("NOT YET: timed out; inspect reads/progress or excessive output.");
                System.exit(1);
            }
            byte[] bytes;
            try (var output = process.getInputStream()) { bytes = output.readNBytes(8193); }
            String actual = new String(bytes,StandardCharsets.UTF_8).replace("\r\n","\n");
            if (process.exitValue()!=0 || bytes.length>8192 || !actual.equals(cases[index][1])) {
                System.out.println("NOT YET: case " + (index+1));
                System.out.println("Expected:\n" + cases[index][1]);
                System.out.println("Actual:\n" + actual);
                System.exit(1);
            }
        }
        System.out.println("PASS: " + route + " behavior matches; source inspection and fresh explanation still required.");
    }
}
