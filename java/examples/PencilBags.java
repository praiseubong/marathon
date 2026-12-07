public class PencilBags {
    public static void main(String[] args) {
        int pencils = 17;
        int pencilsPerBag = 5;
        int fullBags = pencils / pencilsPerBag;
        int leftoverPencils = pencils % pencilsPerBag;
        System.out.println(fullBags);
        System.out.println(leftoverPencils);
    }
}
