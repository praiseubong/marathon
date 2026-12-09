# Java Marathon: IntelliJ practice missions

Write code, predict results, run every case and explain one decision. Do the relevant lesson step before its mission. Keep your Java files and test results; ticking a mission off does not mean a teacher has checked it.

The 20 new coding starters and supplied checker are in intellij-missions.zip. Main missions use the existing java-practice.zip tasks. Unit 01 starts with the JDK terminal route before IntelliJ is taught in Unit 02.

## Unit 01: Send your first signal

Lesson: #runtime/runtime-main

A research station needs three clear startup messages.

1. In Mission01.java, write a main method that prints three lines in this exact order: Station ready, Java online, Mission accepted.
2. Use three println statements. This mission needs no variables or keyboard input.
3. For Unit 01, compile and run with the JDK as the lesson explains. From Unit 02 onward, use IntelliJ.

File: src/Mission01.java

```text
javac -d out src/Mission01.java src/CheckMission.java
java -cp out CheckMission Mission01
```

Case 1 input:
```text
(no input)
```
Expected output:
```text
Station ready
Java online
Mission accepted
```

Remix: Add a fourth message, recompile and explain why the old class file does not update itself.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 01: DayOnePlan

Lesson: #runtime/runtime-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Write the three-line day-one plan from an empty file and run its supplied checker.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 02: Rescue the launch console

Lesson: #ide/ide-debug

The station code has two small compiler faults. You are its error detective.

1. Open Mission02.java in your IntelliJ Java project configured for JDK 21. Replace its contents with faults/Mission02.java.txt from the pack; this deliberately introduces two compiler faults.
2. Fix the first compiler error, rebuild, then fix the remaining error. Preserve the three messages and their order.
3. Run the repaired main method. Put a breakpoint on the second println and explain which message has printed when execution pauses.

File: src/Mission02.java

```text
javac -d out src/Mission02.java src/CheckMission.java
java -cp out CheckMission Mission02
```

Case 1 input:
```text
(no input)
```
Expected output:
```text
Systems checked
Launch cleared
Crew ready
```

Remix: Change the third message and prove that your run configuration executes Mission02.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 02: ToolCheck

Lesson: #ide/ide-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Build ToolCheck in IntelliJ, break it on purpose, fix it and step through it in the debugger. Keep notes of what you saw.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 03: Keep the arcade hearts

Lesson: #lesson/increase

A tiny arcade game must remember its changing number of hearts.

1. Create an int variable hearts with value 3 and print it.
2. Subtract one from its current value, store the result in hearts, then print it.
3. Add two to its current value, store the result, then print it. Calculate using hearts; do not print three hard-coded answers.

File: src/Mission03.java

```text
javac -d out src/Mission03.java src/CheckMission.java
java -cp out CheckMission Mission03
```

Case 1 input:
```text
(no input)
```
Expected output:
```text
3
2
4
```

Remix: Start with 5 hearts instead. Predict all three outputs before running again.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 03: QuizPractice

Lesson: #lesson/first-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Build the quiz-score exercise yourself, then retry with the changed starting score.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 04: Pack the loot pouch

Lesson: #arithmetic/arithmetic-remainder

You have 29 coins. Each full pouch holds 6.

1. Store 29 in an int coins and 6 in an int perPouch.
2. Print the number of full pouches, then the loose coins, on separate lines.
3. Use / and % with the variables. Check 0 coins and 30 coins by changing the starting value and predicting first.

File: src/Mission04.java

```text
javac -d out src/Mission04.java src/CheckMission.java
java -cp out CheckMission Mission04
```

Case 1 input:
```text
(no input)
```
Expected output:
```text
4
5
```

Remix: Use 8 coins per pouch. Explain why / and % answer different questions.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 04: BraceletPlanner

Lesson: #arithmetic/arithmetic-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Calculate full bracelets and leftover beads from the complete requirement in this step.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 05: Measure the training average

Lesson: #types/types-division

A player earned 7 points across 2 rounds. Keep the fraction.

1. Store points and rounds as int values 7 and 2.
2. Calculate a double average by converting an operand before division. Print the average.
3. On the next line print points / rounds. Explain why the results differ.

File: src/Mission05.java

```text
javac -d out src/Mission05.java src/CheckMission.java
java -cp out CheckMission Mission05
```

Case 1 input:
```text
(no input)
```
Expected output:
```text
3.5
3
```

Remix: Change to 10 points and 4 rounds. Predict the double and int results separately.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 05: ReadingSummary

Lesson: #types/types-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Build the independent reading summary, keeping counts, fractions, text and facts distinct.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 06: Build a player check-in

