# Block 1 reasoning question bank - 126 questions

Look for the reason that decides the choice, the assumption behind it, and a correct answer to the changed case. Naming an option alone is not enough. Cover every topic over your study and reviews. Answering all 126 questions does not prove mastery, and the number of questions does not measure study time.

Answers are for comparing after your first attempt. Note down each time you open one.

## B1-01-1: Runtime chain / Why this way?
Prerequisite: JDK, JRE and JVM; source code and bytecode
Why install a JDK, not just a Java runtime, when you want to write Java?
Changed version: Try it on a different operating system with JDK 21. Say what decides the choice, and when the other choice would be right.
Answer: Writing Java needs the compiler (javac) and tools like the debugger, which come with the JDK. A runtime alone can only run bytecode that is already compiled.

## B1-01-2: Runtime chain / When does it break?
Prerequisite: JDK, JRE and JVM; source code and bytecode
The same bytecode runs on any computer with Java. When is that not enough?
Changed version: Try it on a different operating system with JDK 21. Find a case where the usual belief fails.
Answer: When the program needs a newer Java version than the computer has, needs extra native libraries, or uses file paths that only exist on one system.

## B1-01-3: Runtime chain / What if a step is missing?
Prerequisite: JDK, JRE and JVM; source code and bytecode
You edit the source but forget to run javac, then run java. Does that test your new code?
Changed version: Try it on a different operating system with JDK 21. Predict what goes wrong without the protective step.
Answer: No. java runs the old .class file from before your edit, so the output says nothing about the new source.

## B1-01-4: Runtime chain / Defend the choice
Prerequisite: JDK, JRE and JVM; source code and bytecode
A classmate says the IDE is what runs Java. Explain what really happens.
Changed version: Try it on a different operating system with JDK 21. Defend the choice against the most likely alternative.
Answer: The IDE calls the build and run tools for you. The compiler turns source into bytecode, and the JVM runs that bytecode.

## B1-01-5: Runtime chain / Use it in a new case
Prerequisite: JDK, JRE and JVM; source code and bytecode
You download a project that has .java files but no .class files. What do you do next, and why?
Changed version: Try it on a different operating system with JDK 21. Say what stays the same in the new case and what changes.
Answer: Compile the source first, then run the bytecode it produces. The download only has source code, so there is nothing to run yet.

## B1-01-6: Runtime chain / Spot the weak design
Prerequisite: JDK, JRE and JVM; source code and bytecode
A script runs java even when javac has failed. Why is that a bad design?
Changed version: Try it on a different operating system with JDK 21. Find the weakness even though the output is right.
Answer: If compiling fails, java may quietly run an old .class file. The script should stop unless compiling succeeds.

## B1-02-1: Main and command identity / Why this way?
Prerequisite: The parts of main, PATH and JAVA_HOME
Why must a public class have the same name as its file in this setup?
Changed version: Rename the class to ToolGreeting2. Say what decides the choice, and when the other choice would be right.
Answer: The compiler expects a public class to be in a file with the matching name, for example Greeting in Greeting.java.

## B1-02-2: Main and command identity / When does it break?
Prerequisite: The parts of main, PATH and JAVA_HOME
JAVA_HOME points to Java 21, but java -version shows 17. Which belief was wrong?
Changed version: Rename the class to ToolGreeting2. Find a case where the usual belief fails.
Answer: That JAVA_HOME decides which java command runs. The terminal uses the first java it finds on PATH. Check PATH and the versions.

## B1-02-3: Main and command identity / What if a step is missing?
Prerequisite: The parts of main, PATH and JAVA_HOME
You remove static from main. What goes wrong when you run it this way?
Changed version: Rename the class to ToolGreeting2. Predict what goes wrong without the protective step.
Answer: The launcher looks for public static void main(String[] args). Without static it does not find the starting point it needs, so the program does not start.

## B1-02-4: Main and command identity / Defend the choice
Prerequisite: The parts of main, PATH and JAVA_HOME
Why learn what each word in public static void main(String[] args) means, instead of just copying it?
Changed version: Rename the class to ToolGreeting2. Defend the choice against the most likely alternative.
Answer: Each part has a job: public lets the launcher reach it, static lets it run without an object, void means it returns nothing, main is the name the launcher looks for, and String[] args holds any command-line text.

## B1-02-5: Main and command identity / Use it in a new case
Prerequisite: The parts of main, PATH and JAVA_HOME
You rename the class. What changes in your javac and java commands?
Changed version: Rename the class to ToolGreeting2. Say what stays the same in the new case and what changes.
Answer: Compile the new file name, with .java. Run the new class name, with no .class or .java.

## B1-02-6: Main and command identity / Spot the weak design
Prerequisite: The parts of main, PATH and JAVA_HOME
The Run button still points at yesterday's class, and it prints the right greeting. What is the problem?
Changed version: Rename the class to ToolGreeting2. Find the weakness even though the output is right.
Answer: The right output does not prove the right file ran. Check which class and JDK the run setting uses, and point it at the current class.

## B1-03-1: IDE and diagnostics / Why this way?
Prerequisite: IDE project JDK, source folder, run setting, first error and debugger pause
Why learn to compile and run in the terminal before using IDE buttons?
Changed version: Try it in a new project with a type mismatch error. Say what decides the choice, and when the other choice would be right.
Answer: The terminal shows each step: source, compiler, bytecode, JVM. Then you understand what the IDE is doing for you.

## B1-03-2: IDE and diagnostics / When does it break?
Prerequisite: IDE project JDK, source folder, run setting, first error and debugger pause
Your Java is correct, but the IDE shows errors. What could cause that?
Changed version: Try it in a new project with a type mismatch error. Find a case where the usual belief fails.
Answer: The project may use the wrong JDK or language level, the file may be outside the source folder, or the run setting may point at different code.

