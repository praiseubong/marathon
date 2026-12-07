public class BraceletPlanner {
    public static void main(String[] args) {
        int beads = 29;
        int beadsPerBracelet = 6;
        int completeBracelets = beads / beadsPerBracelet;
        int leftoverBeads = beads % beadsPerBracelet;
        System.out.println(completeBracelets);
        System.out.println(leftoverBeads);
    }
}
