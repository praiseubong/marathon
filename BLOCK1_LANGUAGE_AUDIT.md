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