## B1-03-3: IDE and diagnostics / What if a step is missing?
Prerequisite: IDE project JDK, source folder, run setting, first error and debugger pause
You ignore the first error (a missing semicolon) and try to fix all the later messages. What can happen?
Changed version: Try it in a new project with a type mismatch error. Predict what goes wrong without the protective step.
Answer: Many later messages are caused by the first one and disappear once it is fixed. Guessing fixes for them can add new mistakes.

## B1-03-4: IDE and diagnostics / Defend the choice
Prerequisite: IDE project JDK, source folder, run setting, first error and debugger pause
Why fix one error and recompile, instead of fixing everything at once?
Changed version: Try it in a new project with a type mismatch error. Defend the choice against the most likely alternative.
Answer: One change at a time shows which error was real. Later messages that vanish were only side effects of the first.

## B1-03-5: IDE and diagnostics / Use it in a new case
Prerequisite: IDE project JDK, source folder, run setting, first error and debugger pause
How does the jdb idea of pausing a program carry over to the IDE debugger?
Changed version: Try it in a new project with a type mismatch error. Say what stays the same in the new case and what changes.
Answer: The idea is the same: pause on a line that really runs, look at the real values, then step or continue. Also check that you are debugging the current code.

## B1-03-6: IDE and diagnostics / Spot the weak design
Prerequisite: IDE project JDK, source folder, run setting, first error and debugger pause
Someone hands in only a screenshot of a breakpoint. Why is that not enough?
Changed version: Try it in a new project with a type mismatch error. Find the weakness even though the output is right.
Answer: It does not show which line ran, what the variables held, or what they would do next. Watch them use the debugger instead.

## B1-04-1: Variables and names / Why this way?
Prerequisite: Declaring, assigning and copying simple values
total = a + b runs once. Later a changes. Why does total not change too?
Changed version: Use available = 13, copied = available, then available = 6. Say what decides the choice, and when the other choice would be right.
Answer: total stores the result worked out at that moment. Changing a later does not redo the calculation.

## B1-04-2: Variables and names / When does it break?
Prerequisite: Declaring, assigning and copying simple values
When is int the wrong type for a value?
Changed version: Use available = 13, copied = available, then available = 6. Find a case where the usual belief fails.
Answer: When the value can have a fraction, like 2.5, or can grow bigger than int allows (about 2.1 billion).

## B1-04-3: Variables and names / What if a step is missing?
Prerequisite: Declaring, assigning and copying simple values
You read a local variable before giving it a value. What happens?
Changed version: Use available = 13, copied = available, then available = 6. Predict what goes wrong without the protective step.
Answer: The compiler refuses to compile it. Local variables do not start at zero by themselves.

## B1-04-4: Variables and names / Defend the choice
Prerequisite: Declaring, assigning and copying simple values
Why use clear names instead of a, b and c in a report program?
Changed version: Use available = 13, copied = available, then available = 6. Defend the choice against the most likely alternative.
Answer: Clear names show what each value means, which helps you catch mistakes even when the output happens to look right.

## B1-04-5: Variables and names / Use it in a new case
Prerequisite: Declaring, assigning and copying simple values
copied = available, then available changes. What does copied hold?
Changed version: Use available = 13, copied = available, then available = 6. Say what stays the same in the new case and what changes.
Answer: The old value. copied got a copy at that moment, and it only changes if you assign it again.

## B1-04-6: Variables and names / Spot the weak design
Prerequisite: Declaring, assigning and copying simple values
Working code uses total both as the loop counter and as the money total. What is wrong?
Changed version: Use available = 13, copied = available, then available = 6. Find the weakness even though the output is right.
Answer: One variable has two jobs, so changing one job can break the other. Use one variable for counting and another for the total.

## B1-05-1: Primitive ranges / Why this way?
Prerequisite: The eight primitive types and their ranges
Why use int, not double, for a loop counter?
Changed version: Change a total from 450 to 4000000000. Say what decides the choice, and when the other choice would be right.
Answer: A counter only holds whole numbers and int is big enough. Fractions add nothing, and double values can be inexact.

## B1-05-2: Primitive ranges / When does it break?
Prerequisite: The eight primitive types and their ranges
Each number fits in an int, but the result does not. Give an example.
Changed version: Change a total from 450 to 4000000000. Find a case where the usual belief fails.
Answer: 2000 * 2000000 is 4000000000, more than the int maximum of 2147483647. Convert to long before multiplying.

## B1-05-3: Primitive ranges / What if a step is missing?
Prerequisite: The eight primitive types and their ranges
result is a long, but you multiply two ints without converting to long first. What happens?
Changed version: Change a total from 450 to 4000000000. Predict what goes wrong without the protective step.
Answer: The multiplication is done in int and can overflow first. Storing that wrong answer in a long does not fix it.

## B1-05-4: Primitive ranges / Defend the choice
Prerequisite: The eight primitive types and their ranges
When does byte make sense?
Changed version: Change a total from 450 to 4000000000. Defend the choice against the most likely alternative.
Answer: Only when the value really must stay between -128 and 127. byte is not a general way to save memory, and converting to byte can change values.

## B1-05-5: Primitive ranges / Use it in a new case
Prerequisite: The eight primitive types and their ranges
Choose types for a weight with decimals and a count of four billion items.
Changed version: Change a total from 450 to 4000000000. Say what stays the same in the new case and what changes.
Answer: The weight can be a double (check it is a real number in range). The count needs long, and its arithmetic must be done in long from the start.

## B1-05-6: Primitive ranges / Spot the weak design
Prerequisite: The eight primitive types and their ranges
A person's name is stored in a char. Why is that wrong?
Changed version: Change a total from 450 to 4000000000. Find the weakness even though the output is right.
Answer: A char holds one single character. A name needs several characters, so use String.

