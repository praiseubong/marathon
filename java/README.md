# Java Marathon: foundation practice pack

## Debugging loops with breakpoints (Unit 15)

DailyTotalBug.java is deliberately faulty: 3 days at 10 minutes should total 30,
but it prints Total minutes: 10. Predict before investigating. From examples:

    javac -g DailyTotalBug.java
    jdb -classpath . DailyTotalBug

At the jdb prompt, type each command and wait for its result:

    stop at DailyTotalBug:7
    run
    locals
    next
    locals
    cont
    locals
    next
    locals

The first line-7 pause has day 1 and total 0. next executes the reset and stops
before the line-8 addition. cont reaches line 7 with day 2 and total 10; next
then exposes total 0 at line 8. The second-day reset erased earlier work.
The indicated executable line has not run yet for that pause. A for header may
be revisited for its update, and returning to the same line does not mean that
nothing happened. Use next to step over calls during this investigation.

locals shows available values; list shows nearby source; where shows the selected
call stack. print total + minutesPerDay evaluates without assigning to total.
clear DailyTotalBug:7 removes the repeated breakpoint. cont resumes the program;
exit ends the session. A deferred breakpoint before class loading is normal.
Use JDK 21 tools from the same installation. -g supplies local-variable information.
If source or locals are missing, verify the folder, source, class and compilation.

DailyTotalFixed.java preserves the total. Compile it with -g, run normally, then
launch jdb -classpath . DailyTotalFixed and use stop at DailyTotalFixed:8. The
addition-line pauses have totals 0, 10 and 20; the printed final total is 30.
Line 7 is now a comment. Exit, save and recompile after changes; an existing
paused process does not automatically run newly edited source. Test days 0-4
and minutesPerDay 0-60, including 4 days at 7 minutes (28). These are constants,
not keyboard input or runtime range validation.

Investigate practice/WeekTotals.java independently. It should print:

    Week 1 minutes: 15
    Week 2 minutes: 15
    Total minutes: 30
    Plan finished

Its original configuration is weeks 2, sessionsPerWeek 3 and minutesPerSession 5.
There is one misplaced initialization. Keep the loops and configuration while
repairing the cause. In practice compile javac -g WeekTotals.java and launch
jdb -classpath . WeekTotals. The original starter's addition is line 11:
stop at WeekTotals:11, then run. Use locals and cont to reach week 2, session 1.
Compare weekMinutes and totalMinutes before stepping. Use the current line number
after editing: source numbers can move. Save your observations in DebuggerRecord.md.

Test supported constants weeks 0-3, sessionsPerWeek 0-4 and minutesPerSession 0-60.
Configurations 0/3/5, 2/0/5 and 3/2/7 require no weekly lines with total 0, two
zero weekly totals, and three weekly totals of 14 with total 42, respectively.
The upper 3/4/60 case has three weekly totals of 240 and overall total 720.
Slashes separate constants here; edit the source and recompile for each case.

After restoring 2/3/5, run javac WeekTotals.java CheckWeekTotals.java, then
java CheckWeekTotals. This checks ONE original configuration with a ten-second
process timeout, not the changed cases or debugger skill. It exits 0 on a match,
1 on mismatch or timeout. A slow machine can also time out. Compile with -g again
before another debugger session. The checker internals are supplied infrastructure.

Fresh requirement: add 2 preparation minutes per week, even with no sessions.
2/3/5 now gives 17 each week and 34 overall; 2/0/5 gives 2 each week and 4 overall;
zero weeks still gives 0. Add preparation once per week. Restore the original
rule before using the original checker. Attempt before consulting the separate
solutions/WeekTotals.java. Your Java files, record and transcripts are separate
from browser progress backups. Unit 16 introduces simple methods next in Block 1.


## Nested loops and loop control (Unit 14)

In examples compile and run SeatLabels.java. Two rows with three seats print
Row 1 seat 1 through Row 2 seat 3 in row order, then Labels: 6. Change either
dimension to 0 and predict why no labels are printed. The website model accepts
dimensions 0-3 and separates both setups, tests, updates, printing and counting.

Compile and run SkipSeat.java: Seat 1, Seat 3, Seat 4, then Printed: 3. continue
skips the remaining body but still reaches the for update. In FirstFreeSeat.java,
seats before firstFree are unavailable. It prints Unavailable seat 1, Unavailable
seat 2, Choose seat 3, then Search finished. break skips the header update and
leaves the nearest loop. Try firstFree 1 and 4. These examples do not read input.