Lesson: #input/input-numbers

Let a real player supply a name and two round scores.

1. Read three complete lines: player name, first score, second score. Scores are valid integers from 0 to 50.
2. Use nextLine for each read and Integer.parseInt for the two score lines.
3. Print the name on one line, then the sum on another. Print no prompts for this checker.

File: src/Mission06.java

```text
javac -d out src/Mission06.java src/CheckMission.java
java -cp out CheckMission Mission06
```

Case 1 input:
```text
Ada
7
5
```
Expected output:
```text
Ada
12
```

Case 2 input:
```text
Sam Lee
0
8
```
Expected output:
```text
Sam Lee
8
```

Case 3 input:
```text
Jo
50
50
```
Expected output:
```text
Jo
100
```

Remix: Add a third score. Keep reading complete lines; predict the new total for three cases.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 06: BasketPlanner

Lesson: #input/input-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Read the requested lines, calculate the basket plan and run the supplied checks.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 07: Check the challenge pass

Lesson: #booleans/booleans-short-circuit

A challenge accepts levels 5 through 10, inclusive, and at least 2 tokens.

1. Read level then tokens on two lines. Both are valid integers from 0 to 20.
2. Store a boolean accepted using both inclusive level boundaries and the token rule.
3. Print that boolean only. Do not use if yet.

File: src/Mission07.java

```text
javac -d out src/Mission07.java src/CheckMission.java
java -cp out CheckMission Mission07
```

Case 1 input:
```text
5
2
```
Expected output:
```text
true
```

Case 2 input:
```text
10
2
```
Expected output:
```text
true
```

Case 3 input:
```text
4
2
```
Expected output:
```text
false
```

Case 4 input:
```text
11
2
```
Expected output:
```text
false
```

Case 5 input:
```text
7
1
```
Expected output:
```text
false
```

Remix: Change the maximum level to 12. Name the two new neighbouring boundary cases.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 07: ParcelCheck

Lesson: #booleans/booleans-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Combine the parcel rules and prove that accepted and rejected boundaries behave correctly.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 08: Open the potion stall

Lesson: #decisions/decisions-chain

The stall offers one item based on a player's coins.

1. Read a valid int coins from 0 to 50.
2. Print Potion if coins is at least 10; otherwise print Bandage if coins is at least 5; otherwise print Save.
3. Use an ordered if / else if / else chain. Print exactly one message.

File: src/Mission08.java

```text
javac -d out src/Mission08.java src/CheckMission.java
java -cp out CheckMission Mission08
```

Case 1 input:
```text
0
```
Expected output:
```text
Save
```

Case 2 input:
```text
4
```
Expected output:
```text
Save
```

Case 3 input:
```text
5
```
Expected output:
```text
Bandage
```

Case 4 input:
```text
9
```
Expected output:
```text
Bandage
```

Case 5 input:
```text
10
```
Expected output:
```text
Potion
```

Case 6 input:
```text
50
```
Expected output:
```text
Potion
```

Remix: Add a 20-coin Shield tier. Test 19, 20 and 21 before showing anyone your code.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 08: ParcelDecision

Lesson: #decisions/decisions-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Give the correct single parcel message, including the stated priority when two rules fail.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 09: Catch the missing last seat

Lesson: #boundaries/boundaries-regression

The shuttle accepts groups of 1 through 5. Its code accidentally rejects 5.

1. Read a valid int groupSize from 0 to 6. Print Ready for 1 through 5, inclusive; otherwise print Try again.
2. Run the supplied faulty starter with 5 first and save its failing output.
3. Repair the boundary and retest 0, 1, 4, 5 and 6. Explain the changed comparison.

File: src/Mission09.java

```text
javac -d out src/Mission09.java src/CheckMission.java
java -cp out CheckMission Mission09
```

Case 1 input:
```text
0
```
Expected output:
```text
Try again
```

Case 2 input:
```text
1
```
Expected output:
```text
Ready
```

Case 3 input:
```text
4
```
Expected output:
```text
Ready
```

Case 4 input:
```text
5
```
Expected output:
```text
Ready
```

Case 5 input:
```text
6
```
Expected output:
```text
Try again
```

Remix: Change the capacity to 7 and write five useful test inputs before editing the program.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 09: WorkshopBooking

Lesson: #boundaries/boundaries-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Make the new booking bug happen, then fix it. Keep the failing test and the passing test after your fix.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 10: Design the bonus round

Lesson: #checkpoint/checkpoint-change

After the independent checkpoint, try a fresh rule without a worked solution.