## B1-06-1: Literals and text / Why this way?
Prerequisite: Number suffixes and underscores, how text is stored, and null
Why does a whole number bigger than the int range need an L at the end?
Changed version: Use 5000000000L and an emoji (a symbol that needs two chars). Say what decides the choice, and when the other choice would be right.
Answer: Without L, Java treats the number as an int and rejects it as too big. Use a capital L, because a small l looks like the digit 1.

## B1-06-2: Literals and text / When does it break?
Prerequisite: Number suffixes and underscores, how text is stored, and null
When is one char not enough for one symbol on screen?
Changed version: Use 5000000000L and an emoji (a symbol that needs two chars). Find a case where the usual belief fails.
Answer: Some symbols, such as many emoji, need two chars in Java (called a surrogate pair).

## B1-06-3: Literals and text / What if a step is missing?
Prerequisite: Number suffixes and underscores, how text is stored, and null
You remove the quotes around text in a String. What happens?
Changed version: Use 5000000000L and an emoji (a symbol that needs two chars). Predict what goes wrong without the protective step.
Answer: Java reads the words as code (names), not as text, and usually reports a 'cannot find symbol' error.

## B1-06-4: Literals and text / Defend the choice
Prerequisite: Number suffixes and underscores, how text is stored, and null
Why write 1_000_000 instead of 1000000?
Changed version: Use 5000000000L and an emoji (a symbol that needs two chars). Defend the choice against the most likely alternative.
Answer: The underscores make long numbers easier to read. The value is exactly the same.

## B1-06-5: Literals and text / Use it in a new case
Prerequisite: Number suffixes and underscores, how text is stored, and null
You see a String variable set to null in someone else's code. What does it mean?
Changed version: Use 5000000000L and an emoji (a symbol that needs two chars). Say what stays the same in the new case and what changes.
Answer: null means the variable refers to no object at all. It is not the text "null". Calling a method on it fails.

## B1-06-6: Literals and text / Spot the weak design
Prerequisite: Number suffixes and underscores, how text is stored, and null
name == "Ada" worked in one test. Why can you not rely on it?
Changed version: Use 5000000000L and an emoji (a symbol that needs two chars). Find the weakness even though the output is right.
Answer: == checks whether two variables refer to the same object, which can happen by chance. Use name.equals("Ada") to compare the text (when name is not null).

## B1-07-1: Division and narrowing / Why this way?
Prerequisite: Converting between types, and integer division
Why cast to double before dividing to get an average?
Changed version: Use 11 / 4, and cast a negative decimal such as -2.7 to int. Say what decides the choice, and when the other choice would be right.
Answer: Dividing two ints drops the fraction straight away. Converting afterwards cannot bring it back.

## B1-07-2: Division and narrowing / When does it break?
Prerequisite: Converting between types, and integer division
Show that (double)(a / b) and (double) a / b can give different results.
Changed version: Use 11 / 4, and cast a negative decimal such as -2.7 to int. Find a case where the usual belief fails.
Answer: With a = 7 and b = 2, the first gives 3.0 and the second gives 3.5.

## B1-07-3: Division and narrowing / What if a step is missing?
Prerequisite: Converting between types, and integer division
You remove the (int) cast when storing a double in an int. What happens?
Changed version: Use 11 / 4, and cast a negative decimal such as -2.7 to int. Predict what goes wrong without the protective step.
Answer: The compiler refuses, because the fraction could be lost. The cast says you accept that: it cuts off the fraction, towards zero.

## B1-07-4: Division and narrowing / Defend the choice
Prerequisite: Converting between types, and integer division
Why check the number you divide by before dividing?
Changed version: Use 11 / 4, and cast a negative decimal such as -2.7 to int. Defend the choice against the most likely alternative.
Answer: If it is zero, or not a sensible count, the result is an error or means nothing.

## B1-07-5: Division and narrowing / Use it in a new case
Prerequisite: Converting between types, and integer division
Use the average idea for a total of 11 over 4 sessions.
Changed version: Use 11 / 4, and cast a negative decimal such as -2.7 to int. Say what stays the same in the new case and what changes.
Answer: (double) total / sessions gives 2.75. Converting after the division gives 2.0.

## B1-07-6: Division and narrowing / Spot the weak design
Prerequisite: Converting between types, and integer division
The tests only use totals that divide exactly. Why is that weak?
Changed version: Use 11 / 4, and cast a negative decimal such as -2.7 to int. Find the weakness even though the output is right.
Answer: A cast in the wrong place still passes them. Add a total that does not divide exactly, and a count of zero.

## B1-08-1: Overflow and precision / Why this way?
Prerequisite: Overflow, special double values, and approximate decimals
Why not compare calculated doubles with ==?
Changed version: Use Integer.MAX_VALUE + 1 and 0.2 + 0.1. Say what decides the choice, and when the other choice would be right.
Answer: Many decimals, like 0.1, cannot be stored exactly, so results are slightly off. 0.1 + 0.2 == 0.3 is false.

## B1-08-2: Overflow and precision / When does it break?
Prerequisite: Overflow, special double values, and approximate decimals
Find a value where adding 1 to an int gives a wrong answer.
Changed version: Use Integer.MAX_VALUE + 1 and 0.2 + 0.1. Find a case where the usual belief fails.
Answer: Integer.MAX_VALUE + 1 wraps around to Integer.MIN_VALUE, a large negative number.

## B1-08-3: Overflow and precision / What if a step is missing?
Prerequisite: Overflow, special double values, and approximate decimals
A measurement check does not test whether the double is finite. What can get past it?
Changed version: Use Integer.MAX_VALUE + 1 and 0.2 + 0.1. Predict what goes wrong without the protective step.
Answer: NaN, because every comparison with NaN is false, and infinity. Check Double.isFinite(value) on purpose.

## B1-08-4: Overflow and precision / Defend the choice
Prerequisite: Overflow, special double values, and approximate decimals
Why run code to show overflow and rounding, instead of only naming the type?
Changed version: Use Integer.MAX_VALUE + 1 and 0.2 + 0.1. Defend the choice against the most likely alternative.
Answer: Running it shows where a middle step overflows or rounds, which the type name alone hides.

