# Java Marathon Block 1: your 120-day plan

Five learning days, then a revision day and an algorithm day. About one hour a day.

Each day ends with a short written test in the course website. Every answer must be correct to unlock the next day. Always continue from the first day you have not passed.

## Week 1

### [ ] Day 1: Thinking before Java (learning day, about 55 minutes)

Focus: Plan and hand-trace small tasks in plain English before touching any Java.

Tasks:

1. Before Java: inputs, steps and state
2. Before Java: choose a path

Done when:

- I can trace a plan step by step, and I can explain why a stored result keeps its old value until a step calculates it again.
- I can decide which path an IF/ELSE plan takes by checking each condition separately, then combining them with AND, OR or NOT.

### [ ] Day 2: Thinking before Java and Unit 01: How Java runs (learning day, about 65 minutes)

Focus: Plan and hand-trace small tasks in plain English before touching any Java. Install the JDK, compile by hand, look inside bytecode, read every word of main and read compiler errors.

Tasks:

1. Before Java: repeat and stop
2. Unit 01 · People write source code; the computer needs instructions
3. Unit 01 · Three names you will hear: JVM, JRE and JDK
4. Unit 01 · Install JDK 21 and check which Java your terminal finds

Done when:

- I can trace a repeating plan, including the final check that stops it, and explain why the stop signal is never counted.
- Source code is for people. javac checks and translates it into bytecode. The JVM runs the bytecode.
- JVM runs bytecode. JRE = JVM + libraries. JDK = runtime + developer tools. Programmers install the JDK.
- PATH decides which java and javac the terminal runs. JAVA_HOME tells other tools where a JDK lives. Check both; do not guess.

### [ ] Day 3: Unit 01: How Java runs (learning day, about 60 minutes)

Focus: Install the JDK, compile by hand, look inside bytecode, read every word of main and read compiler errors.

Tasks:

1. Unit 01 · Compile and run by hand, and watch the files change
2. Unit 01 · Look inside a .class file
3. Unit 01 · Read every word of the main method
4. Warm-up mission: Send your first signal (write it in your own file and run it)

Done when:

- Save, compile, run. javac reads Name.java and writes Name.class. java reads Name.class, but you type only the class name.
- Bytecode is real, simple instructions for the JVM. Each operating system has its own JVM, so one .class file runs on all of them.
- public class Name { public static void main(String[] args) { ... } } is the entry point the JVM looks for. Every word has a reason.

### [ ] Day 4: Unit 01: How Java runs (learning day, about 65 minutes)

Focus: Install the JDK, compile by hand, look inside bytecode, read every word of main and read compiler errors.

Tasks:

1. Unit 01 · Read a compiler error, and fix only the first one
2. Unit 01 · Write, compile and run a program from an empty file
3. Main mission: DayOnePlan (write it in your own file and run it)
4. Set up Git with steps 1-6 of the early Git guide, then commit DayOnePlan.java as your first commit

Done when:

- Location, description, pointer. Fix the first error, compile again, then read the new list.
- You can write a complete Java program from nothing and build it with the JDK's own tools. The IDE in the next unit will automate these same steps.

### [ ] Day 5: Unit 01: How Java runs and Unit 02: IntelliJ, compiler errors & the debugger (learning day, about 60 minutes)

Focus: Install the JDK, compile by hand, look inside bytecode, read every word of main and read compiler errors. Create an IntelliJ project, check run configurations, read errors in the IDE and step through a program.

Tasks:

1. Unit 01 · Explain it without looking
2. Unit 02 · An IDE does the steps you already know, faster
3. Unit 02 · Install IntelliJ IDEA and create a project
4. Unit 02 · Find your source, your bytecode and the IDE's settings
5. Unit 02 · Run a class and check what actually ran

Done when:

- The IDE is a convenience, not magic. Underneath it are the same source file, compiler, bytecode and JVM.
- The IDE automates save, compile and run with your JDK, and adds the debugger. Nothing about Java changes.
- New Project: Java, IntelliJ build system, JDK 21, no sample code. Then confirm the SDK in Project Structure.
- src holds what you write; out holds the bytecode the IDE builds; .idea and .iml are IDE settings. Edit only src.

### [ ] Day 6: Revision of week 1 (revision day, about 60 minutes)

Focus: Bring back everything from days 1-5 without notes, and repair anything that has slipped.

Tasks:

1. Recall: answer each "Pause and check" question again, without looking: People write source code; the computer needs instructions
2. Recall: answer each "Pause and check" question again, without looking: Three names you will hear: JVM, JRE and JDK
3. Recall: answer each "Pause and check" question again, without looking: Install JDK 21 and check which Java your terminal finds
4. Recall: answer each "Pause and check" question again, without looking: Compile and run by hand, and watch the files change
5. Recall: answer each "Pause and check" question again, without looking: Look inside a .class file
6. Recall: answer each "Pause and check" question again, without looking: Read every word of the main method
7. Prove it (Unit 01): the changed task from an empty file, with the lesson and reference closed

Done when:

- You answered the recall questions without looking, or went back to the step you missed.
- You predicted every drill before checking, and can say why any wrong prediction was wrong.
- You rebuilt a task from an empty file without opening the reference.

### [ ] Day 7: Algorithm day 1 (algorithm day, about 60 minutes)

Focus: Use everything learned so far to count work, find off-by-one mistakes and design small algorithms.

Tasks:

1. No-code challenge: redo the three thinking-first tasks with new numbers of your own, tracing every value in a table

Done when:

- For every drill you wrote the answer before opening it.
- For each count drill you can say what happens when the loop limit doubles.
- Any build listed above passes its checker and is committed.

## Week 2

### [ ] Day 8: Unit 02: IntelliJ, compiler errors & the debugger (learning day, about 50 minutes)

Focus: Create an IntelliJ project, check run configurations, read errors in the IDE and step through a program.

Tasks:

1. Unit 02 · Read compiler errors inside IntelliJ
2. Unit 02 · Pause a program and watch a value change
3. Unit 02 · The shortcuts worth learning now
4. Warm-up mission: Rescue the launch console (write it in your own file and run it)

Done when:

- Red marks and the Build window show javac's messages. Fix the first cause, rebuild, re-read. Use Alt+Enter only for fixes you can explain.
- Breakpoint, Debug, then Step Over one line at a time. The highlighted line has not run yet. Predict before every step.
- Run, Debug, breakpoint, Step Over, Resume, quick fix, reformat, comment, search. Nine shortcuts are enough for now.

### [ ] Day 9: Unit 02: IntelliJ, compiler errors & the debugger (learning day, about 50 minutes)

Focus: Create an IntelliJ project, check run configurations, read errors in the IDE and step through a program.

Tasks:

1. Unit 02 · Build, break, repair and debug in your own project
2. Unit 02 · Explain it without looking
3. Main mission: ToolCheck (write it in your own file and run it)

Done when:

- You can drive the whole cycle in the IDE and explain each step in terms of the JDK underneath.
- The IDE is the JDK with a better view. The debugger shows the state just before the highlighted line runs.

### [ ] Day 10: Unit 03: Variables & assignment (learning day, about 60 minutes)

Focus: Start with one quiz score. Learn why variables help and how to read, change and use them.

Tasks:

1. Unit 03 · Why does a program need a variable?
2. Unit 03 · Give that value a name in Java
3. Unit 03 · Read the value and show it
4. Unit 03 · Replace the current value

Drills: d001 (predict), d002 (predict)

Done when:

- A variable lets instructions refer to a value by a meaningful name.
- Read int score = 0; as: create a whole-number variable named score and start it at zero.
- A variable stores a value; println displays a value. Those are separate actions.
- Assignment replaces a variable's current value with the value supplied on the right.

### [ ] Day 11: Unit 03: Variables & assignment (learning day, about 30 minutes)

Focus: Start with one quiz score. Learn why variables help and how to read, change and use them.

Tasks:

1. Unit 03 · Use the old value to calculate the next one
2. Warm-up mission: Keep the arcade hearts (write it in your own file and run it)

Drills: d003 (predict), d004 (predict)

Done when:

- Read the old value, calculate the new value, then store the result.

### [ ] Day 12: Unit 03: Variables & assignment (learning day, about 65 minutes)

Focus: Start with one quiz score. Learn why variables help and how to read, change and use them.

Tasks:

1. Unit 03 · Put the idea into a real program
2. Unit 03 · Use two facts to calculate a third
3. Unit 03 · Follow one working program
4. Main mission: QuizPractice (write it in your own file and run it)

Drills: d005 (predict), d006 (predict)

Done when:

- You can now turn a changing piece of information into a named value, update it and show the result.

### [ ] Day 13: Revision of week 2 (revision day, about 60 minutes)

Focus: Bring back everything from days 8-12 without notes, and repair anything that has slipped.

Tasks:

1. Recall: answer each "Pause and check" question again, without looking: Read compiler errors inside IntelliJ
2. Recall: answer each "Pause and check" question again, without looking: Pause a program and watch a value change
3. Recall: answer each "Pause and check" question again, without looking: The shortcuts worth learning now
4. Recall: answer each "Pause and check" question again, without looking: Build, break, repair and debug in your own project
5. Recall: answer each "Pause and check" question again, without looking: Explain it without looking
6. Recall: answer each "Pause and check" question again, without looking: Why does a program need a variable?
7. Prove it (Unit 02): the changed task from an empty file, with the lesson and reference closed
8. Prove it (Unit 03): the changed task from an empty file, with the lesson and reference closed

Drills: d007 (predict), d008 (predict), d009 (predict), d010 (predict)

Done when:

- You answered the recall questions without looking, or went back to the step you missed.
- You predicted every drill before checking, and can say why any wrong prediction was wrong.
- You rebuilt a task from an empty file without opening the reference.

### [ ] Day 14: Algorithm day 2 (algorithm day, about 60 minutes)

Focus: Use everything learned so far to count work, find off-by-one mistakes and design small algorithms.

Tasks:

1. Design before code: write the plan for one drill below in plain English (input, steps, output), then trace it.

Drills: d011 (predict), d161 (predict), d162 (predict), d163 (predict), d164 (predict), d165 (predict)

Done when:

- For every drill you wrote the answer before opening it.
- For each count drill you can say what happens when the loop limit doubles.
- Any build listed above passes its checker and is committed.

## Week 3

### [ ] Day 15: Unit 03: Variables & assignment (learning day, about 70 minutes)

Focus: Start with one quiz score. Learn why variables help and how to read, change and use them.

Tasks:

1. Unit 03 · Finish a small calculation
2. Unit 03 · Build a reading tracker

Drills: d166 (predict), d167 (predict)

Done when:

- You can explain each step above in your own words, without looking.

### [ ] Day 16: Unit 03: Variables & assignment and Unit 04: Arithmetic & integer division (learning day, about 70 minutes)

Focus: Start with one quiz score. Learn why variables help and how to read, change and use them. Choose a calculation, count full groups and explain leftovers with tested Java programs.

Tasks:

1. Unit 03 · Diagnose a mistake
2. Unit 03 · Explain it without looking
3. Unit 04 · Start with the question, then choose the operation
4. Unit 04 · Java follows an order inside a calculation
5. Unit 04 · Integer division counts the full groups

Drills: d012 (predict), d013 (predict)

Done when:

- Choose the operation from the story. Use meaningful names for the facts and the result.
- Work out multiplication before addition. Use parentheses to show the grouping you intend.
- For non-negative item counts and a positive group size, / gives the number of complete groups.

### [ ] Day 17: Unit 04: Arithmetic & integer division (learning day, about 45 minutes)

Focus: Choose a calculation, count full groups and explain leftovers with tested Java programs.

Tasks:

1. Unit 04 · Remainder answers the second question
2. Unit 04 · Read a complete packing program
3. Warm-up mission: Pack the loot pouch (write it in your own file and run it)

Drills: d014 (predict), d015 (predict)

Done when:

- / counts the complete groups. % counts the leftover items.
- Trace first, then use Java to check your prediction. Change an input to test your reasoning.

### [ ] Day 18: Unit 04: Arithmetic & integer division (learning day, about 65 minutes)

Focus: Choose a calculation, count full groups and explain leftovers with tested Java programs.

Tasks:

1. Unit 04 · Plan bracelets from a written requirement
2. Unit 04 · Explain the mistake, then try a fresh problem
3. Main mission: BraceletPlanner (write it in your own file and run it)

Drills: d016 (predict), d017 (predict)

Done when:

- A reusable calculation answers the requirement even when the starting numbers change.
- Check what each answer means, explain mistakes, and solve a changed problem after a break.

### [ ] Day 19: Unit 05: Types, names & conversions (learning day, about 55 minutes)

Focus: Choose suitable types and names, keep the decimal part of averages, and explain what can go wrong when converting.

Tasks:

1. Unit 05 · The kind of value matters
2. Unit 05 · Names and yes-or-no facts are different kinds of values
3. Unit 05 · A useful name helps another person read the code

Drills: d036 (predict), d037 (predict)

Done when:

- Choose the type from the information you need to preserve.
- Use String for text and boolean for a true-or-false fact. Quotation marks change the kind of value.
- Choose a name that explains the value's purpose, then use the same spelling everywhere.

### [ ] Day 20: Revision of week 3 (revision day, about 60 minutes)

Focus: Bring back everything from days 15-19 without notes, and repair anything that has slipped.

Tasks:

1. Recall: answer each "Pause and check" question again, without looking: Finish a small calculation
2. Recall: answer each "Pause and check" question again, without looking: Build a reading tracker
3. Recall: answer each "Pause and check" question again, without looking: Diagnose a mistake
4. Recall: answer each "Pause and check" question again, without looking: Explain it without looking
5. Recall: answer each "Pause and check" question again, without looking: Start with the question, then choose the operation
6. Recall: answer each "Pause and check" question again, without looking: Java follows an order inside a calculation
7. Prove it (Unit 03): the changed task from an empty file, with the lesson and reference closed
8. Prove it (Unit 04): the changed task from an empty file, with the lesson and reference closed

Drills: d018 (predict), d019 (predict), d020 (predict), d021 (predict)

Done when:

- You answered the recall questions without looking, or went back to the step you missed.
- You predicted every drill before checking, and can say why any wrong prediction was wrong.
- You rebuilt a task from an empty file without opening the reference.

### [ ] Day 21: Algorithm day 3 (algorithm day, about 60 minutes)

Focus: Use everything learned so far to count work, find off-by-one mistakes and design small algorithms.

Tasks:

1. Design before code: write the plan for one drill below in plain English (input, steps, output), then trace it.

Drills: d296 (bug), d297 (bug), d022 (predict), d023 (predict), d024 (predict), d025 (predict)

Done when:

- For every drill you wrote the answer before opening it.
- For each count drill you can say what happens when the loop limit doubles.
- Any build listed above passes its checker and is committed.

## Week 4

### [ ] Day 22: Unit 05: Types, names & conversions (learning day, about 70 minutes)

Focus: Choose suitable types and names, keep the decimal part of averages, and explain what can go wrong when converting.

Tasks:

1. Unit 05 · The destination cannot recover a discarded fraction
2. Unit 05 · A cast can discard information
3. Unit 05 · Numeric types have limits
4. Warm-up mission: Measure the training average (write it in your own file and run it)

Drills: d038 (predict), d039 (predict)

Done when:

- Work out the expression's types first. Converting after information was lost cannot bring it back.
- A cast is a deliberate conversion, not a universal way to fix a compiler error.
- Choose a suitable representation and test its limits; compilation alone does not prove correctness.

### [ ] Day 23: Unit 05: Types, names & conversions (learning day, about 60 minutes)

Focus: Choose suitable types and names, keep the decimal part of averages, and explain what can go wrong when converting.

Tasks:

1. Unit 05 · Build a small learning summary
2. Unit 05 · Write a reading-session summary
3. Main mission: ReadingSummary (write it in your own file and run it)

Drills: d040 (predict), d041 (predict)

Done when:

- The type states what can be stored; the name explains its purpose; the expression determines its value.
- Demonstrate understanding by choosing the representation and adapting the program, not by copying its output.

### [ ] Day 24: Unit 05: Types, names & conversions and Unit 06: Keyboard input (learning day, about 45 minutes)

Focus: Choose suitable types and names, keep the decimal part of averages, and explain what can go wrong when converting. Prompt, read complete lines, parse whole-number text and rerun a program with new answers.

Tasks:

1. Unit 05 · Explain where the fraction was lost
2. Unit 06 · Let the person supply the value
3. Unit 06 · Give the program a way to read input

Drills: d042 (predict), d043 (predict)

Done when:

- Locate the operation that lost information. A later conversion cannot undo it.
- Prompt, read, store and use are separate actions.
- Create one reader, then call its operations when the program needs an answer.

### [ ] Day 25: Unit 06: Keyboard input (learning day, about 60 minutes)

Focus: Prompt, read complete lines, parse whole-number text and rerun a program with new answers.

Tasks:

1. Unit 06 · Reading a line can pause the program
2. Unit 06 · The text 11 is not yet the number 11
3. Warm-up mission: Build a player check-in (write it in your own file and run it)

Drills: d026 (predict), d027 (predict)

Done when:

- A read waits for a line, returns its text, and only then lets the next instruction run.
- Read a line as text, parse the numeric text, then calculate with the resulting number.

### [ ] Day 26: Unit 06: Keyboard input (learning day, about 35 minutes)

Focus: Prompt, read complete lines, parse whole-number text and rerun a program with new answers.

Tasks:

1. Unit 06 · Ask for a name and two counts
2. Unit 06 · Waiting, bad text and invalid task values are different

Drills: d028 (predict), d029 (predict)

Done when:

- The same source and compiled program can work with different input on each run.
- Distinguish reading, parsing and task validation. Repair the stage that actually failed.

### [ ] Day 27: Revision of week 4 (revision day, about 60 minutes)

Focus: Bring back everything from days 22-26 without notes, and repair anything that has slipped.

Tasks:

1. Recall: answer each "Pause and check" question again, without looking: The destination cannot recover a discarded fraction
2. Recall: answer each "Pause and check" question again, without looking: A cast can discard information
3. Recall: answer each "Pause and check" question again, without looking: Numeric types have limits
4. Recall: answer each "Pause and check" question again, without looking: Build a small learning summary
5. Recall: answer each "Pause and check" question again, without looking: Write a reading-session summary
6. Recall: answer each "Pause and check" question again, without looking: Explain where the fraction was lost
7. Prove it (Unit 05): the changed task from an empty file, with the lesson and reference closed

Drills: d044 (predict), d045 (predict), d046 (predict), d047 (predict), d030 (predict), d031 (predict)

Done when:

- You answered the recall questions without looking, or went back to the step you missed.
- You predicted every drill before checking, and can say why any wrong prediction was wrong.
- You rebuilt a task from an empty file without opening the reference.

### [ ] Day 28: Algorithm day 4 (algorithm day, about 60 minutes)

Focus: Use everything learned so far to count work, find off-by-one mistakes and design small algorithms.

Tasks:

1. Design before code: write the plan for one drill below in plain English (input, steps, output), then trace it.

Drills: d190 (predict), d191 (predict), d192 (predict), d193 (predict), d194 (predict), d195 (predict)

Done when:

- For every drill you wrote the answer before opening it.
- For each count drill you can say what happens when the loop limit doubles.
- Any build listed above passes its checker and is committed.

## Week 5

### [ ] Day 29: Unit 06: Keyboard input (learning day, about 65 minutes)

Focus: Prompt, read complete lines, parse whole-number text and rerun a program with new answers.

Tasks:

1. Unit 06 · Plan baskets from answers supplied at runtime
2. Unit 06 · Follow the values from text to output
3. Main mission: BasketPlanner (write it in your own file and run it)

Drills: d032 (predict), d033 (predict)

Done when:

- New input should change the result through your variables and calculations, without hard-coded answers.
- Trace the whole path: supplied line, stored text, parsed number, calculation and printed result.

### [ ] Day 30: Unit 07: Comparisons & boolean expressions (learning day, about 70 minutes)

Focus: Translate rules into comparisons, combine boolean answers, trace short-circuiting and test boundaries.

Tasks:

1. Unit 07 · Let an expression answer a question
2. Unit 07 · Translate the exact words of the rule
3. Unit 07 · Equality asks; assignment stores
4. Unit 07 · Use && when every requirement must hold

Drills: d050 (predict), d051 (predict)

Done when:

- A comparison turns a question about values into a boolean answer.
- Test just below, exactly at and just above a boundary.
- Use == to ask equality and = to store; stored answers change only when assigned again.
- For an inclusive range, require both the lower and upper conditions.

### [ ] Day 31: Unit 07: Comparisons & boolean expressions (learning day, about 70 minutes)

Focus: Translate rules into comparisons, combine boolean answers, trace short-circuiting and test boundaries.

Tasks:

1. Unit 07 · Express alternatives and reverse an answer
2. Unit 07 · Sometimes the left answer is enough
3. Unit 07 · Ask whether two strings have the same contents
4. Warm-up mission: Check the challenge pass (write it in your own file and run it)

Drills: d052 (predict), d053 (predict)

Done when:

- Use || for at least one requirement and ! to reverse a boolean answer.
- Trace left to right; place a necessary guard before the operation it protects.
- For text-content equality, use equals and make case/space requirements explicit.

### [ ] Day 32: Unit 07: Comparisons & boolean expressions (learning day, about 70 minutes)

Focus: Translate rules into comparisons, combine boolean answers, trace short-circuiting and test boundaries.

Tasks:

1. Unit 07 · Explain each answer in a complete program
2. Unit 07 · Translate a fresh requirement independently
3. Main mission: ParcelCheck (write it in your own file and run it)

Drills: d054 (predict), d055 (predict)

Done when:

- Separate the individual rules, their combined answer and the operation that needs valid inputs.
- Translate each requirement, test counterexamples, then explain a fresh rule change.

### [ ] Day 33: Unit 07: Comparisons & boolean expressions and Unit 08: Decisions with if/else (learning day, about 70 minutes)

Focus: Translate rules into comparisons, combine boolean answers, trace short-circuiting and test boundaries. Choose actions with if/else, trace branches and write ordered advice from input rules.

Tasks:

1. Unit 07 · Check what was stored and what is evaluated now
2. Unit 08 · Run a block only when its condition is true
3. Unit 08 · Give the false case its own action
4. Unit 08 · Follow a run one action at a time

Drills: d056 (predict), d057 (predict)

Done when:

- Read the current stored values and evaluate only the expressions that actually run.
- Evaluate the condition, run or skip its block, then continue after the block.
- An if/else selects one alternative, then execution continues after the entire choice.
- Trace evaluation, selected statements and the common continuation in their actual order.

### [ ] Day 34: Revision of week 5 (revision day, about 60 minutes)

Focus: Bring back everything from days 29-33 without notes, and repair anything that has slipped.

Tasks:

1. Recall: answer each "Pause and check" question again, without looking: Plan baskets from answers supplied at runtime
2. Recall: answer each "Pause and check" question again, without looking: Follow the values from text to output
3. Recall: answer each "Pause and check" question again, without looking: Let an expression answer a question
4. Recall: answer each "Pause and check" question again, without looking: Translate the exact words of the rule
5. Recall: answer each "Pause and check" question again, without looking: Equality asks; assignment stores
6. Recall: answer each "Pause and check" question again, without looking: Use && when every requirement must hold
7. Prove it (Unit 06): the changed task from an empty file, with the lesson and reference closed
8. Prove it (Unit 07): the changed task from an empty file, with the lesson and reference closed

Drills: d058 (predict), d059 (predict), d060 (predict), d061 (predict), d034 (predict), d035 (predict)

Done when:

- You answered the recall questions without looking, or went back to the step you missed.
- You predicted every drill before checking, and can say why any wrong prediction was wrong.
- You rebuilt a task from an empty file without opening the reference.

### [ ] Day 35: Algorithm day 5 (algorithm day, about 60 minutes)

Focus: Use everything learned so far to count work, find off-by-one mistakes and design small algorithms.

Tasks:

1. Design before code: write the plan for one drill below in plain English (input, steps, output), then trace it.

Drills: d298 (bug), d062 (predict), d063 (predict), d064 (predict), d065 (predict), d066 (predict)

Done when:

- For every drill you wrote the answer before opening it.
- For each count drill you can say what happens when the loop limit doubles.
- Any build listed above passes its checker and is committed.

## Week 6

### [ ] Day 36: Unit 08: Decisions with if/else (learning day, about 55 minutes)

Focus: Choose actions with if/else, trace branches and write ordered advice from input rules.

Tasks:

1. Unit 08 · Assign a value that is needed after the choice
2. Unit 08 · Put overlapping conditions in the right order
3. Unit 08 · Know when more than one action may run
4. Warm-up mission: Open the potion stall (write it in your own file and run it)

Drills: d067 (predict), d068 (predict)

Done when:

- Declare a result where it will be used, and provide a meaningful value on every required path.
- For overlapping alternatives, order conditions to match the intended priority.
- One chain selects an alternative; separate if statements can select multiple actions.

### [ ] Day 37: Unit 08: Decisions with if/else (learning day, about 40 minutes)

Focus: Choose actions with if/else, trace branches and write ordered advice from input rules.

Tasks:

1. Unit 08 · Find a decision that compiles but behaves incorrectly
2. Unit 08 · Handle an invalid count before classifying progress

Drills: d069 (predict), d070 (predict)

Done when:

- Braces and statement endings control execution; a plausible indentation is not enough.
- Handle invalid values deliberately, then classify valid ones in the required order.

### [ ] Day 38: Unit 08: Decisions with if/else (learning day, about 60 minutes)

Focus: Choose actions with if/else, trace branches and write ordered advice from input rules.

Tasks:

1. Unit 08 · Choose one message when several rules may fail
2. Unit 08 · A chosen branch can change a value without choosing again
3. Main mission: ParcelDecision (write it in your own file and run it)

Drills: d071 (predict), d072 (predict)

Done when:

- Make priority explicit, select one response, and test the case where requirements overlap or fail together.
- Select the branch when its condition is reached; later changes do not reselect that same if/else.

### [ ] Day 39: Unit 09: Boundaries & debugging (learning day, about 70 minutes)

Focus: Pick test values at the edges, reproduce a bug, trace its cause and check that your fix works.

Tasks:

1. Unit 09 · Write the expected result before looking at the actual one
2. Unit 09 · Test the regions and the places where the answer changes
3. Unit 09 · Keep other requirements satisfied while testing one condition
4. Unit 09 · Run an intentionally faulty program with a revealing input
5. Unit 09 · Find the first wrong condition, not just the final wrong message

Drills: d168 (predict), d169 (predict)

Done when:

- Requirement first, expected result second, actual run third.
- Test representative regions and exact boundaries; one does not replace the other.
- Reach the rule you intend to test; test competing failures separately.
- Make a failure repeatable before trying to fix it.

### [ ] Day 40: Unit 09: Boundaries & debugging (learning day, about 30 minutes)

Focus: Pick test values at the edges, reproduce a bug, trace its cause and check that your fix works.

Tasks:

1. Unit 09 · Keep earlier cases so a repair cannot quietly break them
2. Unit 09 · Separate source, build, input and logic problems
3. Warm-up mission: Catch the missing last seat (write it in your own file and run it)

Drills: d170 (predict), d171 (predict)

Done when:

- Keep the failing case and earlier correct cases in the test set after a repair.
- Check what was saved, compiled, run and typed in before blaming a condition.

### [ ] Day 41: Revision of week 6 (revision day, about 60 minutes)

Focus: Bring back everything from days 36-40 without notes, and repair anything that has slipped.

Tasks:

1. Recall: answer each "Pause and check" question again, without looking: Assign a value that is needed after the choice
2. Recall: answer each "Pause and check" question again, without looking: Put overlapping conditions in the right order
3. Recall: answer each "Pause and check" question again, without looking: Know when more than one action may run
4. Recall: answer each "Pause and check" question again, without looking: Find a decision that compiles but behaves incorrectly
5. Recall: answer each "Pause and check" question again, without looking: Handle an invalid count before classifying progress
6. Recall: answer each "Pause and check" question again, without looking: Choose one message when several rules may fail
7. Prove it (Unit 08): the changed task from an empty file, with the lesson and reference closed

Drills: d210 (predict), d211 (predict), d212 (predict), d213 (predict), d172 (predict), d173 (predict)

Done when:

- You answered the recall questions without looking, or went back to the step you missed.
- You predicted every drill before checking, and can say why any wrong prediction was wrong.
- You rebuilt a task from an empty file without opening the reference.

### [ ] Day 42: Algorithm day 6 (algorithm day, about 60 minutes)

Focus: Use everything learned so far to count work, find off-by-one mistakes and design small algorithms.

Tasks:

1. Build 1: Unit converter. Write your expected outputs first, then build, check and commit.
2. Design before code: write the plan for one drill below in plain English (input, steps, output), then trace it.

Drills: d214 (predict), d215 (predict), d216 (predict), d217 (predict), d218 (predict), d219 (predict)

Done when:

- For every drill you wrote the answer before opening it.
- For each count drill you can say what happens when the loop limit doubles.
- Any build listed above passes its checker and is committed.

## Week 7

### [ ] Day 43: Unit 09: Boundaries & debugging (learning day, about 65 minutes)

Focus: Pick test values at the edges, reproduce a bug, trace its cause and check that your fix works.

Tasks:

1. Unit 09 · Find three defects in workshop booking
2. Unit 09 · Leave a useful debugging record and test a new limit
3. Main mission: WorkshopBooking (write it in your own file and run it)

Drills: d174 (predict), d175 (predict)

Done when:

- Use a failing example to justify each fix, then keep that example as a test you rerun.
- Keep code, requirements and expected results in step, and be able to explain why your fix is right.

### [ ] Day 44: Unit 09: Boundaries & debugging and Unit 10: Your first independent checkpoint (learning day, about 65 minutes)

Focus: Pick test values at the edges, reproduce a bug, trace its cause and check that your fix works. Read code you have not seen, write a practice planner, fix a bug and choose what to practise next.

Tasks:

1. Unit 09 · Distinguish a passing middle value from a correct boundary
2. Unit 10 · Save what you can do before getting help
3. Unit 10 · Predict KitTrace without running it first
4. Unit 10 · Plan practice sessions from three input lines
5. Main mission: Independent checkpoint (write it in your own file and run it)

Drills: d176 (predict), d177 (predict)

Done when:

- A passing middle value cannot tell you whether either endpoint is correct.
- An honest attempt, with or without help, teaches you more than a copied perfect answer.
- A trace explains the values a program stores, not only the message it eventually prints.
- Build from the input rules and required outputs; keep calculations on a path where they are valid.

### [ ] Day 45: Unit 10: Your first independent checkpoint (learning day, about 70 minutes)

Focus: Read code you have not seen, write a practice planner, fix a bug and choose what to practise next.

Tasks:

1. Unit 10 · Repair AccessDecision using a concrete failure
2. Unit 10 · Use hints and references after saving tasks A-C
3. Unit 10 · Judge each skill separately and practise the gap

Drills: d178 (predict), d179 (predict)

Done when:

- A fix needs a failing example, a reason, and a rerun that now passes.
- Use feedback to identify a skill to practise, not just a line to copy.
- Practise the specific skill you were missing, then try a new problem to check.

### [ ] Day 46: Unit 10: Your first independent checkpoint and Unit 11: Repetition with while (learning day, about 60 minutes)

Focus: Read code you have not seen, write a practice planner, fix a bug and choose what to practise next. Trace repeated tests and updates, accumulate values and read a requested number of records.

Tasks:

1. Unit 10 · Change the planner limit and the review threshold
2. Unit 10 · Plan your reviews: finishing is not the same as mastering
3. Unit 11 · Replace repeated statements with a repeatable rule
4. Unit 11 · Identify setup, test, body, update and continuation
5. Warm-up mission: Design the bonus round (write it in your own file and run it)

Drills: d073 (predict), d074 (predict)

Done when:

- If you can handle a changed requirement, you really understand the reasoning.
- Finishing, doing it alone and remembering it later are three different things.
- A loop repeats one body by testing a condition again.
- Read the braces: setup happens once, the body repeats, and continuation follows exit.

### [ ] Day 47: Unit 11: Repetition with while (learning day, about 55 minutes)

Focus: Trace repeated tests and updates, accumulate values and read a requested number of records.

Tasks:

1. Unit 11 · Include the final false test and the zero-iteration case
2. Unit 11 · Explain how the loop reaches a false condition
3. Unit 11 · Give the counter and the total different jobs
4. Warm-up mission: Count the treasure ladder (write it in your own file and run it)

Drills: d075 (predict), d076 (predict)

Done when:

- Count successful body entries and the extra false test that ends this loop.
- Name the changing value and show how it makes the next test eventually false.
- Initialise a running total once before the loop; update it inside.

### [ ] Day 48: Revision of week 7 (revision day, about 60 minutes)

Focus: Bring back everything from days 43-47 without notes, and repair anything that has slipped.

Tasks:

1. Recall: answer each "Pause and check" question again, without looking: Find three defects in workshop booking
2. Recall: answer each "Pause and check" question again, without looking: Leave a useful debugging record and test a new limit
3. Recall: answer each "Pause and check" question again, without looking: Distinguish a passing middle value from a correct boundary
4. Recall: answer each "Pause and check" question again, without looking: Save what you can do before getting help
5. Recall: answer each "Pause and check" question again, without looking: Predict KitTrace without running it first
6. Recall: answer each "Pause and check" question again, without looking: Plan practice sessions from three input lines
7. Prove it (Unit 09): the changed task from an empty file, with the lesson and reference closed
8. Prove it (Unit 10): the changed task from an empty file, with the lesson and reference closed

Drills: d077 (predict), d078 (count), d079 (count), d080 (count), d180 (predict), d181 (predict)

Done when:

- You answered the recall questions without looking, or went back to the step you missed.
- You predicted every drill before checking, and can say why any wrong prediction was wrong.
- You rebuilt a task from an empty file without opening the reference.

### [ ] Day 49: Algorithm day 7 (algorithm day, about 60 minutes)

Focus: Use everything learned so far to count work, find off-by-one mistakes and design small algorithms.

Tasks:

1. Build 2: Grade calculator. Write your expected outputs first, then build, check and commit.
2. Design before code: write the plan for one drill below in plain English (input, steps, output), then trace it.

Drills: d154 (bug), d155 (bug), d159 (bug), d081 (predict), d082 (predict), d220 (predict)

Done when:

- For every drill you wrote the answer before opening it.
- For each count drill you can say what happens when the loop limit doubles.
- Any build listed above passes its checker and is committed.

## Week 8

### [ ] Day 50: Unit 11: Repetition with while (learning day, about 40 minutes)

Focus: Trace repeated tests and updates, accumulate values and read a requested number of records.

Tasks:

1. Unit 11 · Use each new line as the next contribution
2. Unit 11 · Decide whether to add a record, then advance

Drills: d221 (predict), d222 (predict)

Done when:

- Read inside the body to obtain a new value for each requested record.
- Process each requested record once, even when its contribution is rejected.

### [ ] Day 51: Unit 11: Repetition with while (learning day, about 60 minutes)

Focus: Trace repeated tests and updates, accumulate values and read a requested number of records.

Tasks:

1. Unit 11 · Add valid minutes across a requested number of sessions
2. Unit 11 · Use zero, one, many and skipped records to expose faults
3. Main mission: PracticeMinutes (write it in your own file and run it)

Drills: d223 (predict), d224 (predict)

Done when:

- Separate the input count, current record, accepted contribution and running total.
- Check the number of visits, the contributions and the exit path separately.

### [ ] Day 52: Unit 11: Repetition with while and Unit 12: Counted loops with for (learning day, about 65 minutes)

Focus: Trace repeated tests and updates, accumulate values and read a requested number of records. Trace for-loop headers, choose start and end values that match, and build a tested weekly savings plan.

Tasks:

1. Unit 11 · Explain a loop that counts down
2. Unit 12 · Group the three parts of a counting loop
3. Unit 12 · Read setup; condition; update
4. Unit 12 · Watch setup once and the final false test

Drills: d083 (count), d084 (count)

Done when:

- A stopping explanation connects the update with the condition.
- A for header makes a counting rule easy to inspect.
- Written position is not execution order: the header update follows the body.
- Include setup, each update, and the final false test in your trace.

### [ ] Day 53: Unit 12: Counted loops with for (learning day, about 70 minutes)

Focus: Trace for-loop headers, choose start and end values that match, and build a tested weekly savings plan.

Tasks:

1. Unit 12 · Match the starting value to the endpoint
2. Unit 12 · Give the counter and the accumulated result their own scope
3. Unit 12 · Count down and move in steps
4. Unit 12 · Preserve the reading log behaviour
5. Warm-up mission: Light the even beacons (write it in your own file and run it)

Drills: d085 (count), d086 (count)

Done when:

- A start value and comparison work as a pair.
- A header counter ends with the loop; a result needed afterwards belongs outside.
- Reason about the next stored value, not only the first printed value.
- When you rewrite a loop as a for loop, keep the same reads, updates, output and the case where it runs zero times.

### [ ] Day 54: Unit 12: Counted loops with for (learning day, about 60 minutes)

Focus: Trace for-loop headers, choose start and end values that match, and build a tested weekly savings plan.

Tasks:

1. Unit 12 · Print the balance after every planned week
2. Unit 12 · Expose wrong bounds, order and repeated updates
3. Main mission: SavingsPlan (write it in your own file and run it)

Drills: d087 (count), d088 (count)

Done when:

- Keep the weekly update, weekly display and final summary in their correct positions.
- A correct total is not enough; check every weekly row and every rejected value.

### [ ] Day 55: Revision of week 8 (revision day, about 60 minutes)

Focus: Bring back everything from days 50-54 without notes, and repair anything that has slipped.

Tasks:

1. Recall: answer each "Pause and check" question again, without looking: Use each new line as the next contribution
2. Recall: answer each "Pause and check" question again, without looking: Decide whether to add a record, then advance
3. Recall: answer each "Pause and check" question again, without looking: Add valid minutes across a requested number of sessions
4. Recall: answer each "Pause and check" question again, without looking: Use zero, one, many and skipped records to expose faults
5. Recall: answer each "Pause and check" question again, without looking: Explain a loop that counts down
6. Recall: answer each "Pause and check" question again, without looking: Group the three parts of a counting loop
7. Prove it (Unit 11): the changed task from an empty file, with the lesson and reference closed
8. Prove it (Unit 12): the changed task from an empty file, with the lesson and reference closed

Drills: d089 (count), d090 (count), d091 (count), d092 (count), d182 (predict), d183 (predict)

Done when:

- You answered the recall questions without looking, or went back to the step you missed.
- You predicted every drill before checking, and can say why any wrong prediction was wrong.
- You rebuilt a task from an empty file without opening the reference.

### [ ] Day 56: Algorithm day 8 (algorithm day, about 60 minutes)

Focus: Use everything learned so far to count work, find off-by-one mistakes and design small algorithms.

Tasks:

1. Design before code: write the plan for one drill below in plain English (input, steps, output), then trace it.

Drills: d093 (count), d094 (count), d095 (count), d096 (count), d151 (bug), d152 (bug)

Done when:

- For every drill you wrote the answer before opening it.
- For each count drill you can say what happens when the loop limit doubles.
- Any build listed above passes its checker and is committed.

## Week 9

### [ ] Day 57: Unit 12: Counted loops with for and Unit 13: Input loops and stopping rules (learning day, about 70 minutes)

Focus: Trace for-loop headers, choose start and end values that match, and build a tested weekly savings plan. Read until a stop value, retry rejected numbers, trace do/while and build a tested practice log.

Tasks:

1. Unit 12 · Explain an unfamiliar step-size total
2. Unit 13 · Decide what ends the repetition
3. Unit 13 · Give the first condition a value to inspect
4. Unit 13 · Watch a new input change the next test
5. Unit 13 · Make every continuing path reach another read

Drills: d097 (predict), d098 (predict)

Done when:

- Explain the sequence and each update, then check the output.
- Write the stopping rule in words before choosing a condition.
- Read once before the first test, then refresh the tested value after processing.
- Count consumed input lines separately from accepted records.

### [ ] Day 58: Unit 13: Input loops and stopping rules (learning day, about 50 minutes)

Focus: Read until a stop value, retry rejected numbers, trace do/while and build a tested practice log.

Tasks:

1. Unit 13 · Ask again until a parsed value is acceptable
2. Unit 13 · Put the test after a body that must run once
3. Unit 13 · Check for the stop signal before accepting data
4. Warm-up mission: Keep the expedition log (write it in your own file and run it)

Drills: d100 (predict), d101 (predict)

Done when:

- Retry while the current value is invalid; continue after a valid value arrives.
- do/while executes its body before its first condition test.
- Stopping, rejecting and accepting are three different outcomes.

### [ ] Day 59: Unit 13: Input loops and stopping rules (learning day, about 75 minutes)

Focus: Read until a stop value, retry rejected numbers, trace do/while and build a tested practice log.

Tasks:

1. Unit 13 · Record valid minutes until the learner finishes
2. Unit 13 · Use inputs that distinguish a signal from data
3. Unit 13 · Trace a body before its condition
4. Main mission: PracticeLog (write it in your own file and run it)

Drills: d102 (predict), d103 (predict)

Done when:

- Do not count the stop value, keep earlier totals, and read a new value on every path that continues.
- A stopping-rule change affects the condition, prompt, accepted policy and tests.
- For do/while, execute the body once before deciding whether to repeat.

