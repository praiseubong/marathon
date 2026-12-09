# Java Marathon: curriculum and teacher notes

Edition: 15 November 2026. Stage 1 is a provisional 480-hour plan. Units 01-23 learning and assessment materials are delivered; observed learner gate and pilot/workload evidence remain pending.

## Stage 1 allocation

| Block | Teaching | Problem solving & DSA | Graded project | Questions | Assessment | Total |
|---|---:|---:|---:|---:|---:|---:|
| 1: Think like a programmer | 60 | 42.5 | 0 | 15 | 2.5 | 120 |
| 2: Give your code structure | 52 | 50.5 | 0 | 15 | 2.5 | 120 |
| 3: Design with objects | 58 | 44.5 | 0 | 15 | 2.5 | 120 |
| 4: Build with confidence | 45 | 32.5 | 25 | 15 | 2.5 | 120 |

## Block outcomes and prerequisites

### Block 1: Think like a programmer

Prerequisites: Basic files, folders and typing; no programming experience.

Exit evidence: Write, trace and debug a small program from a fresh requirement. Explain a change.

### Block 2: Give your code structure

Prerequisites: Block 1: variables, scope, decisions, loops, simple methods and tracing.

Exit evidence: Decompose a task; explain mutation versus reassignment; process an array and justify cost.

### Block 3: Design with objects

Prerequisites: Block 2: methods, references, arrays, strings and call-stack reasoning.

Exit evidence: Build and test collaborating classes; defend responsibilities; implement a changed requirement.

### Block 4: Build with confidence

Prerequisites: Block 3: objects, interfaces, equality contracts, exceptions and tests.

Exit evidence: Deliver a tested console application with load/save behaviour; explain its collection choices.

## Concept ledger for delivered material

| Concept | Introduction | Independent evidence | Revisit |
|---|---|---|---|
| Source file, class wrapper, compile/run | Setup guide | Change greeting and recompile | Run BookCounter |
| Output, statement, compiler error | Output refresher | Add a line; repair a missing semicolon | ReadingTracker outputs |
| int declaration and initialisation | Variables: understand | Declare pagesLeft | Fresh apples trace |
| Assignment and expression evaluation | Variables: worked trace | Change pagesRead, then recalculate | +1/+7/+30 calendar-day review |
| Stored value versus live formula | Variables: worked trace | Explain 17, 17, 15 | Changed totals and fresh contexts |

Supplied scaffolding: class/main signature explained in setup; CheckPractice is a provided output-capture tool, not student-authored code. Detailed arrays, objects, imports and output streams are not assessed here.

## Required project teaching map

| Requirement | Planned teaching before Project 1 |
|---|---|
| Input, decisions, loops, simple methods | Block 1 |
| Decomposition, references and array processing | Block 2 |
| Encapsulation, collaborators, appropriate interfaces, exceptions, tests | Block 3 |
| Generics at Master level (bounded types, wildcards, PECS, erasure), collection contracts and justified collection choices | Block 4, generics first, before integration |
| Basic text-file load/save and failure handling | Block 4 before persistence milestone |

Project 1 requires at least one interface and one abstract class, each justified in the README, as the Stage 1 specification states; the Block 3 domain-model exercise must therefore leave a genuine place for both. Full I/O depth comes later, after the explicitly taught basic persistence subset.

## Mastery and recovery

Not yet: cannot trace values. With support: completes with substantial hints. Independent: solves a fresh task and explains without solution help. Retained/transferable: repeats after a delay in a changed context. Self-reported completion and quiz scores alone do not establish independent mastery.

Recovery: trace one statement at a time; compare declaration with reassignment; retry a fresh example. Do not force a whole-block repeat for a single remediable gap.

Teacher ownership check: change the reading-tracker total to 30, predict 23/23/21, implement it, and explain the unchanged middle result. The provided fixed-output checker is for the original 24-page task.

Pilot evidence: active study time, independent success, hint use, repeated misconceptions and fresh-task retention after about a week. Twenty 20-minute reviews require 6 hours 40 minutes, separately budgeted from student hours.

## Later required route and extensions

- Modern Java & data: Functional Java, standard APIs, SQL, JDBC, HTTP and application design.
- Backend & delivery: Spring, persistence, security, testing, deployment and operational debugging.
- Professional practice: Unfamiliar codebases, collaboration, problem solving, technical communication and interviews.

Extension candidates: Full JavaFX application; Second enterprise implementation with Jakarta EE; Deeper reactive programming. Final placement and hours remain explicit later-scope decisions. The original 1,440 hours are a reference until the revised full programme is reconciled.

## Editorial and verification rules

Explain prerequisites before using them. Label supplied scaffolding. Use meaningful names, four-space Java indentation and complete runnable examples. Show normal and boundary behaviour where relevant. Generate the site and PDF from the same lesson data; display Java from its runnable source. Provide hints before solutions. Keep completion separate from independent evidence. Test links, offline operation, progress backup, Java output and PDF layout before releasing a batch.


## Begin with a purpose and one value

Do not introduce the multi-variable puzzle until the learner can explain the one-variable program. Use the new checks to identify the first unclear step. The lesson's educational value must be established through independent work, changed requirements and delayed recall with actual learners; website checks only establish software behaviour.

Introduction: You are making a quiz. It starts at zero points. Each correct answer earns one point. How can the program remember the score between questions? We will build the answer one small step at a time.

- Why does a program need a variable?: Identify the piece of information the program must remember.

- Give that value a name in Java: Read every piece of one Java statement.

- Read the value and show it: Distinguish storing a value from displaying it.

- Replace the current value: Understand assignment before doing arithmetic with it.

- Use the old value to calculate the next one: Explain the order of work in score = score + 1;.

- Put the idea into a real program: Use a variable to meet a written requirement, then adapt the program.