## B1-08-5: Overflow and precision / Use it in a new case
Prerequisite: Overflow, special double values, and approximate decimals
How do you compare a measured sum with an expected value?
Changed version: Use Integer.MAX_VALUE + 1 and 0.2 + 0.1. Say what stays the same in the new case and what changes.
Answer: Check that the difference is within a tolerance that suits the situation, for example Math.abs(sum - expected) < 0.001, not with ==.

## B1-08-6: Overflow and precision / Spot the weak design
Prerequisite: Overflow, special double values, and approximate decimals
Code multiplies two ints, the result overflows, and then it is stored in a long. What is wrong?
Changed version: Use Integer.MAX_VALUE + 1 and 0.2 + 0.1. Find the weakness even though the output is right.
Answer: The types of the numbers being multiplied decide how the multiplication is done. Convert to long before multiplying.

## B1-09-1: Boolean logic / Why this way?
Prerequisite: AND, OR, NOT, truth tables and short-circuiting
Why use OR to test 'outside a range' but AND to test 'inside'?
Changed version: Change the allowed values to 5 to 12. Say what decides the choice, and when the other choice would be right.
Answer: Outside means breaking either limit. Inside means meeting both limits.

## B1-09-2: Boolean logic / When does it break?
Prerequisite: AND, OR, NOT, truth tables and short-circuiting
Show that x < 0 && x > 10 cannot test 'outside 0 to 10'.
Changed version: Change the allowed values to 5 to 12. Find a case where the usual belief fails.
Answer: Take x = -1. It is outside, but no number is both below 0 and above 10, so the test is always false.

## B1-09-3: Boolean logic / What if a step is missing?
Prerequisite: AND, OR, NOT, truth tables and short-circuiting
In count != 0 && total / count > 2, what would happen if the left check were removed?
Changed version: Change the allowed values to 5 to 12. Predict what goes wrong without the protective step.
Answer: When count is 0, total / count would run and throw an ArithmeticException. With &&, the right side is skipped when the left side is false.

## B1-09-4: Boolean logic / Defend the choice
Prerequisite: AND, OR, NOT, truth tables and short-circuiting
Why add brackets even when the result is already right without them?
Changed version: Change the allowed values to 5 to 12. Defend the choice against the most likely alternative.
Answer: Brackets show what you meant and stop someone misreading or breaking it later.

## B1-09-5: Boolean logic / Use it in a new case
Prerequisite: AND, OR, NOT, truth tables and short-circuiting
Write 'neither red nor blue' and check it with a truth table.
Changed version: Change the allowed values to 5 to 12. Say what stays the same in the new case and what changes.
Answer: !red && !blue, which means the same as !(red || blue). Check all four true/false combinations.

## B1-09-6: Boolean logic / Spot the weak design
Prerequisite: AND, OR, NOT, truth tables and short-circuiting
Working validation code repeats checks that contradict each other. How do you improve it?
Changed version: Change the allowed values to 5 to 12. Find the weakness even though the output is right.
Answer: Write the rule once, in one well-named boolean or method, and do the checks in a clear order.

## B1-10-1: Updates and bits / Why this way?
Prerequisite: +=, ++ before and after, and bit masks
Why put an update like count++ on its own line, not inside a bigger expression?
Changed version: Use count = 4, flags = 5 and mask = 1. Say what decides the choice, and when the other choice would be right.
Answer: On its own line it is clear what changes, when, and whether the old or new value is used.

## B1-10-2: Updates and bits / When does it break?
Prerequisite: +=, ++ before and after, and bit masks
byte x = 127; then x += 1; What does x become?
Changed version: Use count = 4, flags = 5 and mask = 1. Find a case where the usual belief fails.
Answer: -128. += converts the result back to byte, and the value wraps around.

## B1-10-3: Updates and bits / What if a step is missing?
Prerequisite: +=, ++ before and after, and bit masks
You change x = count++ to x = ++count. What changes?
Changed version: Use count = 4, flags = 5 and mask = 1. Predict what goes wrong without the protective step.
Answer: count++ gives x the old value; ++count gives x the new value. count goes up by 1 either way.

## B1-10-4: Updates and bits / Defend the choice
Prerequisite: +=, ++ before and after, and bit masks
Why use a named bit mask for several small on/off settings?
Changed version: Use count = 4, flags = 5 and mask = 1. Defend the choice against the most likely alternative.
Answer: Each bit can stand for one setting. A named mask makes clear you are testing bits, not combining true/false conditions.

## B1-10-5: Updates and bits / Use it in a new case
Prerequisite: +=, ++ before and after, and bit masks
flags = 5 and mask = 1. Is that bit set?
Changed version: Use count = 4, flags = 5 and mask = 1. Say what stays the same in the new case and what changes.
Answer: Yes. 0101 & 0001 is 0001, which is not zero.

## B1-10-6: Updates and bits / Spot the weak design
Prerequisite: +=, ++ before and after, and bit masks
Code writes flags && mask with ints, or shifts bits with no explanation. What is wrong?
Changed version: Use count = 4, flags = 5 and mask = 1. Find the weakness even though the output is right.
Answer: && only works on booleans. Use & with a named mask, and explain what each bit means.

## B1-11-1: Loop choice and boundaries / Why this way?
Prerequisite: for, while and do/while; retries; zero repeats
Why use for when you know how many records there are, and while for retries?
Changed version: Use zero records and several invalid attempts. Say what decides the choice, and when the other choice would be right.
Answer: for fits a known count. Retries go on until the input is valid, and you cannot know in advance how many tries that takes.

