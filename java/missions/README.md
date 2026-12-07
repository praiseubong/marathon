# IntelliJ mission project

Extract the starter pack, then create an ordinary Java project in IntelliJ with
JDK 21. Copy `src` into the project's `src` folder and `mission-tests.tsv` into
the project root. Use `mission-workbook.md` and the matching website lesson for
requirements. Unit 01 starts with the taught terminal route; Unit 02 introduces
IntelliJ before the remaining missions.

Open the relevant MissionXX.java file, write your code and use Run beside main.
Type input lines in IntelliJ's Run console. Mission09 and Mission15 contain deliberate logic faults. For the Unit 02
compiler-error mission, replace Mission02.java with faults/Mission02.java.txt,
then repair it. Other starters compile, so importing the pack does not break
your project. Keep each mission in its own class.

In IntelliJ's Terminal at the project root, for example:

    javac -d out src/Mission03.java src/CheckMission.java
    java -cp out CheckMission Mission03

The supplied checker compares all listed cases, limits captured output, and gives
each run ten seconds. Its English locale makes decimal points reproducible.
Java/Javac in the terminal must use JDK 21. The checker is supplied infrastructure,
not assessed beginner code. Keep source, actual results and explanations locally;
browser mission notes are only a summary.

For constant-only missions, check the original starting values first. Keep a
remix in a separate file or restore those values before running its original
checker again. Changed configurations need their own predicted results.
