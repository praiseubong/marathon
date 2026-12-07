import java.util.Random;

// Supplied helper for GuessingGame. You call SecretNumber.pick() the same way you
// call Integer.parseInt: you use it, you do not need to write it.
// It returns a random whole number from 1 to 100. A checker can fix the number
// by starting Java with -Dsecret=42, so test runs are repeatable.
public class SecretNumber {
    public static int pick() {
        String fixed = System.getProperty("secret");
        if (fixed != null) {
            return Integer.parseInt(fixed);
        }
        return new Random().nextInt(100) + 1;
    }
}