Check improvement through these behaviours:
- Read code: Given a short new program, state the current value after each statement and predict its output.
- Write code: Turn a new points or item-count requirement into a variable, updates and output statements.
- Reason about a change: Change the starting value and explain why the same update instructions still work.
- Debug: Explain why score = 1 keeps resetting a score, and replace it with an appropriate update.
- Remember it and use it elsewhere: After a break, solve a similar count problem with a different context and explain it without the reference.

## Unit 04: arithmetic and integer division

Ask for 29 beads with 4 per bracelet, then a fresh count below the group size. Require the learner to choose the operators and explain the result before running. Record whether they worked independently, used hints, or needed the worked example. A correct output alone does not establish understanding. If division and remainder are confused, physically group 17 objects into fives before revisiting the symbols.

| Concept | Introduction | Independent evidence | Review |
|---|---|---|---|
| Operators and precedence | Steps 1-2 | Explain the selected operations | Predict a grouped expression |
| Integer division and remainder | Steps 3-4 | BraceletPlanner with changed counts and group size | Seats and rows, plus a fresh teacher-chosen context |
| Boundary cases and runtime failure | Steps 3, 6 and 7 | Exact groups, fewer than one group, zero items | Explain why a zero group size is invalid |

Arithmetic completion and review dates are stored separately from variables, in the same exportable progress backup. Old backups remain readable and restore arithmetic as incomplete.

The supplied CheckBracelets runner checks only the original 29/6 task. Inspect the expressions and request the 29/4 variation before recording independent evidence.

## Unit 05: types, names and conversions

Ask for 11 pages over 4 sessions, then change the name and completion fact. Require an explanation of why casting before division matters and why String "11" differs from int 11. Ask the learner to diagnose a double destination receiving int division. If they struggle, trace the right-hand expression separately from the store. Record independent work, hints and a fresh attempt after a delay; output matching alone cannot establish understanding.

| Concept | Introduction | Independent evidence | Review |
|---|---|---|---|
| int, double, String, boolean and literals | Steps 1-2 | Choose all four types in ReadingSummary | Change text, counts and completion independently |
| Meaningful and legal variable names | Step 3 | Explain each chosen name; keep casing consistent | Diagnose a misspelled name |
| Widening, cast placement and narrowing | Steps 4-5 | Preserve 11 / 4 as 2.75; avoid casting after division | Diagnose the 9 / 2 example |
| Range and precision limits | Step 6 | Explain why successful compilation is insufficient | Distinguish int overflow from floating-point approximation |

CheckReadingSummary validates only the original Mina / 11 / 2 / false task. Request changed totals and a changed divisor, and inspect the expression rather than treating copied output as evidence. Types completion and review history are separate and included in the shared backup. Older backups restore missing lessons as incomplete.

## Unit 06: keyboard input

Ask the learner to run the same compiled basket program with a two-word label and a fresh item count. Have them point to each prompt, line read, parse and calculation. Then supply seven instead of a number and ask which stage failed. Ask why zero can parse while violating a positive-group-size requirement. Record independence and hint use, and revisit with a fresh run after a delay. Do not assess exception handling, loops or object design before those topics are taught.

| Concept | Introduction | Independent evidence | Review |
|---|---|---|---|
| Prompt, line read and waiting | Steps 1-3 | Run BasketPlanner with a two-word label | Explain the nextLine pause before Enter |
| Scanner import and setup | Step 2 | Reuse the supplied reader consistently | Identify input versus output direction |
| Numeric text, trim and parseInt | Step 4 | Parse counts from new input lines | Trace text through numeric conversion |
| Reading, parsing and task validity | Steps 5-6 | Diagnose malformed text and a zero group size | Distinguish waiting from input ending |

CheckBasketPlanner supplies the original input automatically. It compares prompts and results, not understanding. Use fresh runs without source edits for independence evidence. The lesson expects valid task inputs; do not require exception handling, decisions or loops before they have been taught. Keyboard-input completion and reviews are separate and included in the shared backup.

## Unit 07: comparisons and boolean expressions

Ask for the maximum-1500 parcel change and watch the learner predict 1499, 1500 and 1501. Ask why || is wrong inside a numeric range and && is wrong between two alternative destination words. Require an explanation of a stored boolean after an input changes and of a skipped division. If they struggle, return to one comparison, then two separately named answers. Record assistance and revisit a fresh task after a delay. Do not assess writing loops, arrays, custom methods or exception handlers through the supplied checker.

| Concept | Introduction | Independent evidence | Review |
|---|---|---|---|
| Numeric comparisons and inclusive boundaries | Steps 1-2 | Parcel weights 0, 1, 2000 and 2001 | Change maximum to 1500 |
| Equality, assignment and stored boolean values | Step 3 | Explain an answer after its source count changes | Seats trace with new values |
| AND, OR, NOT and grouping | Steps 4-5 | Combine weight and destination requirements | Explain why the opposite operator fails |
| Short-circuit evaluation | Step 6 | Explain the skipped average in ReadingRules | Reverse a guard and diagnose the failure |
| String contents and equals | Step 7 | Accept local/nearby and reject Local/empty text | Explain the whitespace policy |

CheckParcel supplies seven input cases automatically, including accepted endpoints and rejected values. Its arrays, loops and stream-handling code are supplied scaffolding. Students write only the taught input statements and boolean expressions. Conditions on parsed numbers do not catch parsing exceptions. Comparisons completion and reviews are independent and included in the shared backup.

## Unit 08: decisions with if/else

Ask the learner to reverse the parcel-error priority and predict -1/far and 0/local before editing. Ask why two independent if statements could print conflicting advice, and why a statement after the chain runs for every completed branch. Check the seat update trace with 0 and 2, and ask where a result variable must be declared if it is printed later. If needed, recover with one if and one false input before extending the chain. Record assistance and revisit a fresh task after a delay. Do not assess writing loops, arrays, custom methods or exception handlers through the supplied checker.