1. Read a valid int points from 0 to 100.
2. If points is at least 20, add 5; otherwise keep it unchanged. Print the final points.
3. Plan the variable and decision before writing. Use the checkpoint to attempt unfamiliar work independently first.

File: src/Mission10.java

```text
javac -d out src/Mission10.java src/CheckMission.java
java -cp out CheckMission Mission10
```

Case 1 input:
```text
0
```
Expected output:
```text
0
```

Case 2 input:
```text
19
```
Expected output:
```text
19
```

Case 3 input:
```text
20
```
Expected output:
```text
25
```

Case 4 input:
```text
21
```
Expected output:
```text
26
```

Case 5 input:
```text
100
```
Expected output:
```text
105
```

Remix: Change the threshold and bonus together. Produce new expectations without consulting the old output.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 10: Independent checkpoint

Lesson: #checkpoint/checkpoint-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Attempt PracticePlanner, the unfamiliar trace and AccessDecision repair before consulting references.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 11: Count the treasure ladder

Lesson: #loops/loops-sum

Step 1 earns 1 coin, step 2 earns 2, and so on.

1. Read a valid int steps from 0 to 8.
2. Use a while loop to add the numbers 1 through steps to a running total. Print only the total.
3. For 0 steps, the body must not run. Explain the counter update and stopping rule.

File: src/Mission11.java

```text
javac -d out src/Mission11.java src/CheckMission.java
java -cp out CheckMission Mission11
```

Case 1 input:
```text
0
```
Expected output:
```text
0
```

Case 2 input:
```text
1
```
Expected output:
```text
1
```

Case 3 input:
```text
3
```
Expected output:
```text
6
```

Case 4 input:
```text
8
```
Expected output:
```text
36
```

Remix: Start rewards at 2 instead of 1. Trace the zero-step case and a three-step case.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 11: PracticeMinutes

Lesson: #loops/loops-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Write the running-total program, test zero visits and explain why the loop stops.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 12: Light the even beacons

Lesson: #for-loops/for-bounds

Light a chosen number of beacons labelled with consecutive even numbers.

1. Read a valid int count from 0 to 5.
2. Use a for loop to print the first count positive even numbers, one per line.
3. For count 0, print nothing. Keep the loop counter in its header.

File: src/Mission12.java

```text
javac -d out src/Mission12.java src/CheckMission.java
java -cp out CheckMission Mission12
```

Case 1 input:
```text
3
```
Expected output:
```text
2
4
6
```

Case 2 input:
```text
0
```
Expected output:
```text
(no output)
```

Case 3 input:
```text
1
```
Expected output:
```text
2
```

Case 4 input:
```text
5
```
Expected output:
```text
2
4
6
8
10
```

Remix: Print the first count odd numbers instead. Test count 0, 1 and 5.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 12: SavingsPlan

Lesson: #for-loops/for-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Build and test the counted savings plan, including its zero and boundary cases.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 13: Keep the expedition log

Lesson: #input-loops/until-combine

Collect each treasure amount until the stop signal -1 arrives.

1. Read valid integer lines: amounts from 0 to 20, terminated by -1. At most 10 amounts arrive.
2. Print the number of amounts, then their total. A zero is an amount; -1 is never counted or added.
3. Read a fresh line on every continuing iteration. Do not require a record count first.

File: src/Mission13.java

```text
javac -d out src/Mission13.java src/CheckMission.java
java -cp out CheckMission Mission13
```

Case 1 input:
```text
5
0
3
-1
```
Expected output:
```text
3
8
```

Case 2 input:
```text
-1
```
Expected output:
```text
0
0
```

Case 3 input:
```text
0
-1
```
Expected output:
```text
1
0
```

Case 4 input:
```text
20
20
-1
```
Expected output:
```text
2
40
```

Remix: Change the stop signal to -9. Keep zero valid and retest an immediate stop.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 13: PracticeLog

Lesson: #input-loops/until-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Keep valid data, rejected data and the stop signal separate in a complete input log.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 14: Label the arena seats

Lesson: #nested-loops/nested-scope

Each row needs its own sequence of seat labels.

1. Read rows then seatsPerRow, each a valid int from 0 to 3.
2. Use nested loops and print each label as row,seat, starting both numbers at 1.
3. Reset the seat counter for each new row. If the number of rows or seats is 0, print nothing.

File: src/Mission14.java

```text
javac -d out src/Mission14.java src/CheckMission.java
java -cp out CheckMission Mission14
```

Case 1 input:
```text
2
2
```
Expected output:
```text
1,1
1,2
2,1
2,2
```

