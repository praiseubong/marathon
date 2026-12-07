import java.io.ByteArrayOutputStream;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Path;
import java.util.concurrent.TimeUnit;

// Supplied checker infrastructure. Students implement AlgorithmTasks only.
public class CheckAlgorithms {
    private static void expect(String label, Object actual, Object expected) {
        if (!expected.equals(actual)) {
            throw new AssertionError(label + ": expected " + expected + ", got " + actual);
        }
    }

    private static void group(int number) throws Exception {
        switch (number) {
            case 1 -> {
                int[][] cases = {{0,0},{1,1},{2,3},{10,55},{1000,500500}};
                for (int[] c : cases) expect("sumThrough(" + c[0] + ")",
                        AlgorithmTasks.sumThrough(c[0]), c[1]);
            }
            case 2, 3 -> {
                int[][] cases = {{-8,-2,-5,-8,-2},{-2,-8,-5,-8,-2},
                        {-2,-5,-8,-8,-2},{5,5,5,5,5},{-1000,0,1000,-1000,1000},
                        {9,2,3,2,9},{2,9,3,2,9},{2,3,9,2,9}};
                for (int[] c : cases) {
                    int actual = number == 2
                            ? AlgorithmTasks.minimumOfThree(c[0],c[1],c[2])
                            : AlgorithmTasks.maximumOfThree(c[0],c[1],c[2]);
                    expect("extreme for " + c[0] + "," + c[1] + "," + c[2],
                            actual, c[number == 2 ? 3 : 4]);
                }
            }
            case 4 -> {
                int[] values = {1,2,4,6,8,12,24,60};
                String[] results = {"1","2","Four","Six","Four","FourSix",
                        "FourSix","FourSix"};
                for (int i=0; i<values.length; i++) expect("eventLabel("+values[i]+")",
                        AlgorithmTasks.eventLabel(values[i]), results[i]);
            }
            case 5, 6 -> {
                int[][] cases = {{0,0,1},{5,5,1},{10,1,2},{100,1,3},
                        {9070,16,4},{100000,1,6},{999999,54,6}};
                for (int[] c : cases) expect("digits for "+c[0], number == 5
                        ? AlgorithmTasks.digitSum(c[0]) : AlgorithmTasks.digitCount(c[0]),
                        c[number == 5 ? 1 : 2]);
            }
            case 7 -> {
                int[][] cases = {{0,1},{1,1},{2,2},{5,120},{10,3628800},{12,479001600}};
                for (int[] c : cases) expect("factorial("+c[0]+")",
                        AlgorithmTasks.factorial(c[0]), c[1]);
            }
            case 8 -> {
                int[] values = {0,1,2,3,4,25,49,97,121,9973,10000};
                boolean[] results = {false,false,true,true,false,false,false,true,
                        false,true,false};
                for (int i=0; i<values.length; i++) expect("isPrime("+values[i]+")",
                        AlgorithmTasks.isPrime(values[i]), results[i]);
            }
            case 9 -> {
                int[][] cases = {{0,0,0},{0,12,12},{12,0,12},{18,12,6},
                        {12,18,6},{7,5,1},{10000,2500,2500},{9999,10000,1}};
                for (int[] c : cases) expect("gcd("+c[0]+","+c[1]+")",
                        AlgorithmTasks.gcd(c[0],c[1]), c[2]);
            }
            case 10 -> {
                int[][] cases = {{0,3,6},{3,0,6},{3,3,6},{6,6,12},
                        {6,6,36},{2,3,4},{2,2,3},{6,6,1}};
                String[] results = {"none","none","2,3","2,6","6,6","2,2",
                        "none","1,1"};
                for (int i=0; i<cases.length; i++) expect("firstPair case "+(i+1),
                        AlgorithmTasks.firstPair(cases[i][0],cases[i][1],cases[i][2]),
                        results[i]);
            }
            case 11 -> {
                int[] rows = {0,1,3,6};
                String[] results = {"","1\n","1\n12\n123\n",
                        "1\n12\n123\n1234\n12345\n123456\n"};
                for (int i=0; i<rows.length; i++) {
                    PrintStream original = System.out;
                    ByteArrayOutputStream output = new ByteArrayOutputStream();
                    try (PrintStream capture = new PrintStream(output,true,StandardCharsets.UTF_8)) {
                        System.setOut(capture);
                        try { AlgorithmTasks.printStairs(rows[i]); }
                        finally { System.setOut(original); }
                    }
                    expect("printStairs("+rows[i]+")",
                            output.toString(StandardCharsets.UTF_8).replace("\r\n","\n"),
                            results[i]);
                }
            }
            case 12 -> {
                for (int limit=0; limit<=20; limit++) {
                    expect("sequential visits for "+limit,
                            AlgorithmTasks.bodyVisits(limit,false), 2*limit);
                    expect("nested visits for "+limit,
                            AlgorithmTasks.bodyVisits(limit,true), limit*limit);
                }
            }
            default -> throw new AssertionError("Unknown group");
        }
    }

    public static void main(String[] args) throws Exception {
        if (args.length == 1) {
            group(Integer.parseInt(args[0]));
            System.out.println("GROUP PASS");
            return;
        }
        String executable = System.getProperty("os.name").startsWith("Windows")
                ? "java.exe" : "java";
        String java = Path.of(System.getProperty("java.home"),"bin",executable).toString();
        for (int number=1; number<=12; number++) {
            Process process = new ProcessBuilder(java,"-cp",
                    System.getProperty("java.class.path"),"CheckAlgorithms",
                    Integer.toString(number)).redirectErrorStream(true).start();
            process.getOutputStream().close();
            if (!process.waitFor(10,TimeUnit.SECONDS)) {
                process.destroyForcibly().waitFor();
                process.getInputStream().close();
                System.out.println("NOT YET: group " + number);
                System.out.println("The group did not finish within 10 seconds.");
                System.out.println("Check progress, stopping rules and excessive output.");
                System.exit(1);
            }
            String actual;
            try (var output = process.getInputStream()) {
                actual = new String(output.readNBytes(8192),StandardCharsets.UTF_8)
                        .replace("\r\n","\n");
            }
            if (process.exitValue()!=0 || !actual.equals("GROUP PASS\n")) {
                System.out.println("NOT YET: group " + number);
                System.out.println(actual.isEmpty() ? "(no output)" : actual);
                System.exit(1);
            }
        }
        System.out.println("PASS: all 12 bounded algorithm groups match.");
        System.out.println("Now explain your state, loops, exits and a fresh rule.");
    }
}