| Concept | Introduction | Independent evidence | Review |
|---|---|---|---|
| Conditional action, alternatives and continuation | Steps 1-3 | Exactly one parcel response and one final line | Trace both sides of ReadingDecision |
| Block scope and definite assignment | Step 4 | Explain where a shared result belongs | Repair a result assigned on only one path |
| Ordered choices and independent checks | Steps 5-6 | Both-invalid parcel follows weight-first priority | Reverse the requested priority |
| Braces, empty statements and logical errors | Step 7 | Explain why an extra semicolon changes execution | Test one true and one false case |
| Validation followed by classification | Step 8 | Cover all ReadingAdvice branches | Fresh threshold change |

CheckParcelDecision supplies seven inputs automatically, comparing the exact prompts, selected message and shared continuation. Students need not reproduce its arrays, loop or stream handling. A branch test is not a retry loop; malformed numeric text still fails before these conditions. Decisions progress and review dates are separate and included in the shared backup.

## Unit 09: boundaries and debugging

Ask for a concrete failing input, the first wrong statement and the reason for each of the three repairs. Give the maximum-6 change and ask for predictions at requests 5, 6 and 7 with enough availability, plus an exact-fit and a both-invalid case. Ask why reaching every branch or passing a middle value does not establish endpoint correctness. If reasoning is weak, recover with one input, one rule and a two-column expected/actual table. Record assistance and revisit a fresh range after a delay. Test results alone do not establish understanding; the supplied checker infrastructure is not student-assessed code.

| Concept | Introduction | Independent evidence | Review |
|---|---|---|---|
| Expected results from requirements | Steps 1-2 | Write booking cases before running | Fresh accepted range |
| Boundaries versus branch coverage | Steps 2, 4 and 6 | Explain why four passing reading cases miss 10 | Test both endpoints, not only the middle |
| Isolated failures and priority | Step 3 | Invalid request with valid availability, then both invalid | Preserve priority after a rule change |
| Reproduce, trace, repair and regression | Steps 4-8 | Repair three booking defects and record counterexamples | Explain the first wrong statement |
| Build identity and useful help requests | Step 7 | Verify saved file, successful compile and matching class | Diagnose stale output |
| Transfer and debugging evidence | Steps 9-10 | Maximum-6 predictions and recorded retests | Independent changed requirement after a delay |

ReadingBoundaryBug and practice/WorkshopBooking are deliberately faulty and labelled accordingly. CheckWorkshopBooking supplies twelve cases for the original maximum of 4, comparing prompts, result lines and final continuation. Students record their own failure before using it and need not reproduce its infrastructure. DebuggingNotes.md is included in the Java pack. A passing test set is evidence for those cases, not proof of all inputs or independent understanding. Debugging completion, assistance and reviews share the backup with six earlier lessons.

## Unit 10: first independent checkpoint

Use the record and source files to judge reading, writing and debugging separately. Ask the learner to explain a stored result after a later assignment, validation before division, and the first true condition in the access chain. Observe a fresh limit change and boundary tests. If any dimension needs help, prescribe focused recovery and another fresh attempt. Treat completion and a passing output checker as evidence of activity, not independent readiness. Retention requires a changed task after a delay. The supplied checker internals are not assessed.

Tasks: trace KitTrace before running, write PracticePlanner from a requirement, and diagnose AccessDecision using a counterexample. Save original evidence in practice/CheckpointRecord.md before revealing references. The checker tests twelve original planner cases; the fresh maximum-8 rule needs changed expectations. Assess reading, writing and debugging separately as Not yet, With support, Independent or Retained. Completion can include supported work and a recovery plan; it is not the full Block 1 gate. Browser backups store completion/help/reviews, not source files or written evidence. Units 11-16 extend this checkpoint with loop forms, debugger use and basic methods; the full block gate remains planned.

## Unit 11: repetition with while

Ask the learner to trace CountRounds at limits 0 and 3 and explain why the test count differs from body visits. In PracticeMinutes, ask why a skipped record still advances and why the total is initialised outside the loop. Ask for a changed maximum and distinct fresh input values. Use zero, one, many, endpoints and skipped records as evidence. Recover with one counter and a paper trace if the learner cannot explain termination. Output checks and self-reported completion do not establish understanding. The process-based checker and its timeout are supplied infrastructure; exception handling, for/do-while, break and continue remain later material.

| Concept | Introduction | Independent evidence | Revisit |
|---|---|---|---|
| Setup, test, body, update and exit | Steps 1-3 | Trace zero, one and several visits | Count tests including final false |
| Progress and stale booleans | Step 4 | Explain a missing update | Repair a fresh loop |
| Counter, accumulator and scope | Steps 5-6 | Accumulate distinct input values | Explain reset and read placement |
| Decisions inside repetition | Steps 7-8 | Skip contributions while advancing | Mixed and all-skipped records |
| Boundary tests and transfer | Steps 9-10 | New maximum 7 and a countdown trace | Delayed changed input task |

CheckPracticeMinutes tests twelve original cases using separate Java processes and a ten-second limit per case. Output is bounded; the parent kills a stalled process. This is feedback infrastructure, not learner-assessed code. ReadingLog expects valid daily page values; PracticeMinutes validates parsed minute values and skips invalid contributions without retry. Malformed text and early EOF remain outside the input contract. Unit 12 on counted for loops is available.

## Unit 12: counted loops with for

Ask for a paper trace at limits 0 and 3, including setup and the last false test. Ask why the header counter is unavailable afterwards but the outside total survives. In SavingsPlan, check a for loop is actually used, ask for a fresh amount and maximum, and inspect the weekly rows, not only the final total. Recover with the equivalent small while loop if execution order is unclear. Output checks and self-reported completion are practice evidence; independent readiness needs an explanation and a fresh task. The supplied checker internals, nested loops, shorthand updates and exception handling are not assessed here.

| Concept | Introduction | Independent evidence | Revisit |
|---|---|---|---|
| Header and execution order | Steps 1-3 | Trace setup, test, body, update and exit | Zero and one visits |
| Bounds and scope | Steps 4-5 | Explain week labels and outside total | Fresh start and endpoint |
| Direction and step size | Step 6 | Trace countdown and steps of two | Odd-number review |
| Translation and counted schedule | Steps 7-8 | Preserve input behaviour and build SavingsPlan | Explain every output |
| Regression and transfer | Steps 9-10 | Changed maximum 7 and new deposit | Delayed fresh task |

