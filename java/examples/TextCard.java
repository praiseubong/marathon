public class TextCard {
    public static void main(String[] args) {
        char category = '\u0053';
        String icon = "\uD83D\uDE42";
        String missingName = null;
        System.out.println(category);
        System.out.println(icon.length());
        System.out.println(missingName == null);
        System.out.println("Name: \"Ada\"\nFolder: C:\\Java");
        String card = """
                STOCK CARD
                One line per field
                """;
        System.out.print(card);
    }
}