## B1-11-2: Loop choice and boundaries / When does it break?
Prerequisite: for, while and do/while; retries; zero repeats
Show the bug in for (int i = 0; i <= records; i++).
Changed version: Use zero records and several invalid attempts. Find a case where the usual belief fails.
Answer: With records = 0 the loop should run zero times, but it runs once. Use i < records.

## B1-11-3: Loop choice and boundaries / What if a step is missing?
Prerequisite: for, while and do/while; retries; zero repeats
A retry loop does not read a new value each time. What happens?
Changed version: Use zero records and several invalid attempts. Predict what goes wrong without the protective step.
Answer: The invalid value never changes, so the loop never ends.

## B1-11-4: Loop choice and boundaries / Defend the choice
Prerequisite: for, while and do/while; retries; zero repeats
When is do/while right, and when is it wrong?
Changed version: Use zero records and several invalid attempts. Defend the choice against the most likely alternative.
Answer: Its body always runs at least once, so it fits asking for input at least once. It is wrong when zero repeats must be possible.

## B1-11-5: Loop choice and boundaries / Use it in a new case
Prerequisite: for, while and do/while; retries; zero repeats
A stop value such as -1 ends the input. How do you keep it out of the total?
Changed version: Use zero records and several invalid attempts. Say what stays the same in the new case and what changes.
Answer: Check for the stop value before adding or counting, and read the next value each time round.

## B1-11-6: Loop choice and boundaries / Spot the weak design
Prerequisite: for, while and do/while; retries; zero repeats
A loop finishes, but it also counted the rejected values. Why is that wrong?
Changed version: Use zero records and several invalid attempts. Find the weakness even though the output is right.
Answer: Finishing is not enough. Only accepted values should be counted.

## B1-12-1: Nesting and jumps / Why this way?
Prerequisite: Loops inside loops, continue, break and labels
Why use a labelled break to stop both loops in a search?
Changed version: Trace GateTraceB by hand before running it. Say what decides the choice, and when the other choice would be right.
Answer: A plain break only leaves the innermost loop (or switch). A label lets you name the outer loop to leave.

## B1-12-2: Nesting and jumps / When does it break?
Prerequisite: Loops inside loops, continue, break and labels
A search for the first match uses break only in the inner loop. Show the bug.
Changed version: Trace GateTraceB by hand before running it. Find a case where the usual belief fails.
Answer: A match in an early row can be replaced by one in a later row, because the outer loop keeps going.

## B1-12-3: Nesting and jumps / What if a step is missing?
Prerequisite: Loops inside loops, continue, break and labels
You remove continue from the rule that skips a seat. What changes?
Changed version: Trace GateTraceB by hand before running it. Predict what goes wrong without the protective step.
Answer: The skipped seat now reaches the adding or printing code, unless something else stops it.

## B1-12-4: Nesting and jumps / Defend the choice
Prerequisite: Loops inside loops, continue, break and labels
Why count only the checks that really happen when a loop exits early?
Changed version: Trace GateTraceB by hand before running it. Defend the choice against the most likely alternative.
Answer: break can skip the remaining updates and the final false check, so the usual counts are wrong.

## B1-12-5: Nesting and jumps / Use it in a new case
Prerequisite: Loops inside loops, continue, break and labels
There is a switch inside a loop. What does a plain break do there?
Changed version: Trace GateTraceB by hand before running it. Say what stays the same in the new case and what changes.
Answer: It leaves only the switch. The loop carries on.

## B1-12-6: Nesting and jumps / Spot the weak design
Prerequisite: Loops inside loops, continue, break and labels
The result is just typed in as the known answer. Why is that weak?
Changed version: Trace GateTraceB by hand before running it. Find the weakness even though the output is right.
Answer: The code does not really search. Test it with new inputs, including one with no match.

## B1-13-1: Methods and state / Why this way?
Prerequisite: Parameters, copies, return values and scope
Why write a boolean method for a check you repeat?
Changed version: Call the method a second time with an updated value from the caller. Say what decides the choice, and when the other choice would be right.
Answer: The rule lives in one named place, takes its input as a parameter, and returns true or false.

## B1-13-2: Methods and state / When does it break?
Prerequisite: Parameters, copies, return values and scope
A method changes its int parameter. Why does the caller's variable not change?
Changed version: Call the method a second time with an updated value from the caller. Find a case where the usual belief fails.
Answer: The method got a copy of the value. To change the caller's variable, return the new value and assign it.

## B1-13-3: Methods and state / What if a step is missing?
Prerequisite: Parameters, copies, return values and scope
You remove return from a method that must give back a value. What happens?
Changed version: Call the method a second time with an updated value from the caller. Predict what goes wrong without the protective step.
Answer: It does not compile: the method promised a value, and a path ends without one.

## B1-13-4: Methods and state / Defend the choice
Prerequisite: Parameters, copies, return values and scope
Why should a calculation method return its result instead of printing it?
Changed version: Call the method a second time with an updated value from the caller. Defend the choice against the most likely alternative.
Answer: Then the caller can reuse the result and decide whether, and how, to print it.

## B1-13-5: Methods and state / Use it in a new case
Prerequisite: Parameters, copies, return values and scope
You reuse a method in another program. What belongs to each call only?
Changed version: Call the method a second time with an updated value from the caller. Say what stays the same in the new case and what changes.
Answer: Its parameters and local variables. The caller's variables change only if the caller assigns the returned value.

## B1-13-6: Methods and state / Spot the weak design
Prerequisite: Parameters, copies, return values and scope
The same limit check is written in three places, and the tests pass. Why improve it?
Changed version: Call the method a second time with an updated value from the caller. Find the weakness even though the output is right.
Answer: If the limit changes, one copy can be missed. Write it once, in one named method or constant.

## B1-14-1: Numeric algorithms / Why this way?
Prerequisite: Digits, largest and smallest, factorial, primes and GCD
Why does zero need special care in a digit counter and in subtraction GCD?
Changed version: Use zero, the square number 49, and the GCD of 35 and 14. Say what decides the choice, and when the other choice would be right.
Answer: 0 has one digit, but a divide-by-10 loop counts none. In subtraction GCD, subtracting 0 never makes progress, so the loop never ends.