CheckSavingsPlan tests twelve original cases, including invalid-input priority and zero weeks with an invalid deposit. Each case has a separate process and a ten-second timeout. Matching output does not establish that the learner used for or understands it; inspect source and request a fresh change. Unit 13, Input loops and stopping rules, is available within Block 1.

## Unit 13: input loops and stopping rules

Ask the learner to distinguish lines read, attempts and accepted records. Trace an immediate sentinel, zero data and mixed rejected/accepted inputs. Ask why both decision paths must refresh input and why a correct sentinel loop still relies on the user eventually sending its stop value. Compare valid-first while and do/while retries. For PracticeLog, inspect the while condition, request a new sentinel and input sequence, and ask for a prediction before execution. Recover with one stored input and one condition on paper when the roles are confused. Self-reported completion and checker output do not establish independent understanding. Malformed-text handling, EOF recovery, nested loops and break/continue are not assessed here.

| Concept | Introduction | Independent evidence | Revisit |
|---|---|---|---|
| Count, sentinel and acceptance rules | Steps 1-3 | Exclude the stop line; count zero data | Immediate stop and short lists |
| Refreshing input on continuing paths | Step 4 | Rejected then accepted data | Explain missing-read failures |
| Numeric retries and do/while | Steps 5-6 | Valid-first and repeated-invalid targets | Body-before-test trace |
| Sentinel plus data validation | Steps 7-8 | PracticeLog count and total | Mixed valid and invalid input |
| Testing and changed sentinel | Steps 9-10 | Change to -9, rejecting -1 | Delayed fresh input task |

CheckPracticeLog supplies twelve cases in separate Java processes with ten-second timeouts. Required inputs are int text, at most 100 accepted entries and an eventual sentinel. Malformed text, early EOF, enforcement of the cap and checker internals are not assessed. The numeric range retry happens after parsing. Unit 14 on nested loops and loop control is available within Block 1.

## Unit 14: nested loops and loop control

Ask the learner to trace two rows aloud, pausing at every inner setup and final false test. Contrast zero rows with zero seats, a per-row count with a whole total, and inner break with inner continue. Inspect the independent task's loop structure as well as its output. Request an unfamiliar seating rule and a prediction before editing. If nesting is confused, return to two paper row lists and one inner trace; if control is confused, point to the exact next executed statement. Ask why a while continue can skip its progress update. The supplied checker does not certify independent understanding. Arrays, labeled control, switch, custom methods, malformed-input recovery and checker internals are not assessed here.

| Concept | Introduction | Independent evidence | Revisit |
|---|---|---|---|
| Inner and outer progress | Steps 1-3 | Trace two rows and zero dimensions | Predict setup and test counts |
| Counter scope | Step 4 | Reset row count; preserve total | Change dimensions |
| Unlabeled continue and break | Steps 5-7 | Identify exact next statement | Diagnose a skipped while update |
| Workshop seating plan | Step 8 | Skip a seat and limit assignments per row | Explain two rows |
| Changed requirements | Steps 9-10 | Also reserve the final seat | Delayed unfamiliar plan |

CheckWorkshopSeats supplies twelve cases in separate processes with ten-second limits. Input parsing assumes four complete int lines; accepted dimensions keep the total at most 12. Output tests do not establish the use or understanding of nested for, break or continue. Unit 15 on debugging loops with breakpoints is available within Block 1.

## Unit 15: debugging loops with breakpoints

Request the learner's DebuggerRecord, original prediction and source, real breakpoint observations, minimal repair and changed tests. Ask whether the indicated line has executed and what Next or Continue will do. Inspect their running class and -g compilation if locals are missing. For WeekTotals ask why the whole total can be correct while a weekly subtotal is wrong, and require a second-week observation. Recover by tracing one assignment on paper, then one real debugger step. A simulated trace, checker match or completion tick does not establish debugger skill. IDE-specific menus, remote debugging, input forwarding, threads, custom methods and checker internals are not assessed here.

| Concept | Introduction | Independent evidence | Revisit |
|---|---|---|---|
| Requirement and reproduction | Step 1 | Expected and actual outputs | Smallest failing configuration |
| Real jdb pause and locals | Steps 2-4 | -g compile, breakpoint and inspected locals | Predict before Next |
| Next, Continue and inspection | Step 5 | Explain what ran between pauses | Same line, different loop visit |
| Repair and program identity | Steps 6-7 | New compiled run and fresh tests | Missing locals and moved lines |
| Independent WeekTotals repair | Steps 8-10 | DebuggerRecord plus changed preparation rule | Delayed investigation |

CheckWeekTotals checks only the original 2 / 3 / 5 configuration, with a ten-second process limit. Students must also test changed constants and show real debugger evidence. The browser model replays states checked with JDK 21 jdb; it does not execute Java. Unit 16 on simple methods and parameters is available in Block 1.

## Unit 16: simple methods and parameters

Inspect main's actual calls and each helper's body, not only console output. Ask the learner to match arguments by position, trace main and helper locals separately, predict before running and distinguish returning from printing. Request zero seats, two invalid inputs and a new fee rule. Direct helper tests support behavior but cannot prove main uses them. Recover with one no-argument call, then one int parameter, then one returned int. Objects, fields, reference mutation, overloading, recursion, variable arguments, malformed-input recovery and checker infrastructure are not assessed in this unit. Preserve the written MethodsRecord and Java source separately from browser backups.

| Concept | Introduction | Independent evidence | Revisit |
|---|---|---|---|
| Declaration, call and return point | Steps 1-2 | Explain two visits to one helper | Remove a call |
| Arguments, typed parameters and scope | Steps 3-5 | Trace separate caller/helper values | Fresh argument expressions |
| int/boolean returns versus void output | Steps 6-7 | Use each helper in main | Test return without printing |
| Independent WorkshopCost | Steps 8-9 | MethodsRecord, helper and console checks | New fee rule |
| Retrieval and transfer | Step 10 | Unseen call trace and changed task | +1/+7/+30 days |

