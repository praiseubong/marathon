public class BitwiseFlags {
    public static void main(String[] args) {
        int value = 12;
        int mask = 10;
        System.out.println(value & mask);
        System.out.println(value | mask);
        System.out.println(value ^ mask);
        System.out.println(~value);
        System.out.println(value << 1);
        System.out.println(value >> 1);
        System.out.println(-8 >> 1);
        System.out.println(-8 >>> 1);
    }
}