Complete practice/WorkshopSeats.java with nested for loops. Prompt and read four
trimmed int lines in order: Rows:, Seats per row:, Unavailable seat (0 for none):,
Maximum per row:. Read all four before checking their ranges. Accept rows 0-3 and
each other input 0-4. Any invalid range prints Check plan and Plan finished, with
no row or total lines. Words, fractions and missing lines are not handled here.

For each valid row, print Row and its number separated by one space. Start its
assigned count at 0. Visit seats from 1 through seatsPerRow. At the top of the
inner body, break when the assigned count reaches the maximum. Otherwise continue
when this seat equals the unavailable number. For any other seat, print Seat and
its number, then increase both the row count and the whole total by 1. After each
row print Assigned: and its count. After all rows print Total assigned: and the
total. Print Plan finished last. Each output item occupies its own line.

Inputs 2 / 4 / 2 / 2 produce these lines after the four prompts:
Row 1
Seat 1
Seat 3
Assigned: 2
Row 2
Seat 1
Seat 3
Assigned: 2
Total assigned: 4
Plan finished

Slashes above separate input lines; do not type them. Zero rows gives no row
sections; zero seats or maximum gives an empty section for each requested row.
Unavailable 0 means none. A number beyond the existing seats skips nothing.
A maximum above capacity assigns only available seats. All counts remain small.

In practice run javac WorkshopSeats.java CheckWorkshopSeats.java. Run your program
manually, then java CheckWorkshopSeats after your attempt. The checker supplies
twelve cases, each in a separate Java process with a ten-second limit. It exits
0 on a full match and 1 on mismatch or timeout. Slow computers can also time out;
inspect the message and run manually if necessary. Explain the control flow too:
output checks do not establish your use or understanding of the requested loops.

Fresh change: also reserve the last seat in each row. Skip a seat if it matches
unavailableSeat OR seatsPerRow. For 2 / 4 / 2 / 4 assign seats 1 and 3 in each row
for total 4. For 1 / 1 / 0 / 1 assign none. For 2 / 3 / 3 / 1 assign seat 1 per row,
total 2. Use changed expectations; restore the original rule for the old checker.
Attempt before consulting solutions/WorkshopSeats.java, and compile that reference
in its own folder. Keep your source and written reasoning separately from browser
progress. Unit 15, debugging loops with breakpoints, is available in Block 1.


## Input loops and stopping rules (Unit 13)

In examples compile and run PagesUntilStop.java. Enter pages 0-100, then -1 to
finish. Use at most 100 data entries; the code assumes that cap and valid page
values. Input 4, 0, 7, -1 gives 3 entries and total 11. -1 first gives zero of
both. Every read has a Pages (-1 to finish): prompt. The final lines are Entries:,
the count, Total pages:, the total, and Log finished. The sentinel is not data.

Compile and run ChooseTarget.java and ChooseTargetDo.java separately. Both accept
one target from 0-20 inclusive, using Daily target (0-20): before each read and
Check target after each invalid value. Inputs -2, 21, 5 give three prompts, two
error messages, then Target: and 5. Valid 0 or 20 first gives one prompt. The do
body executes before its first test; its target is declared before that body.
These target programs have no sentinel; even -1 means retry. Eventually enter a
valid target. They retry parsed invalid values, not malformed number text.

Complete practice/PracticeLog.java with a while loop. Prompt Minutes (-1 to finish):
before every read, including the first. Trim and parse an int. -1 finishes without
being rejected, counted, added or followed by another read. Values 0-120 inclusive
add to totalMinutes and increase accepted entries; zero is a valid entry. Other
ints print Check minutes and change neither result. After either body path prompt
and read again. After the loop print Accepted entries:, the count, Total minutes:,
the total, and Log finished, each on its own line. The contract allows at most 100
accepted records and supplies a final sentinel; you need not enforce that cap.

In practice run javac PracticeLog.java CheckPracticeLog.java, then java PracticeLog
with your own input. After attempting the task, run java CheckPracticeLog; it
supplies twelve cases automatically and stops any case exceeding ten seconds.
A matching run exits 0; a mismatch or timeout exits 1. Slow machines may also
time out, so inspect the message and run manually when needed. Explain your reads
and conditions as well as checking output. The checker is supplied infrastructure.