CheckWorkshopCost tests helpers directly and twelve original console cases with ten-second process limits. Teachers also inspect actual calls and explanations. Numeric input expects complete int text; malformed-input recovery is later material. Unit 17 on an integrated console program is available. See BLOCK1_STATUS.md for the remaining specification reconciliation.

## Unit 17: build a console program with methods

Review the learner's pseudocode, milestone evidence, source, input transcripts and ConsoleProjectRecord. Inspect all four helper calls and the shared next-choice read. Ask for zero quantity, a rejected entry followed by valid data, repeated summaries and two nonzero sales. Have the learner predict before running and perform an unseen rate or fee change with the reference closed. A checker pass can be achieved by bypassing helpers, so require source inspection and explanation. For debugging, require a real pause and before/after locals showing the first divergent assignment, a fresh repair and regression tests. Recover the specific gap: one state trace, one input path or one helper call. Arrays, object/reference parameters, fields, persistence, switch, exceptions for malformed-input recovery and checker infrastructure are not assessed here. This is an integrated lesson, not the full Block 1 gate.

| Concept | Introduction | Independent evidence | Review |
|---|---|---|---|
| Requirements and pseudocode | Steps 1-2 | Planned input and output paths | Unseen action sequence |
| Persistent and temporary state | Step 3 | Zero, rejection and repeated summaries | Two accepted contributions |
| Method responsibilities and milestones | Steps 4-7 | Real calls and saved increments | New rate |
| Independent WorkshopSales | Step 8 | ConsoleProjectRecord and twelve-case checker | New fee |
| Debugging and transfer | Steps 9-10 | Real before/after locals and fresh repair | +1/+7/+30 days |

CheckWorkshopSales tests twelve complete transcripts in separate processes with ten-second limits. DebugWorkshopSales supplies a reproducible two-sale input to real jdb without requiring console forwarding. Input expects int text, an eventual choice 0 and at most 100 accepted transactions. The four helpers and their actual calls also need teacher inspection. Unit 18 on local Git is delivered; remote sharing and the full block gate remain ahead.

## Unit 18: save meaningful versions with Git

Inspect the learner's actual practice repository, not just a screenshot or browser checklist. Verify its root, the four authored tracked files, ignored class output, three meaningful commits, exact source snapshots and corresponding GitRecord predictions/results. Ask for a fresh greeting and an edit made after staging; require both diffs and a prediction of the selected snapshot before committing. Compare the actual commit with that prediction and require recompilation. Commit messages, clean status and a checker pass alone cannot establish understanding. Recover one gap at a time: locating the root, saving versus staging, selected contents or old compiled output. The interactive model is a simulation with an existing baseline; initialization and first-commit work must be done in real Git. Remote sharing and history repair remain later practice. Block 1 is still open. Ask for a mistaken selection to be corrected while preserving the saved source and another staged file. Check recovery commands are used on the named file with their stated preconditions. Observe this separately from the three-commit independent task; extra recovery commits do not invalidate that task's original evidence.

| Concept | Introduction | Independent evidence | Review |
|---|---|---|---|
| Repository, root and local identity | Steps 1-3 | Real root check and practice folder | Fresh folder |
| Save, stage and commit | Steps 4-5 | Inspected diffs and tested versions | Edit after add |
| History and source snapshots | Step 6 | HEAD and preceding source versions | New requirement |
| Staging snapshot model | Step 7 | Prediction compared with real Git | Restage |
| Independent workflow and ignore rules | Steps 8-9 | Three commits and GitRecord.md | Unseen edit |
| Retrieval | Step 10 | Fresh workflow and explanation | +1/+7/+30 days |

The supplied version-control starter includes .gitignore and no .git history. Software verification uses dedicated QA repositories and does not establish student competency. Unit 22 now supplies remote account/repository and push/pull practice; actual observed learner evidence remains required.

## Unit 19: readable updates and menu choices

Inspect actual helper calls, standalone ++, compound update, ternary and both switch forms. Request a fresh starting count, menu sequence and independent price change with references closed. A helper/output checker cannot establish syntax choice or ownership. Read ChoicesRecord for predictions, first divergence, minimal repair, regression and help. Recover one explicit assignment or if/else before adding shorthand. Real Git milestones apply Unit 18. Arrays, pattern matching, fields, malformed-input recovery and checker infrastructure are not assessed.

| Concept | Introduction | Evidence | Review |
|---|---|---|---|
| Names, constants, comments | Step 1 | Contract/reason comment and meaningful locals | Explain a changed rule |
| Compound updates and prefix/postfix | Steps 2-3 | UpdateTrace and TicketMenu | Fresh starting value |
| Ternary and grouping | Step 4 | ticketLabel and selected-branch reasoning | Guarded value |
| Classic/arrow switch and yield | Steps 5-7 | SwitchPaths, helpers and actual menu calls | Fresh selector |
| Menu integration and transfer | Steps 8-10 | ChoicesRecord, twelve sequences and changed prices | +1/+7/+30 days |

Unit 20 primitive/literal details and output reference is delivered. The language and algorithm prerequisite decisions are recorded in BLOCK1_LANGUAGE_AUDIT.md. Block 1 is not closed.

## Unit 20: primitive details and output reference

Inspect the actual helpers and types, early long multiplication, finite range check, flag masks and format arguments. Ask for an unfamiliar large count, input layout, Unicode/null explanation and fresh bound. Evaluate type choice, value tracing, output and bits separately. A checker pass, a browser model or completion tick does not establish independent ownership. Recover one operand trace, code-unit distinction, line remainder or format code at a time. Record substantial help and observe delayed fresh work. Full arrays/objects, exception recovery, persistence and checker infrastructure are not assessed here.