## B1-14-2: Numeric algorithms / When does it break?
Prerequisite: Digits, largest and smallest, factorial, primes and GCD
A prime test loops while divisor * divisor < n. Show the bug.
Changed version: Use zero, the square number 49, and the GCD of 35 and 14. Find a case where the usual belief fails.
Answer: For 49 it stops before trying 7, so 49 is wrongly called prime. Use <=.

## B1-14-3: Numeric algorithms / What if a step is missing?
Prerequisite: Digits, largest and smallest, factorial, primes and GCD
A factorial product starts at 0. What goes wrong?
Changed version: Use zero, the square number 49, and the GCD of 35 and 14. Predict what goes wrong without the protective step.
Answer: Anything times 0 is 0, so every answer is 0. Start at 1 (and 0! is 1).

## B1-14-4: Numeric algorithms / Defend the choice
Prerequisite: Digits, largest and smallest, factorial, primes and GCD
Why use % instead of repeated subtraction for 98 and 7?
Changed version: Use zero, the square number 49, and the GCD of 35 and 14. Defend the choice against the most likely alternative.
Answer: 98 % 7 gives the remainder in one step instead of subtracting 7 again and again, and the common divisors stay the same.

## B1-14-5: Numeric algorithms / Use it in a new case
Prerequisite: Digits, largest and smallest, factorial, primes and GCD
Find the largest of some numbers that are all negative. What do you start with?
Changed version: Use zero, the square number 49, and the GCD of 35 and 14. Say what stays the same in the new case and what changes.
Answer: Start with the first number, not 0. 0 is bigger than all of them, so it would wrongly win.

## B1-14-6: Numeric algorithms / Spot the weak design
Prerequisite: Digits, largest and smallest, factorial, primes and GCD
A pattern prints spaces at the ends of lines, and a method that should only return a value also prints. What is wrong?
Changed version: Use zero, the square number 49, and the GCD of 35 and 14. Find the weakness even though the output is right.
Answer: The task asks for exact output, so extra spaces, blank lines or printing are mistakes.

## B1-15-1: Input lines / Why this way?
Prerequisite: Reading lines, converting text to numbers, and the nextInt/nextLine trap
Why read a whole line for a name that has spaces?
Changed version: Use names with extra spaces around them, and the input " +12 ". Say what decides the choice, and when the other choice would be right.
Answer: next() stops at the first space. nextLine() reads the whole line.

## B1-15-2: Input lines / When does it break?
Prerequisite: Reading lines, converting text to numbers, and the nextInt/nextLine trap
Give input that shows the nextInt-then-nextLine problem.
Changed version: Use names with extra spaces around them, and the input " +12 ". Find a case where the usual belief fails.
Answer: Type 12 and press Enter. nextInt reads 12, then nextLine reads the empty rest of that line, not the name on the next line.

## B1-15-3: Input lines / What if a step is missing?
Prerequisite: Reading lines, converting text to numbers, and the nextInt/nextLine trap
You remove trim() before Integer.parseInt on " 12 ". What happens?
Changed version: Use names with extra spaces around them, and the input " +12 ". Predict what goes wrong without the protective step.
Answer: parseInt rejects the spaces and throws an error. Trim first, if the input rules allow spaces.

## B1-15-4: Input lines / Defend the choice
Prerequisite: Reading lines, converting text to numbers, and the nextInt/nextLine trap
Why trim numbers but keep names exactly as typed?
Changed version: Use names with extra spaces around them, and the input " +12 ". Defend the choice against the most likely alternative.
Answer: Each field has its own rules. Do not change a valid name just because numbers need trimming.

## B1-15-5: Input lines / Use it in a new case
Prerequisite: Reading lines, converting text to numbers, and the nextInt/nextLine trap
A retry asks again for invalid minutes. What must happen each time?
Changed version: Use names with extra spaces around them, and the input " +12 ". Say what stays the same in the new case and what changes.
Answer: Read a new value each time. Checking the same old invalid value never makes progress.

## B1-15-6: Input lines / Spot the weak design
Prerequisite: Reading lines, converting text to numbers, and the nextInt/nextLine trap
A rejected input still adds 1 to the accepted count, but tests with valid input pass. Why is it wrong?
Changed version: Use names with extra spaces around them, and the input " +12 ". Find the weakness even though the output is right.
Answer: Invalid input must change neither the count nor the total.

## B1-16-1: Output and comments / Why this way?
Prerequisite: printf, locale, escape characters, text blocks and comments
Why use printf for a report that needs exactly two decimal places?
Changed version: Print the average 7.5 with two decimal places. Say what decides the choice, and when the other choice would be right.
Answer: %.2f states the exact format. Locale.ROOT makes sure the decimal point is a dot on every computer.

## B1-16-2: Output and comments / When does it break?
Prerequisite: printf, locale, escape characters, text blocks and comments
When does %d fail?
Changed version: Print the average 7.5 with two decimal places. Find a case where the usual belief fails.
Answer: When the value is a double. %d needs a whole number; use %.2f or another decimal format instead.

## B1-16-3: Output and comments / What if a step is missing?
Prerequisite: printf, locale, escape characters, text blocks and comments
You leave out a required line break. What changes?
Changed version: Print the average 7.5 with two decimal places. Predict what goes wrong without the protective step.
Answer: Lines run together, so the output no longer matches what is expected.

## B1-16-4: Output and comments / Defend the choice
Prerequisite: printf, locale, escape characters, text blocks and comments
Why comment on why a limit exists, rather than describe each assignment?
Changed version: Print the average 7.5 with two decimal places. Defend the choice against the most likely alternative.
Answer: The reason helps readers. Repeating what the code obviously does only adds clutter.

