import java.io.OutputStream;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;

// Run through GateChecks so every selected route has a process time limit.
public class CheckGateSignals {
    public static void main(String[] args) throws Exception {
        boolean retry = args.length == 1 && args[0].equals("retry-signals");
        int[] values = retry ? new int[]{1,4,6,8,12,16,18,24,36,48,60,72}
                             : new int[]{1,2,3,5,6,10,15,21,25,30,45,60};
        String[] expected = retry ? new String[]{"1","Four","Six","Four","FourSix","Four","Six","FourSix","FourSix","FourSix","FourSix","FourSix"}
                                  : new String[]{"1","2","Tri","Five","Tri","Five","TriFive","Tri","Five","TriFive","TriFive","TriFive"};
        for (int i=0; i<values.length; i++) {
            boolean[] printed = {false};
            PrintStream original = System.out;
            String actual;
            // Drop captured bytes after detecting them: memory use stays bounded.
            try (PrintStream capture = new PrintStream(new OutputStream() {
                public void write(int value) { printed[0] = true; }
            },true,StandardCharsets.UTF_8)) {
                System.setOut(capture);
                try { actual = retry ? RetrySignals.label(values[i]) : GateSignals.label(values[i]); }
                finally { System.setOut(original); }
            }
            if (printed[0] || !expected[i].equals(actual)) {
                System.out.println("NOT YET: value " + values[i] + "; expected " + expected[i] + ", got " + actual + "; return-only output must be empty.");
                System.exit(1);
            }
        }
        System.out.println("PASS: label behavior matches; explain overlap and a fresh value.");
    }
}