| Concept | Introduction | Evidence | Review |
|---|---|---|---|
| All primitives and literal forms | Steps 1-2 | Appropriate range/type choices and PrimitiveValues | Fresh count and literal |
| Promotion, overflow and precision | Steps 3-4 | WideTotals and actual totalUnits helper | Early versus late cast |
| UTF-16, String/null, escapes/text blocks | Steps 5/7 | TextCard predictions and exact output | New code-unit/text example |
| Formatting and line/token input | Steps 6/8 | TokenLineTrap/Fixed and actual StockReport reads/printf | Fresh input layout and format |
| Bitwise operations and flags | Step 9 | BitwiseFlags, model and hasFlag | New mask combination |
| Independent integration | Steps 10-12 | PrimitiveOutputRecord, original checker and changed bounds | +1/+7/+30 days |

Algorithm/pseudocode practice and operation-count comparisons are delivered in Unit 21. Remote sharing and full gate/retry materials are delivered in Units 22-23. Observed learner and pilot/workload evidence remain required; Block 1 remains open.

## Unit 21: algorithm design and bounded practice

Assess planning, state reasoning, implementation and operation counts separately. Inspect real candidate updates, loop progress, zero cases, prime square equality, safe factorial types, GCD update order, first-match labelled exit and pattern bounds. Ask for fresh negative extremes, overlap, square composite, digits containing zero, a changed type and a triangular trace. The checker, model and completion tick do not establish ownership. Record substantial help and observe delayed fresh work; recover a specific state, range, bound or exit gap before an equivalent retry. Arrays/string reversal, duplicate detection, formal complexity and checker internals are not assessed here.

| Concept | Introduction | Independent evidence | Review |
|---|---|---|---|
| Contract, pseudocode, state, progress | Steps 1-3 | AlgorithmsRecord and all task plans | Fresh bounded input |
| Sum/count/average/extremes/swap | Steps 2-3 | Stream transcript, extreme helpers and changed swap | Negative/equal candidates |
| FizzBuzz, digits, factorial | Steps 4-6 | Event labels, digit helpers, product and 13! variation | Overlap/zero/range |
| Primes, GCD and patterns | Steps 7-9 | Square composites, pair traces and numeric stairs | Fresh values and widths |
| Labelled exits | Step 10 | firstPair source, first-match and reachable-statement trace | Switch/inner/outer distinction |
| Work counts | Steps 11-12 | Real counts, model and actual bodyVisits loops | Zero/doubled/triangular bounds |
| Independent practice/transfer | Steps 13-14 | Twelve bounded groups, written explanation, Git and changed rules | +1/+7/+30 days |

Remote Git sharing is delivered in Unit 22. The full block gate/retry materials are delivered in Unit 23. Observed learner and pilot/workload evidence remain required; Block 1 remains open.

# Block 1 language and prerequisite reconciliation

Reviewed 14 November 2026 against Stage 1 Block Specifications (4 November 2026,
pages 4-8), the approved corrections in IMPLEMENTATION_PLAN.md, Units 01-22 and
the previous chat's incomplete Unit 18 verification. This is a teaching-location
audit; planned locations are not completed coverage or a claim of learner mastery.

Required means the block must teach and assess the topic at the specification's
stated level. Master requires independent use and explanation; Apply permits
documentation; Understand requires an accurate explanation. First-look and preview
wording limits depth, not whether the topic is delivered. Supporting material is
scaffolding, not a reason to lower a required topic. Extensions supplement the
required route. Planned locations are unfinished work, never completed coverage.
The earlier audit lowered several Master groups; this quality review restores
their required scope. Dependency changes from the approved review remain explicit
(basic methods before method tasks, arrays before array algorithms, formal
complexity in Block 2). No hour totals have changed.

| Original inventory | Revised status | Teaching and evidence location |
|---|---|---|
| Declaration, assignment, identifiers, meaningful names | Required | Units 03/05; independent reading summary and changed trace |
| int, double, boolean, String, widening/narrowing, overflow, floating imprecision | Required | Units 04/05/07; casts before division, overflow/precision predictions |
| byte, short, long, float, char; all eight primitive ranges; literal suffixes/underscores; Unicode beginnings | Required (Master: appropriate types, literal forms and hazards) | Unit 20 steps 1-5 and PrimitiveValues/WideTotals; choose a type from a stated range, distinguish a char code unit from a String |
| Reference types and null as placeholder only | Required introductory recognition | Unit 20 step 5 and TextCard; full reference behaviour in Block 2, objects in Block 3 |
| final constants and comment habits (line/block/Javadoc) | Required naming/constants; comments at Apply | Unit 19 step 1, runnable examples and ChoicesRecord; fuller API documentation in Block 2 |
| Arithmetic, remainder, comparisons, AND/OR/NOT, short circuit, precedence | Required | Units 04/07; Unit 19 step 4 makes grouping and associativity explicit |
| Compound assignment, standalone ++/--; prefix/postfix reading | Required reading and ordinary updates | Unit 19 steps 2-3 and UpdateTrace; independent TicketMenu and fresh trace |
| Chained mutation expressions and compound narrowing details | Required conversion-hazard recognition; constructing tricky chains is extension | Unit 19 steps 2-4 warning and explicit temporary-variable alternative; Unit 20 step 3 traces byte narrowing |
| Ternary selection | Required basic use and explanation | Unit 19 step 4 and ticketLabel; independently explain the selected branch |
| Bitwise &, \|, ^, ~, shifts | Required first look with simple integer examples | Unit 20 step 9, BitwiseFlags, the bounded model and StockReport masks; deeper bit manipulation is extension |
| print/println, Scanner, nextInt/nextLine trap, resource awareness | Required at Apply; resources at awareness level | Units 02/06 explain output/input and use nextLine consistently; Unit 20 step 8 demonstrates the token/line trap, runnable repair and resource ownership |
| printf/specifiers, escapes, text blocks | Required at Apply | Unit 20 steps 6-7/10-12, stable formatting with Locale.ROOT, TextCard and independent StockReport |
| if/else chains, scope, String.equals | Required | Units 07-09 with independent parcel and booking tasks |
| Nested decisions, flattening, dangling else | Required reading | Unit 19 steps 1/5; braces and early validation already practised in Units 08/16/17 |
| Classic switch/fall-through, arrow statements, switch expressions/yield | Required basic use and reading | Unit 19 steps 5-9, SwitchPaths, ReadingActions, TicketMenu; no preview pattern syntax |
| while/do-while/for, scope, nested loops, break/continue and loop boundaries | Required | Units 11-14; source inspection, independent tests and fresh changes |
| Enhanced for over arrays | Required preview after arrays; independent use in Block 2 | Explicitly deferred until arrays in Block 2; no array task in the Block 1 gate |
| Labelled break | Required basic use and exit-path explanation | Unit 21 step 10, PairSearch/BreakTargets and independent firstPair; write and trace the labelled exit, and distinguish switch/inner/outer exits |
| Runtime, main anatomy, PATH/JAVA_HOME, IDE and debugger identity | Required | Units 01/02/09/15/17 plus Unit 23 steps 2-3: actual paths, every main token, JDK/JRE/JVM, bytecode, IntelliJ source/SDK/run and real pauses; fresh observed explanation |
| Local Git, meaningful history and ignore rules | Required at Apply, observed practice | Unit 18 and every later evidence record; independent repository inspection |
| GitHub account/repository, remote, push/pull | Required at Apply, observed sharing | Unit 22 steps 1-12: local rehearsal plus actual hosted account/repository, authenticated push/clone/pull, two-way tests and observed evidence; no account is required to read the course |