### [ ] Day 60: Unit 14: Nested loops and loop control (learning day, about 65 minutes)

Focus: Trace inner and outer progress, explain break and continue, and build a tested workshop seating plan.

Tasks:

1. Unit 14 · List seats one row at a time
2. Unit 14 · Follow one complete inner loop
3. Unit 14 · Watch setup, tests and updates at both levels
4. Unit 14 · Separate a row count from the whole total
5. Warm-up mission: Label the arena seats (write it in your own file and run it)

Drills: d048 (predict), d049 (predict)

Done when:

- Describe one outer task, then the smaller task repeated inside it.
- Finish the current inner run before advancing the outer counter.
- Count body visits, setups and condition tests separately.
- Reset a value at the level whose work it measures.

### [ ] Day 61: Unit 14: Nested loops and loop control (learning day, about 55 minutes)

Focus: Trace inner and outer progress, explain break and continue, and build a tested workshop seating plan.

Tasks:

1. Unit 14 · Use continue to skip the rest of one body visit
2. Unit 14 · Use break when one loop has done its job
3. Unit 14 · Keep inner control separate from outer progress

Drills: d106 (count), d107 (count)

Done when:

- continue skips the remainder of this body visit; the loop may run again.
- break leaves one loop immediately; the code after that loop still runs.
- An inner break or continue does not automatically control the outer loop.

### [ ] Day 62: Revision of week 9 (revision day, about 60 minutes)

Focus: Bring back everything from days 57-61 without notes, and repair anything that has slipped.

Tasks:

1. Recall: answer each "Pause and check" question again, without looking: Explain an unfamiliar step-size total
2. Recall: answer each "Pause and check" question again, without looking: Decide what ends the repetition
3. Recall: answer each "Pause and check" question again, without looking: Give the first condition a value to inspect
4. Recall: answer each "Pause and check" question again, without looking: Watch a new input change the next test
5. Recall: answer each "Pause and check" question again, without looking: Make every continuing path reach another read
6. Recall: answer each "Pause and check" question again, without looking: Ask again until a parsed value is acceptable
7. Prove it (Unit 13): the changed task from an empty file, with the lesson and reference closed

Drills: d099 (predict), d104 (predict), d105 (predict), d108 (count), d184 (predict), d185 (predict)

Done when:

- You answered the recall questions without looking, or went back to the step you missed.
- You predicted every drill before checking, and can say why any wrong prediction was wrong.
- You rebuilt a task from an empty file without opening the reference.

### [ ] Day 63: Algorithm day 9 (algorithm day, about 60 minutes)

Focus: Use everything learned so far to count work, find off-by-one mistakes and design small algorithms.

Tasks:

1. Build 3: Number-guessing game. Write your expected outputs first, then build, check and commit.
2. Design before code: write the plan for one drill below in plain English (input, steps, output), then trace it.

Drills: d109 (count), d110 (count), d111 (count), d153 (bug), d156 (bug), d157 (bug)

Done when:

- For every drill you wrote the answer before opening it.
- For each count drill you can say what happens when the loop limit doubles.
- Any build listed above passes its checker and is committed.

## Week 10

### [ ] Day 64: Unit 14: Nested loops and loop control (learning day, about 70 minutes)

Focus: Trace inner and outer progress, explain break and continue, and build a tested workshop seating plan.

Tasks:

1. Unit 14 · Assign seats while respecting two rules
2. Unit 14 · Choose cases that expose nesting mistakes
3. Main mission: WorkshopSeats (write it in your own file and run it)

Drills: d112 (predict), d113 (predict)

Done when:

- Start each row's count fresh, but keep one total for the whole plan.
- Test the path that is skipped or stopped, as well as the final number.

### [ ] Day 65: Unit 14: Nested loops and loop control and Unit 15: Debugging loops with breakpoints (learning day, about 70 minutes)

Focus: Trace inner and outer progress, explain break and continue, and build a tested workshop seating plan. Pause a program with jdb, look at its stored values, find a total that is wrongly reset and fix it.

Tasks:

1. Unit 14 · Trace skipped work on a fresh fragment
2. Unit 15 · Reproduce a small failing run
3. Unit 15 · Compile information the debugger can inspect
4. Unit 15 · The indicated statement has not executed yet
5. Unit 15 · Compare Next with Continue

Drills: d114 (predict), d115 (predict)

Done when:

- Trace the next executed statement; do not infer it from a keyword's name.
- Write the expected result before inspecting the actual execution.
- Compile with -g, choose the right class and folder, then wait for a real pause.
- A paused value is the value before the indicated statement executes.

### [ ] Day 66: Unit 15: Debugging loops with breakpoints (learning day, about 45 minutes)

Focus: Pause a program with jdb, look at its stored values, find a total that is wrongly reset and fix it.

Tasks:

1. Unit 15 · Inspect without changing the experiment
2. Unit 15 · Remove the incorrect reset and test the explanation
3. Unit 15 · Resolve missing variables and misleading pauses
4. Warm-up mission: Find the disappearing supplies (write it in your own file and run it)

Drills: d116 (predict), d160 (bug)

Done when:

- Inspect a value first, then deliberately choose how much code to execute.
- A repair needs fresh compilation, the original failing case and changed cases.
- Check the file, the compile, the class you ran, and where each variable exists before blaming the debugger.

### [ ] Day 67: Unit 15: Debugging loops with breakpoints (learning day, about 65 minutes)

Focus: Pause a program with jdb, look at its stored values, find a total that is wrongly reset and fix it.

Tasks:

1. Unit 15 · Fix a new program using what the debugger shows
2. Unit 15 · Use an explanation that can be tested again
3. Main mission: WeekTotals (write it in your own file and run it)

Drills: d186 (predict), d187 (predict)

Done when:

- Fix the total at the loop level it belongs to, and confirm the fix with the debugger.
- A useful explanation predicts another configuration or requirement before you run it.

### [ ] Day 68: Unit 15: Debugging loops with breakpoints and Unit 16: Simple methods and parameters (learning day, about 65 minutes)

Focus: Pause a program with jdb, look at its stored values, find a total that is wrongly reset and fix it. Trace calls, pass values, return results and write a tested workshop booking using helpers.

Tasks:

1. Unit 15 · Separate evaluation from assignment
2. Unit 16 · A declaration describes work; a call requests it
3. Unit 16 · Keep method bodies beside main
4. Unit 16 · An argument supplies a parameter's starting value

Drills: d188 (predict), d189 (predict)

Done when:

- Looking at a value changes nothing; an assignment changes what is stored.
- A method body runs when execution calls it.
- Declarations live in the class; calls live where that work is needed.
- Evaluate the argument now; use that value to start this call's parameter.

### [ ] Day 69: Revision of week 10 (revision day, about 60 minutes)

Focus: Bring back everything from days 64-68 without notes, and repair anything that has slipped.

Tasks:

1. Recall: answer each "Pause and check" question again, without looking: Assign seats while respecting two rules
2. Recall: answer each "Pause and check" question again, without looking: Choose cases that expose nesting mistakes
3. Recall: answer each "Pause and check" question again, without looking: Trace skipped work on a fresh fragment
4. Recall: answer each "Pause and check" question again, without looking: Reproduce a small failing run
5. Recall: answer each "Pause and check" question again, without looking: Compile information the debugger can inspect
6. Recall: answer each "Pause and check" question again, without looking: The indicated statement has not executed yet
7. Prove it (Unit 14): the changed task from an empty file, with the lesson and reference closed
8. Prove it (Unit 15): the changed task from an empty file, with the lesson and reference closed

Drills: d250 (count), d251 (count), d252 (count), d253 (count), d196 (predict), d197 (predict)

Done when:

- You answered the recall questions without looking, or went back to the step you missed.
- You predicted every drill before checking, and can say why any wrong prediction was wrong.
- You rebuilt a task from an empty file without opening the reference.

### [ ] Day 70: Algorithm day 10 (algorithm day, about 60 minutes)

Focus: Use everything learned so far to count work, find off-by-one mistakes and design small algorithms.

Tasks:

1. Build 4: Multiplication-table printer. Write your expected outputs first, then build, check and commit.
2. Design before code: write the plan for one drill below in plain English (input, steps, output), then trace it.

Drills: d254 (count), d255 (count), d300 (bug), d228 (count), d229 (count), d230 (count)

Done when:

- For every drill you wrote the answer before opening it.
- For each count drill you can say what happens when the loop limit doubles.
- Any build listed above passes its checker and is committed.

## Week 11

### [ ] Day 71: Unit 16: Simple methods and parameters (learning day, about 65 minutes)

Focus: Trace calls, pass values, return results and write a tested workshop booking using helpers.

Tasks:

1. Unit 16 · Keep main's value separate from a parameter
2. Unit 16 · Parameter order and local visibility matter
3. Unit 16 · Printing and returning do different jobs
4. Warm-up mission: Give the reward one job (write it in your own file and run it)

Drills: d198 (predict), d199 (predict)

Done when:

- The caller waits while the helper runs, then resumes after its call.
- Match values by position and type; pass what a helper needs.
- Return supplies a result to code; println supplies text to the screen.

### [ ] Day 72: Unit 16: Simple methods and parameters (learning day, about 65 minutes)

Focus: Trace calls, pass values, return results and write a tested workshop booking using helpers.

Tasks:

1. Unit 16 · Calculate first, display second
2. Unit 16 · Write main and its helpers from a fresh requirement
3. Main mission: WorkshopCost (write it in your own file and run it)

Drills: d200 (predict), d201 (predict)

Done when:

- A small helper can contain a loop while its caller concentrates on the next job.
- A program needs both correct behavior and calls that use its intended helpers.

### [ ] Day 73: Unit 16: Simple methods and parameters and Unit 17: Build a console program with methods (learning day, about 60 minutes)

Focus: Trace calls, pass values, return results and write a tested workshop booking using helpers. Build a menu program in small stages, keep running totals, use helper methods and test a sales log on your own.

Tasks:

1. Unit 16 · Use boundaries and a new cost rule
2. Unit 16 · Retrieve the call model without a reference
3. Unit 17 · Decide what the application must do
4. Unit 17 · Write pseudocode for a complete menu visit
5. Unit 17 · Keep the running totals in main, which runs the whole menu

Drills: d202 (predict), d203 (predict)

Done when:

- Test a helper's returned rule and the behavior that uses it.
- A returned value reaches the caller; an assignment decides where it is stored.
- Make the rules exact (what is typed, what is printed) before turning them into code.
- Every continuing path must eventually read the next menu choice.