Test -1; 0 / -1; 25 / -1; and -2 / 0 / 15 / 121 / 120 / -1 (3 accepted, total 135).
Slashes separate lines; do not type them. Try all-rejected inputs then a sentinel.
Input after a sentinel must remain unread. For a fresh change, reserve -9 instead
and update the prompt to Minutes (-9 to finish):. Input -1 / 0 / 15 / -9 rejects -1,
accepts two entries and totals 15. -9 first gives zero entries; 120 / -9 totals 120.
Restore -1 and the original prompt before using the original checker again.

Attempt before reading solutions/PracticeLog.java; compile that same-named reference
in its own folder. Malformed text and input ending before a valid target or sentinel
are outside this unit's contract. A retry loop alone does not catch parsing or EOF
exceptions. Nested loops and break/continue are available in Unit 14, within Block 1.

## Counted loops with for (Unit 12)

In examples compile and run CountRoundsFor.java. Expected output: 1, 2, 3,
Finished on separate lines. Compare with CountRounds.java at limits 0, 1 and 4;
recompile after edits. Trace setup once, then test, body and header update.
The header counter is out of scope after for. Full assignments are used here.

Compile and run ReadingLogFor.java. It preserves ReadingLog's contract: days
0-3; one fresh daily line per day (assumed 0-100); zero days means no daily
reads and total 0; invalid days prints Check days. Input 3, 4, 0, 7 gives total
11. All completed valid-text runs end Log finished. No daily-value retries.

Complete practice/SavingsPlan.java. Always prompt Weeks to plan: and read a
trimmed int, then Weekly deposit: and read another trimmed int, before any
validation. Weeks must be 0-5 inclusive; deposit must be 0-100 inclusive. Print
Check weeks if weeks is invalid, otherwise Check deposit if deposit is invalid.
No schedule or total is printed for invalid inputs; weeks takes priority.

For valid inputs, start total at 0. Use for to label weeks from 1 through weeks.
Each body first adds deposit to total, then prints Week:, week, Saved:, total
on four separate lines. Read deposit once, not per week. After the loop print
Total saved: and total on separate lines. Zero weeks has no weekly rows and
total 0. Always finish with Plan finished once after the decision. Inputs are
whole-number text within int range; malformed or missing lines are not required.

In practice run javac SavingsPlan.java CheckSavingsPlan.java, then java SavingsPlan
with your own two input lines. 3 / 10 gives weeks 1, 2, 3 with balances 10, 20,
30, then total 30. Slashes here separate input lines; do not type them. After
your attempt run java CheckSavingsPlan: it supplies twelve cases automatically.
Each case has a ten-second limit; a stalled run is stopped. Slow machines can
also time out, so inspect and try manually. A match exits 0; other results exit 1.
The checker compares output; explain your source and its actual for loop too.

Fresh change: raise the maximum weeks to 7. Inputs 7 / 3 give weekly balances
3, 6, 9, 12, 15, 18, 21 and total 21; 8 / 3 gives Check weeks; 0 / 3 gives total 0.
Restore maximum 5 before using the original checker. Attempt the task before
opening solutions/SavingsPlan.java; compile the same-named reference separately.
Nested loops, shorthand updates, retry rules and checker process APIs are not
assessed by this lesson. Continue with planned Unit 13 within Block 1.

## Repetition with while (Unit 11)

Start after addressing the checkpoint gaps. In examples, run `javac CountRounds.java`,
then `java CountRounds`. Predict 1, 2, 3 and Finished on separate lines. Change limit
to 0, 1 and 4, recompile and trace the test, print and update actions. The condition
is checked before the body and once more after the last update. A zero limit prints
only Finished. Use the website's step model to compare your trace with stored values.

Compile and run ReadingLog.java in examples. At Days to record: supply 0-3. For each
requested day, enter one whole-number Pages today: value from 0-100. Input lines
3, 4, 0, 7 give total 11. Zero days performs no daily reads and prints total 0;
invalid counts print Check days. Every completed valid-text run ends with Log finished.
This worked example validates the day count only; daily values are assumed valid.

Complete practice/PracticeMinutes.java. Prompt Sessions to record: and accept a
trimmed int from 0-5 inclusive. Invalid counts print Check sessions and perform no
minute reads. Otherwise use while to read exactly that many records, prompting
Minutes practised: each time. Trim and parse each int; values from 0-120 inclusive
add to the total. Other values print Skipped invalid minutes and add nothing.
Every record advances the count, even when skipped; do not request replacements.
After a valid session count, print Total minutes: and the total on separate lines.
Zero sessions prints total 0 without minute prompts. All completed valid-text runs
end with Practice finished; invalid initial counts have no total. Malformed text
and missing lines are outside the required input contract.