## Computational thinking and algorithm task prerequisite audit

| Specification task | Safe placement and limits |
|---|---|
| Inputs/process/outputs, sequence/selection/repetition, truth tables, hand tracing | Already Units 03-17; Unit 17 explicitly plans pseudocode and milestones |
| Sum, average, count matching | Units 03-17 and Unit 21 steps 1-3, ScanSummary and independent sumThrough; fresh transcripts, extremes and swap traces |
| Maximum/minimum, swap, FizzBuzz, digits, small factorial/primes/GCD, simple patterns | Unit 21 steps 3-10 teach worked examples before independent AlgorithmTasks; Unit 23 step 4 adds zero-guarded subtraction GCD before comparison to modulo. Contracts, bounded int limits, overflow variation and labelled exits are explicit |
| Reverse a sequence, naive duplicate detection | Block 2 after arrays/strings; not an untaught Block 1 assessment |
| Body visits, final false test, sequential versus nested work when n doubles | Units 11-14 and Unit 21 steps 11-12, SequentialWork/NestedWork, model and bodyVisits; fixed/triangular/early-exit limits distinguished without formal notation |
| Formal complexity and notation | Block 2, attached to algorithms and indexed data |
| Supplied main harness/assertion helper | Infrastructure is explained and supplied; students write methods only after Unit 16; JUnit waits for Block 3 |

## Next delivery order

Unit 19 delivers the first syntax gap: readable updates and menu choices, with
real examples, an independent bounded checker, notes, reviews and evidence.
Unit 20 now delivers primitive/literal details and output reference, with runnable
examples, independent StockReport, type/format evidence, a fresh bound and reviews.
Unit 21 now delivers algorithm/pseudocode practice, labelled exits and operation-count
comparisons with twelve worked sources, independent bounded methods and evidence.
Unit 22 now delivers remote Git sharing, separate local rehearsal, hosted setup,
reference-state model, two-way builds and supported recovery. Unit 23 delivers the full observed block gate with
equivalent retry, targeted recovery and the 126-item six-form reasoning bank.
The gate must assess taught required skills only; delayed fresh work supplies
retention evidence. Unit 10 remains an interim checkpoint.

Beginner pilot, measured workload, teacher time and the revised programme-hour
reconciliation still need real evidence. Topic decisions and software tests cannot
supply that evidence.


## Unit 23 prerequisite and assessment audit

Supported runtime/main/PATH/JAVA_HOME, IntelliJ setup/run/debug and subtraction-GCD
bridges precede unsupported assessment. A complete console class/main is written
from English; only label/checker infrastructure is supplied. The A/B traces each
contain twenty source lines and demand every reached body/test/update/jump. Each
repair preserves three separate compile SOURCE causes before its logic failure.
Reasoning items span all six blueprint forms across twenty-one taught groups;
BLOCK1_REASONING_BANK.md carries the coverage, prerequisites, keys and variations.

Retain original Master/Apply/Understand levels. Independent means fresh unsupported
work and explanation; Apply may use permitted documentation. Key exposure or help
requires an unseen reassessment for Master dimensions. Sequence reversal/duplicate
detection and enhanced-for remain after arrays/strings in Block 2; formal complexity
remains in Block 2. Runtime scaffolding is not assessed as learner-authored arrays,
reflection, streams or process infrastructure.

## Thinking-first and pilot follow-up, 15 November 2026

The original opening English/pseudocode requirement now has an explicit entry at #setup/thinking-first before Java tooling. Sequence/state, input/process/output, boolean choices and repeated fresh reads are taught and hand-traced without Java syntax. Independent changed tasks precede closed comparison keys. BLOCK1_CONCEPT_LEDGER.md maps 26 groups and all 21 bank topics to actual delivered introduction, guided practice, independent assessment and review. Original mastery levels and Block 2 deferrals remain unchanged.

BLOCK1_PILOT.md supplies real-observation protocols, beginner barrier records, delayed work and separate learner/teacher time. BLOCK1_HOUR_RECONCILIATION.md distinguishes the original 60/42.5/15/0/2.5 allocation from the website's provisional 50/30/15/10/15 categories. Equal 120-hour totals do not establish measured workload or close Block 1. No learner evidence has been manufactured.



## Unit 01: how Java runs