Case 2 input:
```text
0
2
```
Expected output:
```text
(no output)
```

Case 3 input:
```text
2
0
```
Expected output:
```text
(no output)
```

Case 4 input:
```text
1
3
```
Expected output:
```text
1,1
1,2
1,3
```

Remix: Skip seat 2 in each row using continue. Predict the exact labels before running.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 14: WorkshopSeats

Lesson: #nested-loops/nested-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Build the seating plan, inspect both counters and test the changed seating rules.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 15: Find the disappearing supplies

Lesson: #debugger/debug-repair

The running supply total keeps forgetting earlier deliveries.

1. The starter reads three valid integer deliveries from 0 to 20. It should print their combined total once.
2. Reproduce the wrong answer. In IntelliJ Debug, pause before each total reset and inspect delivery and total.
3. Move the reset to the right place (inside the correct braces), rerun the tests and explain the first moment a variable got a wrong value.

File: src/Mission15.java

```text
javac -d out src/Mission15.java src/CheckMission.java
java -cp out CheckMission Mission15
```

Case 1 input:
```text
4
6
2
```
Expected output:
```text
12
```

Case 2 input:
```text
0
0
0
```
Expected output:
```text
0
```

Case 3 input:
```text
20
1
0
```
Expected output:
```text
21
```

Remix: Read four deliveries instead. Explain why moving the reset is still necessary.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 15: WeekTotals

Lesson: #debugger/debug-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Investigate the weekly subtotal in IntelliJ and preserve real debugger states before repairing it.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 16: Give the reward one job

Lesson: #methods/methods-return

A reward helper should calculate a result and return it to its caller.

1. Write static int addBonus(int score, int bonus) returning score + bonus. It must not print.
2. In main, read score then bonus as valid ints from 0 to 20. Call your helper and print the returned value.
3. At a breakpoint in addBonus, explain how its parameters relate to the main variables.

File: src/Mission16.java

```text
javac -d out src/Mission16.java src/CheckMission.java
java -cp out CheckMission Mission16
```

Case 1 input:
```text
7
3
```
Expected output:
```text
10
```

Case 2 input:
```text
0
0
```
Expected output:
```text
0
```

Case 3 input:
```text
20
20
```
Expected output:
```text
40
```

Remix: Add a second helper that decides whether the returned score meets a target.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 16: WorkshopCost

Lesson: #methods/methods-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Implement the required helpers, call them from main and run the direct-helper and console checks.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 17: Build the training desk

Lesson: #console-integration/console-milestones

A tiny menu stores training minutes between commands.

1. Read valid integer command lines until 0: 1 reads one more line containing minutes (0 to 20), 2 prints the current total, any other command prints Unknown choice.
2. Use a helper static int addMinutes(int total, int minutes) to calculate each new total. Start the total at 0 and preserve it across commands.
3. Print no menu prompts for this checker. At most 10 commands arrive and the final command is 0. Build add, display and stop as separate milestones.

File: src/Mission17.java

```text
javac -d out src/Mission17.java src/CheckMission.java
java -cp out CheckMission Mission17
```

Case 1 input:
```text
1
5
1
3
2
0
```
Expected output:
```text
8
```

Case 2 input:
```text
2
0
```
Expected output:
```text
0
```

Case 3 input:
```text
9
1
0
2
0
```
Expected output:
```text
Unknown choice
0
```

Case 4 input:
```text
0
```
Expected output:
```text
(no output)
```

Remix: Add a reset command. Write an input sequence that proves earlier totals do not survive a reset.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 17: WorkshopSales

Lesson: #console-integration/console-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Build the complete menu program in milestones, then run all supplied input sequences.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 18: Save your first tested snapshot

Lesson: #git/git-first

Make your working Java program recoverable.

1. Use the separate version-control starter folder from this lesson. Run HelloVersions in IntelliJ and save the output.
2. Follow this step to initialise Git, inspect the exact staged source and commit the tested version.
3. Record the commit ID and explain the difference between the working source, staged source and saved commit.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 18: Two independently tested commits

Lesson: #git/git-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Make two meaningful Java changes, run each in IntelliJ, inspect staging and preserve the two commits.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 19: Choose a daily quest

Lesson: #choices/choices-values

Turn a small choice into exactly one quest label.

1. Read a valid int choice from 0 to 4.
2. Use a switch expression to select 1 -> Train, 2 -> Rest, 3 -> Review, and default -> Unknown.
3. Store the result in a String quest, then print it once.

File: src/Mission19.java

```text
javac -d out src/Mission19.java src/CheckMission.java
java -cp out CheckMission Mission19
```