From practice run `javac PracticeMinutes.java CheckPracticeMinutes.java`, then
`java PracticeMinutes` with your own inputs. After your attempt run
`java CheckPracticeMinutes`: it supplies twelve cases automatically. It starts a
separate process for each case and stops stalled/excessively printing runs after
ten seconds. Matching outputs exit 0; a mismatch or timeout exits 1. A very slow
machine can also time out; use a manual run to distinguish that from a loop defect.
The checker's process/stream code is supplied infrastructure, not assessed work.

Test zero, one, five and invalid session counts; distinct contributions; minute
endpoints 0 and 120; invalid values -1 and 121; mixed and all-skipped records.
Input lines 3, -1, 15, 121 give two skip messages and total 15. Keep the original
failing cases after a repair. Attempt before opening solutions/PracticeMinutes.java;
compile same-named starters and solutions in separate folders.

Fresh change: raise the maximum sessions to 7. Seven records with values 1 through
7 total 28. Eight sessions are invalid and require no further input; zero sessions
still total 0. Restore maximum 5 before using the original checker. Explain the
counter, accumulation and final false condition test in addition to matching output.

The missing-update fragment in the lesson is deliberately nonterminating: trace it
on paper before repairing it. Stop an accidentally running loop with Ctrl+C in the
terminal or the IDE Stop button. Save and compile the correction before retrying.

## First independent checkpoint (Unit 10)

Attempt tasks A-C before reading solutions. Save predictions and your first source
attempts in separate copies. Use practice/CheckpointRecord.md for input/output
evidence, help used, your level in each skill and recovery actions. The browser
backup does not include your Java files or this written record.

A: read examples/KitTrace.java and predict all five lines before running. Explain
the stored values after supplies changes, the cast and the selected branch. In
examples run `javac KitTrace.java`, then `java KitTrace`. Predict a second run with
the initial supplies value changed to 16; recompile, run and explain differences.

B: complete practice/PracticePlanner.java. Read a name, questions and sessions at
the exact prompts `Learner name:`, `Questions available:`, `Practice sessions:`.
Preserve the name; trim and parse numeric lines. Questions must be 0-60 inclusive;
sessions must be 1-6 inclusive. Invalid questions print `Check questions`; otherwise
invalid sessions print `Check sessions`. Question errors win when both are invalid.
For valid counts print `Practice plan:`, name, whole questions per session,
remainder and double average, each on its own line. Every completed valid-text
run ends with `Plan finished`. Calculate only after validation.

In practice run `javac PracticePlanner.java CheckPracticePlanner.java`, then
`java PracticePlanner` with your own inputs. Ada Okafor / 11 / 2 gives 5, 1, 5.5
after the plan heading and name. Write expected normal, boundary, invalid and
both-invalid cases before running. After your own attempt, `java CheckPracticePlanner`
supplies twelve cases without typing; a match exits 0 and a mismatch exits 1.
The checker code is supplied infrastructure. Full requirements, references and
the evidence rubric are in the website and PDF.

C: practice/AccessDecision.java is deliberately faulty. Run `javac AccessDecision.java`,
then `java AccessDecision`. The rule requires a negative count to print `Check count`,
0-4 to print `Keep practising`, and 5 or more to print `Ready for review`.
The prompt is `Exercises completed:` and the final line is `Check finished`.
Find a failing input, record the original output, trace the conditions, repair
the cause and retain regression tests. Malformed numeric text and missing lines
are outside these tasks; they may fail before decisions execute.

After saving tasks A-C, compare with the references in the website or solutions
folder. Compile same-named solutions in their own folder. Record support honestly;
a passing checker is not proof of independence. Assess the three skill dimensions
in your record to select focused recovery before retrying.

Fresh changes: increase planner sessions to a maximum of 8 and predict/run 16/8,
17/8, 18/9, 0/8 and -1/9 with any name. The original checker still targets maximum 6;
restore that limit before using it again. Raise the repaired access threshold to 8
and test 7, 8, 9, -1 and 0. Save complete expected and actual outputs. Revisit after
a delay with new inputs or a teacher-chosen requirement. This is a checkpoint on
Units 01-09, not the complete Block 1 mastery gate.

## Boundaries and debugging (Unit 09)