### [ ] Day 74: Unit 17: Build a console program with methods (learning day, about 70 minutes)

Focus: Build a menu program in small stages, keep running totals, use helper methods and test a sales log on your own.

Tasks:

1. Unit 17 · Keep input and state coordination visible in main
2. Unit 17 · Make each edit small enough to verify
3. Unit 17 · See what one menu action changes
4. Unit 17 · Compare your milestones with ReadingClub
5. Warm-up mission: Build the training desk (write it in your own file and run it)

Drills: d204 (predict), d205 (predict)

Done when:

- Let main coordinate the journey; let each helper perform a named small job.
- A small working milestone gives the next change a reliable starting point.
- The meaning of an input depends on the prompt and the current action.
- Check the program against your plan and against what it really reads and prints.

### [ ] Day 75: Unit 17: Build a console program with methods (learning day, about 55 minutes)

Focus: Build a menu program in small stages, keep running totals, use helper methods and test a sales log on your own.

Tasks:

1. Unit 17 · Apply the same reasoning to a fresh application
2. Main mission: WorkshopSales (write it in your own file and run it)

Drills: d206 (predict), d207 (predict)

Done when:

- Doing it yourself means a plan, working code, good tests, and an explanation in your own words.

### [ ] Day 76: Revision of week 11 (revision day, about 60 minutes)

Focus: Bring back everything from days 71-75 without notes, and repair anything that has slipped.

Tasks:

1. Recall: answer each "Pause and check" question again, without looking: Keep main's value separate from a parameter
2. Recall: answer each "Pause and check" question again, without looking: Parameter order and local visibility matter
3. Recall: answer each "Pause and check" question again, without looking: Printing and returning do different jobs
4. Recall: answer each "Pause and check" question again, without looking: Calculate first, display second
5. Recall: answer each "Pause and check" question again, without looking: Write main and its helpers from a fresh requirement
6. Recall: answer each "Pause and check" question again, without looking: Use boundaries and a new cost rule
7. Prove it (Unit 16): the changed task from an empty file, with the lesson and reference closed
8. Prove it (Unit 17): the changed task from an empty file, with the lesson and reference closed

Drills: d208 (predict), d209 (predict)

Done when:

- You answered the recall questions without looking, or went back to the step you missed.
- You predicted every drill before checking, and can say why any wrong prediction was wrong.
- You rebuilt a task from an empty file without opening the reference.

### [ ] Day 77: Algorithm day 11 (algorithm day, about 60 minutes)

Focus: Use everything learned so far to count work, find off-by-one mistakes and design small algorithms.

Tasks:

1. Design before code: write the plan for one drill below in plain English (input, steps, output), then trace it.

Drills: d231 (count), d232 (count), d233 (count), d234 (count), d235 (count), d236 (count)

Done when:

- For every drill you wrote the answer before opening it.
- For each count drill you can say what happens when the loop limit doubles.
- Any build listed above passes its checker and is committed.

## Week 12

### [ ] Day 78: Unit 17: Build a console program with methods and Unit 18: Save meaningful versions with Git (learning day, about 75 minutes)

Focus: Build a menu program in small stages, keep running totals, use helper methods and test a sales log on your own. Save versions of your work with Git, look at what each version contains and write useful commit messages.

Tasks:

1. Unit 17 · Find the first wrong value, then test a new rule
2. Unit 17 · Predict accumulation after a helper returns
3. Unit 18 · Name a working point in your progress
4. Unit 18 · Install Git and locate one small project

Drills: d225 (predict), d226 (predict)

Done when:

- One input that works does not prove the totals, the retries, or your understanding are right.
- You have kept the skill if, days later, you can predict, change and test a new version.
- A commit is a deliberate saved version with a purpose.
- Check the current folder before any repository command.

### [ ] Day 79: Unit 18: Save meaningful versions with Git (learning day, about 75 minutes)

Focus: Save versions of your work with Git, look at what each version contains and write useful commit messages.

Tasks:

1. Unit 18 · Initialize and check the repository root
2. Unit 18 · Select named files and inspect the first snapshot
3. Unit 18 · Connect a commit to a tested requirement
4. Unit 18 · Use a commit message and its actual contents
5. Warm-up mission: Save your first tested snapshot (write it in your own file and run it)

Drills: d227 (predict), d237 (count)

Done when:

- Initialization starts the repository; authored files still need deliberate selection.
- Inspect the selected snapshot before recording it.
- A good commit links one requirement, a test that passes, and a change you have looked at.
- Use the actual snapshot to check what a commit message claims.

### [ ] Day 80: Unit 18: Save meaningful versions with Git (learning day, about 70 minutes)

Focus: Save versions of your work with Git, look at what each version contains and write useful commit messages.

Tasks:

1. Unit 18 · An edit after add is still a new edit
2. Unit 18 · Build a history someone else can understand
3. Main mission: Two independently tested commits (write it in your own file and run it)

Drills: d238 (count), d239 (count)

Done when:

- add selects saved contents at that moment; later edits need another selection.
- Doing it yourself means a real repository, versions you have looked at, tested changes and an explanation.

### [ ] Day 81: Unit 18: Save meaningful versions with Git (learning day, about 45 minutes)

Focus: Save versions of your work with Git, look at what each version contains and write useful commit messages.

Tasks:

1. Unit 18 · Find which part of the workflow is incomplete
2. Unit 18 · Predict the saved version after a second edit

Drills: d240 (count), d241 (count)

Done when:

- Inspect the current files, selected contents and saved version to locate the gap.
- You have kept the skill if, on a new task, you choose what to commit on purpose and can explain each version.

### [ ] Day 82: Unit 19: Readable updates and menu choices (learning day, about 70 minutes)

Focus: Trace shorthand, compare switch forms and write an independently tested ticket menu.

Tasks:

1. Unit 19 · Make the intention easy to read
2. Unit 19 · Read the old value, then store the new one
3. Unit 19 · Separate the value used from the value stored

Drills: d117 (predict), d118 (predict)

Done when:

- Use names for meaning and comments for reasons.
- Shorthand changes a stored value using its current value.
- Postfix supplies the old value; prefix supplies the updated value.

### [ ] Day 83: Revision of week 12 (revision day, about 60 minutes)

Focus: Bring back everything from days 78-82 without notes, and repair anything that has slipped.

Tasks:

1. Recall: answer each "Pause and check" question again, without looking: Find the first wrong value, then test a new rule
2. Recall: answer each "Pause and check" question again, without looking: Predict accumulation after a helper returns
3. Recall: answer each "Pause and check" question again, without looking: Name a working point in your progress
4. Recall: answer each "Pause and check" question again, without looking: Install Git and locate one small project
5. Recall: answer each "Pause and check" question again, without looking: Initialize and check the repository root
6. Recall: answer each "Pause and check" question again, without looking: Select named files and inspect the first snapshot
7. Prove it (Unit 18): the changed task from an empty file, with the lesson and reference closed

Drills: d119 (predict), d120 (predict), d121 (predict), d122 (predict), d242 (predict), d243 (predict)

Done when:

- You answered the recall questions without looking, or went back to the step you missed.
- You predicted every drill before checking, and can say why any wrong prediction was wrong.
- You rebuilt a task from an empty file without opening the reference.

### [ ] Day 84: Algorithm day 12 (algorithm day, about 60 minutes)

Focus: Use everything learned so far to count work, find off-by-one mistakes and design small algorithms.

Tasks:

1. Design before code: write the plan for one drill below in plain English (input, steps, output), then trace it.

Drills: d130 (count), d131 (count), d299 (bug), d123 (predict), d124 (predict), d125 (predict)

Done when:

- For every drill you wrote the answer before opening it.
- For each count drill you can say what happens when the loop limit doubles.
- Any build listed above passes its checker and is committed.

## Week 13

### [ ] Day 85: Unit 19: Readable updates and menu choices (learning day, about 60 minutes)

Focus: Trace shorthand, compare switch forms and write an independently tested ticket menu.

Tasks:

1. Unit 19 · Choose a value without hiding the decision
2. Unit 19 · Follow a matching label and every statement after it
3. Unit 19 · Run one selected action group

Drills: d126 (predict), d127 (predict)

Done when:

- A ternary selects one value; parentheses make grouping explicit.
- A colon case is an entry label; break determines where its execution stops.
- Arrow cases execute one selected group without fall-through.

### [ ] Day 86: Unit 19: Readable updates and menu choices (learning day, about 40 minutes)

Focus: Trace shorthand, compare switch forms and write an independently tested ticket menu.

Tasks:

1. Unit 19 · Produce one result on every normal path
2. Unit 19 · Apply the choices without losing the running state
3. Warm-up mission: Choose a daily quest (write it in your own file and run it)

Drills: d128 (predict), d129 (predict)

Done when:

- A switch expression supplies a value; a block arm uses yield to supply it.
- Selection changes one action; the shared next read keeps repetition moving.

### [ ] Day 87: Unit 19: Readable updates and menu choices (learning day, about 75 minutes)

Focus: Trace shorthand, compare switch forms and write an independently tested ticket menu.

Tasks:

1. Unit 19 · Write TicketMenu from the requirement
2. Unit 19 · Keep a repair and a fresh prediction
3. Main mission: TicketMenu (write it in your own file and run it)

Drills: d261 (predict), d262 (predict)

Done when:

- Build from the rule, then explain both the output and the code that produces it.
- Handling a changed requirement, and explaining it, shows more than repeating the same answer.

### [ ] Day 88: Unit 20: Primitive details and output reference (learning day, about 50 minutes)

Focus: Choose types for large totals, explain precision/text/input hazards and format a tested stock report with flags.

Tasks:

1. Unit 20 · Choose a type from the values it must hold
2. Unit 20 · Make a literal's type and base visible

Drills: d132 (predict), d133 (predict)

Done when:

- Choose a type for the required range and meaning, then verify its operations.
- The written literal has its own type and base before assignment.

### [ ] Day 89: Unit 20: Primitive details and output reference (learning day, about 75 minutes)

Focus: Choose types for large totals, explain precision/text/input hazards and format a tested stock report with flags.

Tasks:

1. Unit 20 · A large destination cannot repair an earlier overflow
2. Unit 20 · Separate a stored value from its displayed rounding
3. Unit 20 · Distinguish one code unit, text and an absent reference

Drills: d134 (predict), d135 (predict)

Done when:

- Determine operand types before the operation; then consider the destination.
- Floating-point range, precision and displayed rounding are different questions.
- A char is one code unit; String text and null are different reference values.