Case 1 input:
```text
1
```
Expected output:
```text
Train
```

Case 2 input:
```text
2
```
Expected output:
```text
Rest
```

Case 3 input:
```text
3
```
Expected output:
```text
Review
```

Case 4 input:
```text
0
```
Expected output:
```text
Unknown
```

Case 5 input:
```text
4
```
Expected output:
```text
Unknown
```

Remix: Make choice 3 calculate a points value in a block and yield its label.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 19: TicketMenu

Lesson: #choices/choices-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Build the ticket menu and explain the selected branches and state updates.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 20: Count the enormous shipment

Lesson: #primitive-output/primitive-format

The supply count is too large for an int result.

1. Read crates (0 to 3000) then itemsPerCrate (0 to 1000000) as valid int lines.
2. Calculate long totalItems, converting an operand to long before multiplication. Print it.
3. Each item costs 0.25. Calculate the cost and print it to two decimal places on the next line using printf. The checker uses an English decimal point.

File: src/Mission20.java

```text
javac -d out src/Mission20.java src/CheckMission.java
java -cp out CheckMission Mission20
```

Case 1 input:
```text
3000
1000000
```
Expected output:
```text
3000000000
750000000.00
```

Case 2 input:
```text
0
1000000
```
Expected output:
```text
0
0.00
```

Case 3 input:
```text
3
7
```
Expected output:
```text
21
5.25
```

Remix: Try casting after multiplication. Preserve the large failing result and explain the order of operations.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 20: StockReport

Lesson: #primitive-output/primitive-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Build a formatted large stock report and prove the calculation remains safe at its stated bounds.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 21: Reverse the vault number

Lesson: #algorithm-practice/algorithm-digits

Rebuild a number by taking its digits from right to left.

1. Read a valid nonnegative int number from 0 to 999999.
2. Use % 10 and / 10 in a loop to reverse its decimal digits. Print the resulting int.
3. A reversed leading zero disappears: 120 becomes 21. Input 0 must produce 0. Use no arrays or String conversion.

File: src/Mission21.java

```text
javac -d out src/Mission21.java src/CheckMission.java
java -cp out CheckMission Mission21
```

Case 1 input:
```text
9070
```
Expected output:
```text
709
```

Case 2 input:
```text
120
```
Expected output:
```text
21
```

Case 3 input:
```text
0
```
Expected output:
```text
0
```

Case 4 input:
```text
1234
```
Expected output:
```text
4321
```

Case 5 input:
```text
9
```
Expected output:
```text
9
```

Remix: Trace 1002 in a state table. Explain why the input bound keeps the reversed int safe.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 21: AlgorithmTasks

Lesson: #algorithm-practice/algorithm-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Implement the twelve required helpers and justify their state, progress and boundaries.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 22: Practise sharing on your own computer

Lesson: #git-sharing/sharing-rehearse

Practise receiving somebody else's Java source before using a hosted remote.

1. Follow the practice on your own computer in this step, using the separate remote-sharing starter.
2. Open the received source in IntelliJ on JDK 21 and run ShareWelcome. Save the received output and source commit ID.
3. Explain which folder is the sender, which is the receiver, and what the remote stores. This practice does not count as sharing on GitHub.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 22: Independent hosted delivery

Lesson: #git-sharing/sharing-build

Your main mission: combine this unit's ideas in a program you can explain.

1. Push to GitHub, clone into a second folder and pull changes back. Run the received Java in IntelliJ and keep notes showing changes travelled both ways.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 23: Practise a real debugger trace

Lesson: #block1-gate/gate-gcd

Prepare with a taught example before the independent gate starts.

1. Open examples/GcdSubtract.java in IntelliJ and predict the changes to its two values.
2. Use a breakpoint and Step Over to compare your prediction with real states. Save two inspected transitions.
3. Explain why subtracting keeps the same common divisor, and why the numbers keep getting smaller. Keep this practice separate from your Block 1 test attempt.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

## Unit 23: Independent Block 1 gate

Lesson: #block1-gate/gate-write

Your main mission: combine this unit's ideas in a program you can explain.

1. Complete all five parts of the test: writing, tracing, fixing, reasoning and Git. After your attempt, compare with the teacher guide and take the fresh retry if needed.
2. The full task, its test cases and a record template are in this lesson step.
3. Save your Java file, your test results and one explanation in your own words. Note honestly any help you used. Ticking a mission off does not mean a teacher has checked it.

Remix: After recording this attempt, try a changed requirement on another day and explain it without the old answer.

What I saved: ____________________
Tests and explanation: ____________________
Help used: ____________________