ReadingBoundaryBug.java and practice/WorkshopBooking.java are **deliberately faulty**. They compile, but selected outputs violate the lesson requirements. Use a separate record in practice/DebuggingNotes.md for each defect. Write the expected result from the requirement before running, then record the actual result, cause, correction and retests.

In examples, run `javac ReadingBoundaryBug.java`, then `java ReadingBoundaryBug`. Try -1, 5, 15 and 25 separately: the selected messages match all four intended classes. Now supply 10: the requirement says Target met, but the program prints Keep reading. Every completed run also prints the Pages read: prompt and Check finished on separate lines. Trace the conditions at 10 and repair the first disagreement. Compile successfully, then rerun 9, 10, 11, -1, 0, 19, 20 and 21. Compare your attempt with `javac ReadingBoundaryFixed.java` and `java ReadingBoundaryFixed` only after explaining your correction.

In practice, run `javac WorkshopBooking.java CheckWorkshopBooking.java`, then `java WorkshopBooking`. Supply availability and request as two separate whole-number lines. Availability must be non-negative; requests must be 1 through 4 inclusive and no greater than availability. Error priority is Check availability, then Check request, then Not enough seats. A successful booking prints Booked and remaining seats. Each completed run ends with Check finished. The prompts are Seats available: and Seats requested:.

Record a failing input before using `java CheckWorkshopBooking`. It supplies twelve cases without typing and reports the first mismatch (exit 1), or all matches (exit 0). Repair one cause, compile, rerun the failing input and retain earlier cases. Try 6/0, 6/1, 6/4, 6/5, 1/2, 2/2, 3/2, -1/1, 0/1, 1/1, -1/0 and 0/0. Here slashes separate input lines; do not type them. The checker infrastructure is supplied, not assessed student code.

After your own repair, consult solutions/WorkshopBooking.java if needed, compiling it in its own folder because it shares the starter's class name. For a fresh requirement, close the reference and change the maximum request to 6. Predict and test 8/5 (Booked, 3), 6/6 (Booked, 0), 8/7 (Check request), 6/0 (Check request), 4/4 (Booked, 0) and -1/0 (Check availability). The checker still encodes maximum 4; restore that rule before using it again. A passing checker cannot establish understanding.

Malformed numeric text still fails during parsing; missing input can fail before decisions run. Confirm the intended file was saved and compiled successfully before trusting a run: an old .class file can remain after a failed compilation.

## Decisions with if/else (Unit 08)

In examples, run `javac ReadingDecision.java`, then `java ReadingDecision`. At `Pages read:`, supply one non-negative whole-number line. For 9, expect Keep reading then Check finished; for 10, expect Target met then Check finished. Run 0 and 20 too. Explain why the unused body is skipped and why the final line appears on both paths.

Run `javac ReadingAdvice.java`, then `java ReadingAdvice`. This version handles negative counts first, then checks the stretch target of 20, the normal target of 10 and the remaining valid counts. Predict and run -1, 0, 9, 10, 19, 20 and 21. The selected messages are Enter zero or more pages, Keep reading, Keep reading, Target met, Target met, Stretch target met and Stretch target met, respectively. Each completed run ends with Check finished. It gives one response and finishes; it does not retry. Malformed or out-of-range numeric text still fails during parsing.

Complete practice/ParcelDecision.java. Read weight and destination at the prompts `Weight in grams:` and `Destination:`. Weight must be 1 through 2000 inclusive; destination must be exactly `local` or `nearby`. Trim the numeric line only. Choose exactly one message: invalid weight gives `Check the weight`; otherwise unsupported destination gives `Destination unavailable`; otherwise give `Ready to send`. Always print `Check finished` after the choice in a completed run. If both rules fail, weight has priority.

Run `javac ParcelDecision.java CheckParcelDecision.java`, then `java ParcelDecision` to test your own predictions. Run `java CheckParcelDecision` after your attempt: it supplies seven cases automatically and needs no typing. It compares complete output, exits with status 0 for a match and 1 for a mismatch. Its loop, arrays and stream handling remain supplied scaffolding.

Test 1/local, 2000/nearby, 0/local, 2001/nearby, 500/far, 500/Local and -1/far, using separate input lines rather than typing the slash. Add 1999/local, 1/nearby, 500 with an empty destination and 0/far. Attempt before opening solutions/ParcelDecision.java; compile the same-named reference in its own folder.