### [ ] Day 90: Revision of week 13 (revision day, about 60 minutes)

Focus: Bring back everything from days 85-89 without notes, and repair anything that has slipped.

Tasks:

1. Recall: answer each "Pause and check" question again, without looking: Choose a value without hiding the decision
2. Recall: answer each "Pause and check" question again, without looking: Follow a matching label and every statement after it
3. Recall: answer each "Pause and check" question again, without looking: Run one selected action group
4. Recall: answer each "Pause and check" question again, without looking: Produce one result on every normal path
5. Recall: answer each "Pause and check" question again, without looking: Apply the choices without losing the running state
6. Recall: answer each "Pause and check" question again, without looking: Write TicketMenu from the requirement
7. Prove it (Unit 19): the changed task from an empty file, with the lesson and reference closed

Drills: d136 (predict), d137 (predict), d138 (predict), d139 (predict), d244 (predict), d245 (predict)

Done when:

- You answered the recall questions without looking, or went back to the step you missed.
- You predicted every drill before checking, and can say why any wrong prediction was wrong.
- You rebuilt a task from an empty file without opening the reference.

### [ ] Day 91: Algorithm day 13 (algorithm day, about 60 minutes)

Focus: Use everything learned so far to count work, find off-by-one mistakes and design small algorithms.

Tasks:

1. Design before code: write the plan for one drill below in plain English (input, steps, output), then trace it.

Drills: d140 (predict), d263 (predict), d264 (predict), d265 (predict), d266 (predict), d267 (predict)

Done when:

- For every drill you wrote the answer before opening it.
- For each count drill you can say what happens when the loop limit doubles.
- Any build listed above passes its checker and is committed.

## Week 14

### [ ] Day 92: Unit 20: Primitive details and output reference (learning day, about 75 minutes)

Focus: Choose types for large totals, explain precision/text/input hazards and format a tested stock report with flags.

Tasks:

1. Unit 20 · Match each format code to its argument
2. Unit 20 · Write line breaks and quotation marks deliberately
3. Unit 20 · Explain what a read consumes and what remains
4. Warm-up mission: Count the enormous shipment (write it in your own file and run it)

Drills: d271 (predict), d272 (predict)

Done when:

- Formatting describes presentation; the argument types still matter.
- Source escapes and text-block layout determine the characters actually displayed.
- A token read and a line read consume different portions of the input.

### [ ] Day 93: Unit 20: Primitive details and output reference (learning day, about 70 minutes)

Focus: Choose types for large totals, explain precision/text/input hazards and format a tested stock report with flags.

Tasks:

1. Unit 20 · Combine individual 0/1 positions
2. Unit 20 · Build DispatchSummary from typed inputs

Drills: d273 (predict), d274 (predict)

Done when:

- Work one bit position at a time, then read the signed result correctly.
- Check the input is in range and calculate in the right type before formatting.

### [ ] Day 94: Unit 20: Primitive details and output reference (learning day, about 55 minutes)

Focus: Choose types for large totals, explain precision/text/input hazards and format a tested stock report with flags.

Tasks:

1. Unit 20 · Write StockReport from a fresh requirement
2. Main mission: StockReport (write it in your own file and run it)

Drills: d275 (predict), d276 (predict)

Done when:

- Choose the types, derive expected output, then verify the complete report.

### [ ] Day 95: Unit 20: Primitive details and output reference and Unit 21: Algorithm design and bounded practice (learning day, about 70 minutes)

Focus: Choose types for large totals, explain precision/text/input hazards and format a tested stock report with flags. Write pseudocode, implement fresh bounded method tasks, explain labelled exits and compare sequential/nested operation counts.

Tasks:

1. Unit 20 · Check a new bound without losing the value model
2. Unit 21 · Turn a requirement into a precise algorithm
3. Unit 21 · Process each value while keeping only needed state

Drills: d141 (predict), d142 (predict)

Done when:

- Use a fresh bound and explanation to test understanding beyond the visible example.
- Before coding, write down the inputs, what each variable holds, how the loop moves forward and when it stops.
- A running sum and a conditional count describe different facts.

### [ ] Day 96: Unit 21: Algorithm design and bounded practice (learning day, about 50 minutes)

Focus: Write pseudocode, implement fresh bounded method tasks, explain labelled exits and compare sequential/nested operation counts.

Tasks:

1. Unit 21 · Seed comparisons from actual data
2. Unit 21 · Check the combined case before single cases

Drills: d143 (predict), d144 (predict)

Done when:

- Seed from data, update the current best, and save a value before overwriting it.
- Resolve overlap explicitly before selecting a single-rule result.

### [ ] Day 97: Revision of week 14 (revision day, about 60 minutes)

Focus: Bring back everything from days 92-96 without notes, and repair anything that has slipped.

Tasks:

1. Recall: answer each "Pause and check" question again, without looking: Match each format code to its argument
2. Recall: answer each "Pause and check" question again, without looking: Write line breaks and quotation marks deliberately
3. Recall: answer each "Pause and check" question again, without looking: Explain what a read consumes and what remains
4. Recall: answer each "Pause and check" question again, without looking: Combine individual 0/1 positions
5. Recall: answer each "Pause and check" question again, without looking: Build DispatchSummary from typed inputs
6. Recall: answer each "Pause and check" question again, without looking: Write StockReport from a fresh requirement
7. Prove it (Unit 20): the changed task from an empty file, with the lesson and reference closed

Drills: d145 (predict), d146 (predict), d147 (predict), d148 (predict), d246 (predict), d247 (predict)

Done when:

- You answered the recall questions without looking, or went back to the step you missed.
- You predicted every drill before checking, and can say why any wrong prediction was wrong.
- You rebuilt a task from an empty file without opening the reference.

### [ ] Day 98: Algorithm day 14 (algorithm day, about 60 minutes)

Focus: Use everything learned so far to count work, find off-by-one mistakes and design small algorithms.

Tasks:

1. Design before code: write the plan for one drill below in plain English (input, steps, output), then trace it.

Drills: d149 (predict), d150 (predict), d158 (bug), d277 (predict), d278 (predict), d279 (predict)

Done when:

- For every drill you wrote the answer before opening it.
- For each count drill you can say what happens when the loop limit doubles.
- Any build listed above passes its checker and is committed.

## Week 15

### [ ] Day 99: Unit 21: Algorithm design and bounded practice (learning day, about 50 minutes)

Focus: Write pseudocode, implement fresh bounded method tasks, explain labelled exits and compare sequential/nested operation counts.

Tasks:

1. Unit 21 · Remove one decimal digit at a time
2. Unit 21 · Start a repeated product with one
3. Warm-up mission: Reverse the vault number (write it in your own file and run it)

Drills: d280 (predict), d281 (predict)

Done when:

- Extract with % 10, remove with / 10, and handle zero deliberately.
- Use the multiplicative identity and justify the entire result range.

### [ ] Day 100: Unit 21: Algorithm design and bounded practice (learning day, about 50 minutes)

Focus: Write pseudocode, implement fresh bounded method tasks, explain labelled exits and compare sequential/nested operation counts.

Tasks:

1. Unit 21 · Reject non-primes and stop once you have checked enough divisors
2. Unit 21 · Replace a pair with a smaller remainder problem

Drills: d282 (predict), d283 (predict)

Done when:

- A factor proves false early; true requires exhausting the justified candidate range.
- Each step keeps the same common divisors while the second number shrinks to zero.

### [ ] Day 101: Unit 21: Algorithm design and bounded practice (learning day, about 50 minutes)

Focus: Write pseudocode, implement fresh bounded method tasks, explain labelled exits and compare sequential/nested operation counts.

Tasks:

1. Unit 21 · Derive a triangular output from row and column rules
2. Unit 21 · Stop the whole search at the first matching pair

Drills: d284 (predict), d285 (predict)

Done when:

- Derive the inner bound from the required positions and keep line endings separate.
- Name the enclosing statement you intend to exit and trace what remains reachable.

### [ ] Day 102: Unit 21: Algorithm design and bounded practice (learning day, about 60 minutes)

Focus: Write pseudocode, implement fresh bounded method tasks, explain labelled exits and compare sequential/nested operation counts.

Tasks:

1. Unit 21 · Count body visits and every condition test
2. Unit 21 · Compare square work when the input doubles

Drills: d286 (predict), d287 (predict)

Done when:

- Sequential loops add their work; include their separate final false tests.
- Repeated inner work multiplies fixed bounds; derive other shapes separately.

### [ ] Day 103: Unit 21: Algorithm design and bounded practice (learning day, about 75 minutes)

Focus: Write pseudocode, implement fresh bounded method tasks, explain labelled exits and compare sequential/nested operation counts.

Tasks:

1. Unit 21 · Write each method from your own plan
2. Unit 21 · Use a fresh bound and a different loop shape
3. Main mission: AlgorithmTasks (write it in your own file and run it)

Drills: d288 (predict), d289 (predict)

Done when:

- For each method, know exactly what it must return, what its variables hold, and test it on new values.
- Derive a changed requirement instead of replaying a memorised answer.

### [ ] Day 104: Revision of week 15 (revision day, about 60 minutes)

Focus: Bring back everything from days 99-103 without notes, and repair anything that has slipped.

Tasks:

1. Recall: answer each "Pause and check" question again, without looking: Remove one decimal digit at a time
2. Recall: answer each "Pause and check" question again, without looking: Start a repeated product with one
3. Recall: answer each "Pause and check" question again, without looking: Reject non-primes and stop once you have checked enough divisors
4. Recall: answer each "Pause and check" question again, without looking: Replace a pair with a smaller remainder problem
5. Recall: answer each "Pause and check" question again, without looking: Derive a triangular output from row and column rules
6. Recall: answer each "Pause and check" question again, without looking: Stop the whole search at the first matching pair
7. Prove it (Unit 21): the changed task from an empty file, with the lesson and reference closed

Drills: d290 (predict), d291 (predict), d292 (predict), d293 (predict), d248 (predict), d249 (predict)

Done when:

- You answered the recall questions without looking, or went back to the step you missed.
- You predicted every drill before checking, and can say why any wrong prediction was wrong.
- You rebuilt a task from an empty file without opening the reference.

### [ ] Day 105: Algorithm day 15 (algorithm day, about 60 minutes)

Focus: Use everything learned so far to count work, find off-by-one mistakes and design small algorithms.

Tasks:

1. Design before code: write the plan for one drill below in plain English (input, steps, output), then trace it.

