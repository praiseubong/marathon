import java.util.Scanner;

public class ParcelDecision {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        // Prompt with Weight in grams: then Destination:.
        // Read and parse the weight; read the destination as a complete line.
        // Weight is valid from 1 through 2000 grams, inclusive.
        // Destination must be exactly local or nearby (lowercase).
        // Choose one message in this priority order:
        // 1. Invalid weight: Check the weight
        // 2. Otherwise, unsupported destination: Destination unavailable
        // 3. Otherwise: Ready to send
        // After the whole choice, always print Check finished.
    }
}