For a fresh change, make destination failure take priority over weight failure. Predict -1/far (Destination unavailable) and 0/local (Check the weight), change the chain, recompile and test. Restore weight-first priority before using the supplied checker again. Explain the selected branch and skipped alternatives, not only the final output.

## Comparisons and boolean expressions (Unit 07)

In examples, run `javac ReadingRules.java`, then `java ReadingRules`. Supply pages and sessions as separate whole-number lines. The program prints `Reading checks:` followed by pagesValid, sessionsValid, inputsValid and targetMet. Its target is an average of at least 5 pages per session; pages must be non-negative and sessions positive. For 10/2 expect true, true, true, true; for 9/2 expect true, true, true, false; for 10/0 expect true, false, false, false. Here slashes separate supplied answers, not characters to type. Explain why the last run skips the average. Parsing failures still end the program.

Complete practice/ParcelCheck.java from the lesson requirement. Read weight in grams and destination. Accept weights 1 through 2000 inclusive, and exactly `local` or `nearby` as lowercase destination text. Trim only the numeric input. Print the exact prompts `Weight in grams:` and `Destination:`, followed by `Parcel checks:` and the four booleans weightInRange, destinationSupported, canSend and needsChange, on separate lines. Write expressions for each rule; the solution needs no decisions or loops.

Run `javac ParcelCheck.java CheckParcel.java`, then `java ParcelCheck` for your own predictions and inputs. Run `java CheckParcel` after your attempt: it automatically supplies seven cases and reports the first mismatch. Do not type into this checker. It exits with status 0 for all matches, 1 for a mismatch. Its arrays, loop, methods and stream handling are supplied infrastructure; reproducing them is not part of this unit.

Test 1/local, 2000/nearby, 0/local, 2001/nearby, 500/far, 500/Local and -1/far. Also try an empty destination, spaces around a weight and spaces around a destination. Use one answer per line. Compare your predictions with the lesson table. Attempt before revealing solutions/ParcelCheck.java; compile the same-named reference in its own folder.

For a fresh requirement, change the maximum to 1500, recompile and predict 1499, 1500 and 1501 with local. The supplied checker targets the original 2000-gram maximum: restore that rule before using it again. Matching output is useful feedback; explaining each condition and a new boundary provides evidence of understanding.

## Keyboard input (Unit 06)

Use an interactive terminal. In examples, run `javac NameEcho.java`, then `java NameEcho`. At `Reader name:`, type Ada Okafor and press Enter. The program prints the complete name. Run `java NameEcho` again and supply another name; no recompilation is needed unless you change source code.

Compile and run InteractiveReadingSummary.java in examples. Answer its three prompts with a name, whole-number pages read and positive whole-number sessions, one answer per line. Ada Okafor / 11 / 2 produces a 5.5 average; Tobi / 12 / 2 produces 6.0; Mina / 11 / 4 produces 2.75; Mina / 0 / 2 produces 0.0. The slashes here separate answers; do not type them. Number lines are trimmed before parsing.

Complete practice/BasketPlanner.java using the website or PDF requirement. The import and Scanner setup are supplied. Use exactly these prompt lines: `Fruit label:`, `Number of fruit:`, `Fruit per basket:`. Read a full line per answer, parse the two counts, then print `Basket plan:`, the fruit label, full baskets and leftover fruit on separate lines. Use non-empty labels, non-negative fruit counts and positive basket sizes within a small int range.

Run `javac BasketPlanner.java CheckBasketPlanner.java`, then `java BasketPlanner`. Enter Red apples, 17 and 5 on separate lines for 3 full baskets and 2 fruit left. After your attempt, run `java CheckBasketPlanner`; it supplies those three answers itself, so do not type into the checker. A matching output exits with status 0; a mismatch exits with status 1. It checks the original case only and does not establish understanding.

Run BasketPlanner again for Green pears / 20 / 5 (4, 0), Plums / 3 / 5 (0, 3), Oranges / 0 / 5 (0, 0), and Mangoes / 29 / 4 (7, 1). Keep the same compiled source. Try spaces around number lines and a label with spaces. Attempt the task before looking at solutions/BasketPlanner.java; compile the reference in its own folder.

These first input programs do not retry or enforce task-validity rules. Malformed or out-of-range int text causes NumberFormatException, and an input source ending too early can cause NoSuchElementException. A positive denominator is required: zero sessions in the floating-point average produces Infinity or NaN; zero basket size in integer division fails with ArithmeticException. Comparisons, decisions and loops will teach explicit validation later.

