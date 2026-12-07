import java.util.Scanner;

public class GuessingGame {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int secret = SecretNumber.pick();
        int maximumGuesses = 7;
        int guessesUsed = 0;
        boolean found = false;

        System.out.println("I am thinking of a number from 1 to 100.");
        while (!found && guessesUsed < maximumGuesses) {
            System.out.println("Guess:");
            int guess = Integer.parseInt(input.nextLine().trim());
            if (guess < 1 || guess > 100) {
                System.out.println("Out of range");
            } else {
                guessesUsed = guessesUsed + 1;
                if (guess < secret) {
                    System.out.println("Higher");
                } else if (guess > secret) {
                    System.out.println("Lower");
                } else {
                    found = true;
                }
            }
        }

        if (found) {
            System.out.println("Correct! Guesses used:");
            System.out.println(guessesUsed);
        } else {
            System.out.println("Out of guesses. The number was:");
            System.out.println(secret);
        }
        System.out.println("Game finished");
    }
}