Ask the learner to narrate save-compile-run while doing it, list the folder before and after javac, and explain why java MachineTour.class fails. Ask them to show where.exe javac or which javac and explain PATH versus JAVA_HOME with their own values. Watch DayOnePlan being typed from an empty file. Note any wrapper token they need help with and recheck it after a delay. For error reading, remove the main brace and ask which of the four messages to act on and why. Installation failures are setup time, not learner failure; record them separately. Recover by re-tracing one command at a time with the folder listing visible.

## Unit 02: IntelliJ, compiler errors and the debugger

Ask the learner to show Project Structure (SDK 21), the src and out folders and the run configuration's class and JDK. Ask why the toolbar Run can show stale output. During the error drill, check they act on the first Build message and can say what an Alt+Enter fix would change. At a breakpoint, ask what the highlighted line means and for a prediction before each Step Over; a learner who reads the value after the line has run is the commonest misconception. IDE installation and licence screens are setup time; record them separately. Recover by returning to the command line in Unit 01 and comparing one step at a time.

## Block 1 build room

Four weekly programs, each placed after the unit that completes its prerequisites: UnitConverter (after 08), GradeCalculator (after 09), GuessingGame (after 13, with supplied SecretNumber) and TimesTable (after 14); the menu tool is Unit 17. Each has a starter, reference, 12-13 case checker and a BuildsRecord.md section. Ask for predicted test outputs written before running, a commit per build, and an explanation of one design choice; a checker pass alone is not evidence of understanding.

## Block 1 drill room

301 micro-drills (predict the output, count the work, find the off-by-one), filed under the unit that teaches their syntax. Answers are generated by running each fragment on JDK 21 with scripts/drills.py. Use a few daily; ask for the first line where a learner's trace and the real output differ.

## Unit 22: Git remote sharing

Inspect actual roots, origins, branches/upstreams, tracked source, ignored class files and saved history in both clones. Observe account/repository owner/visibility and authorised hosted access without capturing credentials. Compare the actual server main ID/page source with local and receiving IDs; require builds of received source and a return README commit. Ask which ref changes after fetch and how clean status can be stale. Give an unseen message and observe the round trip with references closed. Review one refusal and preservation of both histories; explicit nonoverlapping merge/conflict abort is supported recovery, separate from the original milestones. Record assistance, targeted repair, delayed fresh work, active time and teacher demand. Local-path tests/model/checklists cannot establish hosted setup, independent ownership or retention. Full gate/retry and learner pilot/workload evidence still follow; Block 1 remains open.

Four parts: local rehearsal (1-3), hosted setup/clone (4-5), sharing/reference model (6-8), recovery/independent work/retrieval (9-12). Inspect the actual account/repository, received source, two-way commits and test evidence. Local-path QA does not establish hosted access or learner mastery. Full gate/retry materials are delivered in Unit 23. Observed learner gate/retry, delayed transfer, beginner pilot and measured workload remain required.

## Unit 23: full observed gate and recovery

Hold original mastery scope and Apply permissions. Observe full command-line writing, exact pre-run twenty-line trace, all three SOURCE compile faults plus a logic repair, property-based primitive/loop/algorithm explanations and actual meaningful hosted Git round trip. Observe IDE/JDK/source/run/debugger identity after preparation. Preserve original and fresh retry artifacts and record assistance/answer exposure. A total score cannot average away an essential dimension; unsupported exact tracing is mandatory before Block 2. Use a targeted corrective exercise and a fresh equivalent task, then recheck affected integration. The six-form 126-item bank supports breadth, with named prerequisites/variations; sample unseen items and require deciding properties. Use actual learner evidence for retention and pilot/workload; author QA does not establish mastery or invent study time. Arrays/string algorithms and formal complexity retain Block 2 prerequisites. The learner PDF omits reference keys; the separate teacher guide contains them. Block 1 remains open until observed gate/retry, hosted/IDE, delayed transfer and pilot/hour evidence exist. Assessor notes moved from the learner steps: record Not yet / With support / Independent (observed) / Retained (fresh delayed) per dimension; Apply-level dimensions may use recorded documentation, Master dimensions need unsupported use; prior answer exposure needs a changed task; an essential dimension cannot be averaged away and an exact hand trace is mandatory before Block 2. Hosted Git evidence needs actual account and remote inspection, not screenshots or a local bare-remote rehearsal. The 2.5-hour first-attempt budget excludes preparation, recovery and setup, which should be logged separately; pilot workload evidence needs representative beginners and measured learner and teacher time.

The 126-item six-form bank covers twenty-one taught topic groups with prerequisites, keys and fresh variations. Learner PDF omits answers; separate assessor guide holds reference/key evidence. Full gate materials are delivered; actual observed learner, hosted/IDE, delayed transfer and pilot/workload evidence remain required.

## Block 1 thinking-first entry and pilot

Units 01-23 materials and the full gate are delivered. Start with English planning/tracing at #setup/thinking-first before installation. BLOCK1_CONCEPT_LEDGER.md maps 26 groups and all 21 bank topics to delivered introduction, guided practice, independent task and review. The readiness/pilot guide provides observer forms and actual-time collection; no learner results have been collected.

Original Block 1 budget: teaching 60, DSA 42.5, questions 15, graded projects 0, assessment 2.5 hours = 120. The website now shows these same specification categories for all four blocks; the earlier provisional 50/30/15/10/15 grouping was retired on 16 November 2026. Planned hours are still not measured workload. Ungraded console exercises are practice. Use scripts/analyze_block1_pilot.py on actual records, keep incomplete/withdrawn learners visible and report teacher time separately. Human gate/retention and pilot/hour decisions remain pending.

First pilot round: pilot/BLOCK1_FIRST_ROUND.md follows the shared first-ten-unit route. Freeze the actual offline pack with scripts/freeze_block1_pilot.py; its manifest fingerprint identifies the delivered content independently of the displayed edition. Retained observations require an earlier independent skill/date/artifact, a declared delay and different fresh work. Analyser reports preserve help, assessor and artifact fields; future outcomes remain pending. No learner observations have been collected.