## Types, names and conversions (Unit 05)

After arithmetic, run `javac LearningSummary.java` and `java LearningSummary` from examples. Expected lines: Ada, 3.5, true. With totalPoints changed to 8, expect Ada, 4.0, true. Change practiceComplete to false to change the final line. Recompile after every source change.

Complete practice/ReadingSummary.java from the written requirement. Mina read 11 pages over 2 sessions and her log is incomplete. Choose names and types for the facts and fractional average; print the name, average and completion fact. Run `javac ReadingSummary.java CheckReadingSummary.java`, `java ReadingSummary`, then `java CheckReadingSummary`. Expected original lines: Mina, 5.5, false. The supplied checker compares only those original outputs and exits with status 0 for a match, 1 for a mismatch.

Keep Mina and false while testing pages/sessions: 12/2 produces 6.0; 11/4 produces 2.75; 0/2 produces 0.0. Use `java ReadingSummary` for variations and restore 11/2 before using the original checker. Try name Tobi and completion true as a separate change. Keep counts small and sessions positive. Type choice, cast placement and reasoning need explanation in addition to matching output. Attempt the task before consulting solutions/ReadingSummary.java; compile the same-named reference in its own folder.

## Arithmetic and integer division (Unit 04)

After variables, run `javac PencilBags.java` and `java PencilBags` from examples. Expected output: 3 and 2 on separate lines. Change pencils to 20 for 4 and 0, or 3 for 0 and 3. Keep the group size positive.

In practice, complete BraceletPlanner.java: calculate complete bracelets and leftover beads, then print each answer on its own line. Starting with 29 beads and 6 per bracelet should produce 4 and 5. Run `javac BraceletPlanner.java CheckBracelets.java`, `java BraceletPlanner`, then `java CheckBracelets`. The checker accepts the original output and exits with status 0; a mismatch exits with status 1. It does not establish understanding.

Keep beadsPerBracelet at 6 and test beads values 30 (5, 0), 3 (0, 3), and 0 (0, 0). Then try 29 beads with 4 per bracelet (7, 1). Recompile after each change. Use `java BraceletPlanner` for these variations; restore 29 and 6 before running the original checker. Non-negative item counts and positive group sizes are prerequisites for this packing task. Do not divide or take remainder by zero.

Attempt the task before opening solutions/BraceletPlanner.java. Compile same-named starters and solutions in separate folders. The website and PDF explain each operation, the run commands and the supplied scaffolding.

## Variables and assignment (Unit 03)

Use JDK 21 (or a newer compatible JDK). Run `java -version` and `javac -version` to check that both tools exist. The course website has a setup guide.

Start with one variable before the BookCounter and ReadingTracker tasks. In examples, run:

    javac QuizScore.java
    java QuizScore

Expected output: 0, 1, 2 on three separate lines. Change the initial score from 0 to 5; predict 5, 6, 7 before running again.

Your first independent task is practice/QuizPractice.java. A quiz starts with 3 bonus points and earns 2 for each correct answer. Show the score after the first and second correct answers: 5 and 7. Write the declaration, updates and printing statements yourself. Compile and run with `javac QuizPractice.java` and `java QuizPractice` from practice. Change the starting score to 10 and check for 12 and 14. Only then consult solutions/QuizPractice.java if needed; compile same-named solution files in their own folder.

Once you can explain those updates, continue with the multi-variable examples below.

Open a terminal in `examples`:

    javac HelloJava.java
    java HelloJava
    javac BookCounter.java
    java BookCounter

Expected output: HelloJava prints `Hello, Java!`; BookCounter prints `5`.

Open a terminal in `practice`. Edit ReadingTracker.java and leave CheckPractice.java unchanged:

    javac ReadingTracker.java CheckPractice.java
    java ReadingTracker
    java CheckPractice

The required output is three separate lines: 17, 17, 15. The starter deliberately does not meet the requirement until you add the statements. The supplied runner exits with code 1 for a mismatch and 0 for matching output. It captures text; it does not assess your design or understanding.

After the original task passes, change totalPages to 30 and predict 23, 23, 21 before running. Restore 24 before running the fixed-value checker again.

Try the task before reading solutions/ReadingTracker.java. That file has the same class name as the exercise. Compile it in its own folder, not together with the starter. After consulting it, close it and rebuild your own answer from a blank main body.

Help request: describe the intended result, actual result, exact error, smallest relevant code, and what you already tried. Explain why changing pagesRead does not automatically update pagesLeft.