## B1-16-5: Output and comments / Use it in a new case
Prerequisite: printf, locale, escape characters, text blocks and comments
How do you put quotes and line breaks inside a String?
Changed version: Print the average 7.5 with two decimal places. Say what stays the same in the new case and what changes.
Answer: Use \" for a quote and \n for a new line. A text block (between """ marks) can hold several lines, with fixed rules for indentation.

## B1-16-6: Output and comments / Spot the weak design
Prerequisite: printf, locale, escape characters, text blocks and comments
The output changes with another computer's language settings, though it passed on yours. What is weak?
Changed version: Print the average 7.5 with two decimal places. Find the weakness even though the output is right.
Answer: It relied on the computer's default locale. Set the locale yourself, and test the exact output.

## B1-17-1: If and String selection / Why this way?
Prerequisite: Ordered if/else, equals, scope, and which if an else belongs to
Why compare command text with equals, not ==?
Changed version: Use two separate String objects that hold the same text. Say what decides the choice, and when the other choice would be right.
Answer: You need to compare the text. == only checks whether both are the same object.

## B1-17-2: If and String selection / When does it break?
Prerequisite: Ordered if/else, equals, scope, and which if an else belongs to
When can missing braces change which if an else belongs to?
Changed version: Use two separate String objects that hold the same text. Find a case where the usual belief fails.
Answer: With nested ifs and no braces, else belongs to the nearest if that has no else yet, whatever the indentation suggests.

## B1-17-3: If and String selection / What if a step is missing?
Prerequisite: Ordered if/else, equals, scope, and which if an else belongs to
You remove the return or else that stops invalid values early. What can go wrong?
Changed version: Use two separate String objects that hold the same text. Predict what goes wrong without the protective step.
Answer: Invalid values carry on into code meant only for valid ones, giving wrong calculations or output.

## B1-17-4: If and String selection / Defend the choice
Prerequisite: Ordered if/else, equals, scope, and which if an else belongs to
Why write checks as one flat, ordered chain instead of deep nesting?
Changed version: Use two separate String objects that hold the same text. Defend the choice against the most likely alternative.
Answer: One clear order of checks is often easier to read than many levels of nested ifs.

## B1-17-5: If and String selection / Use it in a new case
Prerequisite: Ordered if/else, equals, scope, and which if an else belongs to
Use the name-comparison idea for menu commands.
Changed version: Use two separate String objects that hold the same text. Say what stays the same in the new case and what changes.
Answer: Compare with equals, and give each command its own clearly separated branch.

## B1-17-6: If and String selection / Spot the weak design
Prerequisite: Ordered if/else, equals, scope, and which if an else belongs to
Separate ifs print messages that should never appear together. Why redesign?
Changed version: Use two separate String objects that hold the same text. Find the weakness even though the output is right.
Answer: If more than one condition is true, several messages print. Use else if, or a switch, so only one runs.

## B1-18-1: Switch forms / Why this way?
Prerequisite: Fall-through, arrow cases and yield
Why use arrow cases (->) when the choices are independent?
Changed version: Use choice 2 and a result block with several statements. Say what decides the choice, and when the other choice would be right.
Answer: Arrow cases never fall through to the next case. Old-style shared cases are fine only when done on purpose and explained in a comment.

## B1-18-2: Switch forms / When does it break?
Prerequisite: Fall-through, arrow cases and yield
Show a case with no break that also runs the next case.
Changed version: Use choice 2 and a result block with several statements. Find a case where the usual belief fails.
Answer: In an old-style switch, case 1 without break carries on into case 2's code until it reaches a break or the end.

## B1-18-3: Switch forms / What if a step is missing?
Prerequisite: Fall-through, arrow cases and yield
You remove yield from a block in a switch expression. What happens?
Changed version: Use choice 2 and a result block with several statements. Predict what goes wrong without the protective step.
Answer: It does not compile: that block must produce a value, and yield is how it gives it.

## B1-18-4: Switch forms / Defend the choice
Prerequisite: Fall-through, arrow cases and yield
Why use if/else for ranges instead of a switch?
Changed version: Use choice 2 and a result block with several statements. Defend the choice against the most likely alternative.
Answer: A switch picks exact values. Ranges such as score >= 50 are clearer as if/else conditions.

## B1-18-5: Switch forms / Use it in a new case
Prerequisite: Fall-through, arrow cases and yield
Turn a switch that performs actions into one that produces a label.
Changed version: Use choice 2 and a result block with several statements. Say what stays the same in the new case and what changes.
Answer: Use a switch expression: it gives back a value that you assign or return.

## B1-18-6: Switch forms / Spot the weak design
Prerequisite: Fall-through, arrow cases and yield
A menu shares totals between cases through fall-through, with no comment. What is weak?
Changed version: Use choice 2 and a result block with several statements. Find the weakness even though the output is right.
Answer: The cases silently depend on each other, so changes are hard to follow. Make any sharing obvious.

## B1-19-1: Work counts / Why this way?
Prerequisite: Counting body runs, checks and updates, and nested loop limits
Two loops one after the other, each running n times, versus one loop inside the other. Why is the work different?
Changed version: Double n from 3 to 6, then use a triangle-shaped limit (j <= i). Say what decides the choice, and when the other choice would be right.
Answer: One after the other: 2n body runs. One inside the other: n runs for each of the n outer runs, so n × n.

## B1-19-2: Work counts / When does it break?
Prerequisite: Counting body runs, checks and updates, and nested loop limits
When is n × n not the number of inner body runs?
Changed version: Double n from 3 to 6, then use a triangle-shaped limit (j <= i). Find a case where the usual belief fails.
Answer: When the inner limit depends on the outer variable (a triangle shape), or when a loop exits early.