Drills: d294 (predict), d295 (predict), d301 (bug), d256 (predict), d257 (predict), d258 (predict)

Done when:

- For every drill you wrote the answer before opening it.
- For each count drill you can say what happens when the loop limit doubles.
- Any build listed above passes its checker and is committed.

## Week 16

### [ ] Day 106: Unit 22: Share a repository with Git remotes (learning day, about 50 minutes)

Focus: Put a repository on GitHub, push and pull tested changes, and check that both copies match.

Tasks:

1. Unit 22 · Send a version you can explain
2. Unit 22 · Prepare a tested local baseline
3. Unit 22 · Make a real remote without networking
4. Warm-up mission: Practise sharing on your own computer (write it in your own file and run it)

Drills: d259 (predict), d260 (predict)

Done when:

- Know which repository and which version an action affects.
- A remote workflow starts from a tested local commit.
- Pushing to a folder on your own computer is practice for pushing to GitHub.

### [ ] Day 107: Unit 22: Share a repository with Git remotes (learning day, about 70 minutes)

Focus: Put a repository on GitHub, push and pull tested changes, and check that both copies match.

Tasks:

1. Unit 22 · Create and inspect a hosted destination
2. Unit 22 · Prove another working copy can run it
3. Unit 22 · Send one meaningful source change
4. Unit 22 · Inspect the update before integrating it

Drills: d268 (predict), d269 (predict)

Done when:

- Inspect the destination and the shared commit, not just a success message.
- A fresh clone and successful build demonstrate a usable shared source version.
- A tested commit is the unit of sharing.
- Fetch changes knowledge; a permitted pull changes the checked-out version.

### [ ] Day 108: Unit 22: Share a repository with Git remotes (learning day, about 65 minutes)

Focus: Put a repository on GitHub, push and pull tested changes, and check that both copies match.

Tasks:

1. Unit 22 · Predict a cached reference
2. Unit 22 · Preserve work when sharing fails
3. Unit 22 · Observe a controlled recovery

Drills: d270 (predict), d001 (predict)

Done when:

- origin/main only shows what you last fetched, and when two copies have different new commits you must look before acting.
- Read the error, root, refs and diffs before choosing a recovery.
- Combining two histories must keep everyone's work and still pass the tests.

### [ ] Day 109: Unit 22: Share a repository with Git remotes (learning day, about 45 minutes)

Focus: Put a repository on GitHub, push and pull tested changes, and check that both copies match.

Tasks:

1. Unit 22 · Complete a round trip with references closed
2. Unit 22 · Explain sharing after a delay
3. Main mission: Independent hosted delivery (write it in your own file and run it)

Drills: d001 (predict), d002 (predict)

Done when:

- You have shown the skill when changes travelled both ways, were tested, and you can explain each step.
- A received change and a clear explanation are stronger than a completion tick.

### [ ] Day 110: Unit 23: Block 1 independent gate and recovery (learning day, about 55 minutes)

Focus: Demonstrate taught skills in fresh writing, traces, debugging, tool explanations and real sharing; retry after targeted recovery.

Tasks:

1. Unit 23 · Get ready for your Block 1 test
2. Unit 23 · Make the runtime visible
3. Unit 23 · Use the IDE deliberately

Drills: d001 (predict), d002 (predict)

Done when:

- The test shows what you can do on your own today. Help is fine while preparing; during the attempt, write down any help you use.
- Show the actual source/compiler/runtime path before explaining a failed run.
- An IDE coordinates tools; inspect its source, JDK and run target.

### [ ] Day 111: Revision of week 16 (revision day, about 60 minutes)

Focus: Bring back everything from days 106-110 without notes, and repair anything that has slipped.

Tasks:

1. Recall: answer each "Pause and check" question again, without looking: Send a version you can explain
2. Recall: answer each "Pause and check" question again, without looking: Prepare a tested local baseline
3. Recall: answer each "Pause and check" question again, without looking: Make a real remote without networking
4. Recall: answer each "Pause and check" question again, without looking: Create and inspect a hosted destination
5. Recall: answer each "Pause and check" question again, without looking: Prove another working copy can run it
6. Recall: answer each "Pause and check" question again, without looking: Send one meaningful source change
7. Prove it (Unit 22): the changed task from an empty file, with the lesson and reference closed

Drills: d001 (predict), d002 (predict)

Done when:

- You answered the recall questions without looking, or went back to the step you missed.
- You predicted every drill before checking, and can say why any wrong prediction was wrong.
- You rebuilt a task from an empty file without opening the reference.

### [ ] Day 112: Algorithm day 16 (algorithm day, about 60 minutes)

Focus: Use everything learned so far to count work, find off-by-one mistakes and design small algorithms.

Tasks:

1. Design before code: write the plan for one drill below in plain English (input, steps, output), then trace it.

Drills: d001 (predict), d002 (predict), d003 (predict), d004 (predict), d005 (predict), d006 (predict)

Done when:

- For every drill you wrote the answer before opening it.
- For each count drill you can say what happens when the loop limit doubles.
- Any build listed above passes its checker and is committed.

## Week 17

### [ ] Day 113: Unit 23: Block 1 independent gate and recovery (learning day, about 65 minutes)

Focus: Demonstrate taught skills in fresh writing, traces, debugging, tool explanations and real sharing; retry after targeted recovery.

Tasks:

1. Unit 23 · Bridge: subtraction GCD
2. Unit 23 · A: Write SessionAudit
3. Unit 23 · A: Hand-trace twenty lines
4. Warm-up mission: Practise a real debugger trace (write it in your own file and run it)
5. Main mission: Independent Block 1 gate (write it in your own file and run it)

Drills: d001 (predict), d002 (predict)

Done when:

- An algorithm needs a fact that stays true at every step and a reason it eventually stops.
- Own the plan, complete source and tests before comparing.
- Trace the executed path, including actions skipped by a jump.

### [ ] Day 114: Unit 23: Block 1 independent gate and recovery (learning day, about 65 minutes)

Focus: Demonstrate taught skills in fresh writing, traces, debugging, tool explanations and real sharing; retry after targeted recovery.

Tasks:

1. Unit 23 · A: Repair four deliberate defects
2. Unit 23 · A: Solve and justify a fresh rule
3. Unit 23 · Show your Git history and share one change

Drills: d001 (predict), d002 (predict)

Done when:

- Compiler success does not prove the loop computes the intended result.
- A choice is justified by the property and constraints that decide it.
- Your history should tell the story of your work: many small, clear commits, each one a tested step.

### [ ] Day 115: Unit 23: Block 1 independent gate and recovery (learning day, about 65 minutes)

Focus: Demonstrate taught skills in fresh writing, traces, debugging, tool explanations and real sharing; retry after targeted recovery.

Tasks:

1. Unit 23 · Compare your attempt honestly
2. Unit 23 · Recover one gap at a time

Drills: d001 (predict), d002 (predict)

Done when:

- Check each skill separately. Several correct outputs cannot hide one missing skill.
- Practise the exact thing that went wrong, then check yourself on a new problem.

### [ ] Day 116: Unit 23: Block 1 independent gate and recovery (learning day, about 60 minutes)

Focus: Demonstrate taught skills in fresh writing, traces, debugging, tool explanations and real sharing; retry after targeted recovery.

Tasks:

1. Unit 23 · B: Fresh ParcelAudit
2. Unit 23 · B: Fresh nested trace
3. Unit 23 · B: Fresh errors and rule

Drills: d001 (predict), d002 (predict)

Done when:

- The retry tests the same skills with different numbers, so only real understanding helps.
- Reuse the tracing method, not the previous answer.
- A new retry shows whether your fixed understanding works on a different problem.

### [ ] Day 117: Unit 23: Block 1 independent gate and recovery (learning day, about 35 minutes)

Focus: Demonstrate taught skills in fresh writing, traces, debugging, tool explanations and real sharing; retry after targeted recovery.

Tasks:

1. Unit 23 · Use the reasoning question bank
2. Unit 23 · Check it stays: come back after 1, 7 and 30 days
3. Unit 23 · Decide your next step

Drills: d001 (predict), d002 (predict)

Done when:

- An answer names what decides the choice, not just the chosen syntax.
- Learning that lasts is the goal. A skill you can only do on the day you learned it is not finished yet.
- Being ready means you can do it alone, on something new, more than once.

### [ ] Day 118: Revision of week 17 (revision day, about 60 minutes)

Focus: Bring back everything from days 113-117 without notes, and repair anything that has slipped.

Tasks:

1. Recall: answer each "Pause and check" question again, without looking: Bridge: subtraction GCD
2. Recall: answer each "Pause and check" question again, without looking: A: Write SessionAudit
3. Recall: answer each "Pause and check" question again, without looking: A: Hand-trace twenty lines
4. Recall: answer each "Pause and check" question again, without looking: A: Repair four deliberate defects
5. Recall: answer each "Pause and check" question again, without looking: A: Solve and justify a fresh rule
6. Recall: answer each "Pause and check" question again, without looking: Show your Git history and share one change
7. Prove it (Unit 23): the changed task from an empty file, with the lesson and reference closed

Drills: d001 (predict), d002 (predict)

Done when:

- You answered the recall questions without looking, or went back to the step you missed.
- You predicted every drill before checking, and can say why any wrong prediction was wrong.
- You rebuilt a task from an empty file without opening the reference.

### [ ] Day 119: Algorithm day 17 (algorithm day, about 60 minutes)

Focus: Use everything learned so far to count work, find off-by-one mistakes and design small algorithms.

Tasks:

1. Design before code: write the plan for one drill below in plain English (input, steps, output), then trace it.

Drills: d001 (predict), d002 (predict), d003 (predict), d004 (predict), d005 (predict), d006 (predict)

Done when:

- For every drill you wrote the answer before opening it.
- For each count drill you can say what happens when the loop limit doubles.
- Any build listed above passes its checker and is committed.

## Week 18

### [ ] Day 120: Block 1 finish line (finish line, about 90 minutes)

Focus: Check you are truly ready for Block 2: every gate skill, on fresh problems, with everything closed.

Tasks:

1. Redo the gate review with everything closed
2. Write DayOnePlan again from an empty file in under five minutes
3. Hand-trace a nested loop and predict its exact output before running it

Drills: d001 (predict), d002 (predict), d003 (predict), d004 (predict), d005 (predict), d006 (predict), d007 (predict), d008 (predict)

Done when:

- You can trace code by hand exactly. This is the one skill Block 2 assumes completely.
- You can write, compile, run, debug and commit a program from a plain-English description.
- You can say which loop and which type you chose for a problem, and why.