## Unit 16: simple methods and parameters

In examples, compile and run MethodGreeting, MethodCopies and ReadingMethods separately. In practice, attempt WorkshopCost.java, then run `javac WorkshopCost.java CheckWorkshopCost.java` and `java CheckWorkshopCost`. The supplied checker directly tests isValidSeats and totalCost, then twelve console cases in separate processes with ten-second limits. It expects the original fee-free rule. Inspect main to verify it uses all three helpers, test a fresh fee of 3 manually, and save MethodsRecord.md and your source separately. Compile the same-named reference in solutions separately from practice. Numeric input expects complete int text; malformed text and missing lines may fail during parsing.

## Unit 17: console project

In examples, run `javac ReadingClub.java`, then `java ReadingClub`. In practice, attempt WorkshopSales.java in small milestones. Run `javac WorkshopSales.java CheckWorkshopSales.java` and `java CheckWorkshopSales` for twelve complete original sequences; each runs in a separate process with a ten-second limit. Also inspect all four helper calls and perform fresh manual tests. For the real debugger task, compile `javac -g WorkshopSales.java DebugWorkshopSales.java`, launch `jdb -classpath . DebugWorkshopSales`, set a breakpoint in your WorkshopSales credits assignment and compare the first and second sales using locals, cont and next. The supplied launcher automatically feeds 1,2,1,3,0 and is scaffolding, not learner-authored streams or arrays. Save ConsoleProjectRecord.md and your source separately. Numeric lines must be int text with an eventual choice 0 and at most 100 accepted transactions. The fresh fee of 2 changes expectations; restore the original fee-free rule before using the original checker. Compile the same-named reference separately.
## Unit 18: local Git versions

Copy the complete version-control folder, including .gitignore, to a separate practice location outside any existing repository. It includes HelloVersions.java, README.md and GitRecord.md. Follow the website's Git unit or its printable notes to initialize local history, inspect staged contents and save a verified baseline plus two independent changes. Do not initialize this entire downloaded pack as the exercise repository. Install Git and JDK 21 before going offline. Git history and your written evidence must be backed up separately from browser progress. Remote sharing is later practice.
## Unit 19: updates and choices

examples/UpdateTrace.java, SwitchPaths.java and ReadingActions.java are runnable
worked examples. Copy practice/TicketMenu.java, CheckTicketMenu.java and
ChoicesRecord.md into a fresh practice folder. Compile with JDK 21:

    javac TicketMenu.java CheckTicketMenu.java
    java TicketMenu
    java CheckTicketMenu

The checker tests helper results and twelve original 6/4-price transcripts in
separate processes with a ten-second limit and bounded output. The solution is in
solutions/TicketMenu.java; attempt the task before opening it. Teachers must also
inspect the actual syntax/helper calls and request a fresh explanation and change.
Keep complete int input lines, an eventual choice 0 and at most 100 accepted
tickets. Malformed input, early EOF, cap enforcement and checker infrastructure
are outside the assessed task. Preserve ChoicesRecord and source independently
of browser progress. Save tested milestones using Unit 18's local Git workflow.


Unit 22: copy the four files in remote-sharing into a NEW separate author folder. Follow #git-sharing for local rehearsal and actual hosted evidence. Preserve .git history in a separate backup; the browser export keeps only progress.


## Unit 23: observed Block 1 gate

Follow #block1-gate or the learner packet before opening gate/solutions. Complete
the runtime/IntelliJ and examples/GcdSubtract preparation first. Write the entire
class/main in gate/attempt/SessionAudit.java from the English brief; the starter
contains no runnable program. Copy GateChecks.java into the attempt folder,
compile only the chosen source and checker, run the program yourself, then use
java GateChecks sessions. Follow gate/README.md for the label wrappers and routes.
Preserve the pre-run twenty-line trace and original fault files before repair.

Form B uses gate/retry/ParcelAudit.java and java GateChecks parcels, with fresh
trace/repair/label rules. Compile references in their own folder. All numeric
lines are parseable int text with surrounding whitespace allowed; rejected values
eventually lead to accepted input. Checks enforce bounded process time/output,
not source ownership, actual IDE/hosted skills or a mastery decision. Save
Block1GateRecord.md, source, traces, diagnostics/tests and hosted history separately
from browser progress. Help or prior key exposure requires unseen work for
independent assessment. Delayed transfer and pilot/workload evidence are pending.
