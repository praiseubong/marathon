public class UpdateTrace {
    public static void main(String[] args) {
        int count = 3;
        int before = count++;
        int after = ++count;
        count -= 2;
        System.out.println(before);
        System.out.println(after);
        System.out.println(count);
    }
}
