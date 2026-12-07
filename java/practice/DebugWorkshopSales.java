import java.io.ByteArrayInputStream;
import java.nio.charset.StandardCharsets;

// Supplied debugger input, not learner-authored stream or array code.
// Compile beside the learner's WorkshopSales.java, then debug this launcher.
public class DebugWorkshopSales {
    public static void main(String[] args) {
        String lines = "1\n2\n1\n3\n0\n";
        System.setIn(new ByteArrayInputStream(lines.getBytes(StandardCharsets.UTF_8)));
        WorkshopSales.main(new String[0]);
    }
}
