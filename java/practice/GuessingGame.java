import java.util.Scanner;

public class GuessingGame {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int secret = SecretNumber.pick();
        // Build 3 (after Unit 13). Keep reading guesses until the player is correct
        // or has used 7 counted guesses. Out-of-range guesses are not counted.
        // Keep SecretNumber.java in the same folder; it supplies the random number.
    }
}