## B1-19-3: Work counts / What if a step is missing?
Prerequisite: Counting body runs, checks and updates, and nested loop limits
You leave out the final false check when counting a loop's checks. What did you miss?
Changed version: Double n from 3 to 6, then use a triangle-shaped limit (j <= i). Predict what goes wrong without the protective step.
Answer: The last check, the false one that ends the loop, still happens even though the body does not run.

## B1-19-4: Work counts / Defend the choice
Prerequisite: Counting body runs, checks and updates, and nested loop limits
Why count body runs, checks and updates separately?
Changed version: Double n from 3 to 6, then use a triangle-shaped limit (j <= i). Defend the choice against the most likely alternative.
Answer: They are different steps, and they happen different numbers of times.

## B1-19-5: Work counts / Use it in a new case
Prerequisite: Counting body runs, checks and updates, and nested loop limits
Work out the counts for n = 6.
Changed version: Double n from 3 to 6, then use a triangle-shaped limit (j <= i). Say what stays the same in the new case and what changes.
Answer: Two loops one after the other: 12 body runs and 14 checks. Nested, with fixed limits: 36 body runs and 49 checks (7 outer plus 42 inner).

## B1-19-6: Work counts / Spot the weak design
Prerequisite: Counting body runs, checks and updates, and nested loop limits
A chart gives every nested loop the same cost without reading its limits. Why is that weak?
Changed version: Double n from 3 to 6, then use a triangle-shaped limit (j <= i). Find the weakness even though the output is right.
Answer: The limits decide the cost: fixed, triangle-shaped or with an early exit, so read them. Formal cost notation comes later in the course.

## B1-20-1: Git snapshots / Why this way?
Prerequisite: Working files, staging, history, .gitignore and useful commits
Why check the staged changes (git diff --staged), not just your files?
Changed version: Stage version B, save version C, then commit. Say what decides the choice, and when the other choice would be right.
Answer: A commit saves what is staged. Edits made after git add are not included.

## B1-20-2: Git snapshots / When does it break?
Prerequisite: Working files, staging, history, .gitignore and useful commits
Show that saving a file is not the same as committing.
Changed version: Stage version B, save version C, then commit. Find a case where the usual belief fails.
Answer: If you save but do not git add and commit, the file changes but the history does not.

## B1-20-3: Git snapshots / What if a step is missing?
Prerequisite: Working files, staging, history, .gitignore and useful commits
You stop keeping .class files out of Git. What can end up in the history?
Changed version: Stage version B, save version C, then commit. Predict what goes wrong without the protective step.
Answer: Generated files. List them in .gitignore and check what is tracked.

## B1-20-4: Git snapshots / Defend the choice
Prerequisite: Working files, staging, history, .gitignore and useful commits
Why make small, clear commits instead of one big unexplained upload?
Changed version: Stage version B, save version C, then commit. Defend the choice against the most likely alternative.
Answer: Each tested, described commit shows what changed and why, and makes it easy to review or go back.

## B1-20-5: Git snapshots / Use it in a new case
Prerequisite: Working files, staging, history, .gitignore and useful commits
You git add a file, edit it again, then commit. What is in the commit?
Changed version: Stage version B, save version C, then commit. Say what stays the same in the new case and what changes.
Answer: The version you staged. The newer edit stays only in your files until you add it again.

## B1-20-6: Git snapshots / Spot the weak design
Prerequisite: Working files, staging, history, .gitignore and useful commits
A history has many empty commits with no explanations. Why is that weak?
Changed version: Stage version B, save version C, then commit. Find the weakness even though the output is right.
Answer: The number of commits proves nothing. Look for meaningful, tested snapshots.

## B1-21-1: Remote sharing / Why this way?
Prerequisite: origin, out-of-date copies, push, fetch and pull, keeping work safe
After checking that the commit IDs match, why still compile a fresh clone?
Changed version: Commit without pushing, then fetch on the receiving computer. Say what decides the choice, and when the other choice would be right.
Answer: Git copies source code and history, not compiled programs. Compiling what you received shows that it really works.

## B1-21-2: Remote sharing / When does it break?
Prerequisite: origin, out-of-date copies, push, fetch and pull, keeping work safe
Show that 'my status is clean' does not mean 'I match the server'.
Changed version: Commit without pushing, then fetch on the receiving computer. Find a case where the usual belief fails.
Answer: Someone else may have pushed since your last fetch, so your origin/main is out of date.

## B1-21-3: Remote sharing / What if a step is missing?
Prerequisite: origin, out-of-date copies, push, fetch and pull, keeping work safe
You save an edit but push without committing it. What reaches the server?
Changed version: Commit without pushing, then fetch on the receiving computer. Predict what goes wrong without the protective step.
Answer: Only commits. The saved but uncommitted edit stays on your computer.

## B1-21-4: Remote sharing / Defend the choice
Prerequisite: origin, out-of-date copies, push, fetch and pull, keeping work safe
Why let git pull --ff-only refuse, instead of forcing a push?
Changed version: Commit without pushing, then fetch on the receiving computer. Defend the choice against the most likely alternative.
Answer: The refusal keeps both versions safe so you can look at them. Forcing can overwrite someone's work.

## B1-21-5: Remote sharing / Use it in a new case
Prerequisite: origin, out-of-date copies, push, fetch and pull, keeping work safe
Moving from practising locally to a real hosted repository: what extra must you check?
Changed version: Commit without pushing, then fetch on the receiving computer. Say what stays the same in the new case and what changes.
Answer: The real account and owner, who has access, the shared commit IDs, and that someone else can clone, build and run it.

## B1-21-6: Remote sharing / Spot the weak design
Prerequisite: origin, out-of-date copies, push, fetch and pull, keeping work safe
Local output passes and origin is set, but nobody checked the hosted copy. Why is that not enough?
Changed version: Commit without pushing, then fetch on the receiving computer. Find the weakness even though the output is right.
Answer: origin is only a nickname and could point anywhere. Check the real address and that your commits arrived.
