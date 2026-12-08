# Block 1 readiness, pilot and evidence guide

Protocol ready; learner evidence not collected

Basis: Stage 1 Block Specifications, pages 4-8; IMPLEMENTATION_PLAN.md phases 1 and 4; delivered Units 01-23.

## Run a beginner pilot

This guide prepares real observations; it contains no learner results and cannot certify Block 1 completion. Start with the approved first ten-unit slice, then extend to Units 11-23 after repairing the barriers found there. A small group of representative beginners, ideally five to ten if available, is a practical target rather than proof of representativeness.

Include people with no programming, command-line or IDE experience. Record relevant computer/file familiarity, device/OS, installation obstacles and prior answer exposure using learner IDs. Record who starts, stops, needs help or misses a delayed observation; do not remove those learners from the report to improve the averages.

Freeze the course revision and scope before each round. Use the same taught prerequisites and equivalent fresh tasks, record where explanations became unclear, and preserve original attempts. Instructor interventions are useful but must be recorded. Separate author software QA from learner observations.

Before installation, work through the next three thinking pages in English. Pseudocode is a precise plan for a person; it has no required Java spelling. Define every input, state change, decision, repetition and stopping rule before translating into Java.

Observation fields:

- Pilot ID / course revision / dates: ____________________
- Learner IDs / relevant prior experience / scope: ____________________
- Observer / task forms / help policy: ____________________
- Started / withdrew / completed scope / delayed observation missing: ____________________

## Before Java: inputs, steps and state

A requirement states what must be true, not just a story. Name inputs, processing and outputs. A sequence performs one step after another. A variable-table row records the values after that step. A stored result does not change automatically when an input changes; only another calculation changes it.

Plan: read total pages and pages done; calculate pages left; accept another amount done; update pages done; calculate pages left again; report. For total 12, done 4 and another 3, the table below includes the temporarily stale stored result. Do not omit that row.

Independent task: total 18, done 5, then another 4. Write the English plan, the table after every update, and the two pages-left values before consulting the comparison key. Explain which step makes the second result change.

```text
READ total, done
SET left TO total minus done
REPORT left
READ another
SET done TO done plus another
SET left TO total minus done
REPORT left
```

| Step just finished | total | done | left | Output |
| --- | --- | --- | --- | --- |
| Read initial inputs | 12 | 4 | not calculated |  |
| Calculate left | 12 | 4 | 8 |  |
| Report left | 12 | 4 | 8 | 8 |
| Update done by 3 | 12 | 7 | 8 (old result) |  |
| Recalculate left | 12 | 7 | 5 |  |
| Report left | 12 | 7 | 5 | 5 |

Observation fields:

- My fresh plan and input/processing/output: ____________________
- My variable table before running or seeing a key: ____________________
- The deciding state change / help used: ____________________

## Before Java: choose a path

A selection chooses a path from a condition. AND requires both statements to be true. OR requires at least one. NOT reverses a truth value. First evaluate the individual statements, then combine them; do not guess the final message from one input.

Worked requirement: a readiness message requires at least ten pages and a completed note. For nine pages with a completed note, the page condition is false, the note condition true and their AND false. Follow the ELSE path. OR would accept that case and would change the requirement.

Independent task: a count is inside the inclusive range 5 to 12 only when it meets both limits. Write an English IF/ELSE plan and a condition table for 4, 5, 12 and 13. Show lower test, upper test and AND for each. Explain an outside-range rule using OR and explain NOT inside.

```text
IF pages is at least 10 AND note is complete
    REPORT Ready
ELSE
    REPORT Continue
```

| A | B | A AND B | A OR B | NOT A |
| --- | --- | --- | --- | --- |
| false | false | false | false | true |
| false | true | false | true | true |
| true | false | false | true | false |
| true | true | true | true | false |

Observation fields:

- My IF/ELSE plan and four boundary rows: ____________________
- Why AND / OR / NOT fit these meanings: ____________________
- Misread phrase / comparison-key exposure: ____________________

## Before Java: repeat and stop

A repetition performs a body again while its condition permits it. State what changes and why the repetition eventually stops. Read a fresh value on each attempt. Test a stopping signal before counting or adding it; zero can be a real data value.

Worked stream: 4, 0, 7, END. Start count and total at zero. The three accepted values give count/total rows 1/4, 2/4 and 3/11. END stops the loop and changes neither value. The condition is checked four times but the body accepts only three values. The final false test is part of the trace.

Independent stream: 2, 0, 5, END, 99. Trace each reached read, condition, count and total. Explain whether 99 is read. Then trace END as the very first input. Compare this stopping-signal task with processing an exactly known number of records.

```text
SET count TO 0; SET total TO 0
READ value
WHILE value is not END
    SET count TO count plus 1
    SET total TO total plus value
    READ a fresh value
REPORT count, total
```

| Step just finished | value | Test: value is not END? | count | total |
| --- | --- | --- | --- | --- |
| Start | (none yet) |  | 0 | 0 |
| Read | 4 | true, so do the body | 0 | 0 |
| Body | 4 |  | 1 | 4 |
| Read | 0 | true, so do the body | 1 | 4 |
| Body | 0 |  | 2 | 4 |
| Read | 7 | true, so do the body | 2 | 4 |
| Body | 7 |  | 3 | 11 |
| Read | END | false, so stop | 3 | 11 |
| Report | END |  | 3 | 11 |

Observation fields:

- My reads / tests / state / output table: ____________________
- Progress and stopping explanation: ____________________
- Zero-data case / fresh unseen change / support: ____________________

## Observe a fixed course slice

Round one follows thinking preparation and Units 01-10: installation, command-line running, values and types, input, boolean logic, selection, boundary debugging and the interim checkpoint. It tests beginner usability rather than the whole Block 1 gate. Round two extends the same evidence practice through loops, methods, console integration, Git, primitive details, algorithms, hosted sharing and Unit 23.

Observe study, prediction, guided practice, independent attempt, smallest useful hint, repair and a changed task separately. Locate a barrier with the unit/step, learner's wording and first wrong state. If help is needed, provide it and retain the supported result; later use an unseen task to check independence.

Use the same revision within a round. After a correction, assign a new revision and record the specific change and fresh reassessment. Do not combine an earlier unsuccessful attempt and a later corrected attempt into a single apparent first-attempt success.

Sample every reasoning topic during study/review. Use a teacher-selected unseen mixed set for an observed assessment. Counts of questions, page visits or commits do not establish comprehension. Do not add more drills automatically when an explanation or hint needs repair.

Observation fields:

- Revision / learner / unit and step / task variation: ____________________
- Prediction and first divergence / original artifact: ____________________
- Help type and time / correction / fresh outcome: ____________________
- Barrier repeated across which learner IDs / proposed editorial change: ____________________

## Measure learner and teacher time

Record a separate session ID, learner, scope unit (0 for thinking preparation), date, offset-bearing start/end times, phase, original-budget category, learner active minutes, breaks, waiting and teacher active minutes. Teacher time may overlap learner time, so do not add it to learner study hours. Count a minute once within the learner's timeline. For asynchronous teacher review, set learnerPresent=false with learner minute fields zero. Allocate shared teacher time once across learners.

Use phases study, setup, attempt, recovery, retry and transfer. Classify the session once by its main activity; split a mixed session into nonoverlapping intervals when two categories need measuring. Independent ungraded console building belongs in problem solving, not the original zero-hour graded-project bucket.

Record setup/install trouble, waiting, help/reference exposure and teacher-review work explicitly. The analyser flags unclassified elapsed time rather than treating it as study. Overlapping sessions, duplicate IDs and impossible minute totals are rejected.

Use pilot/block1-pilot-template.json for real cohort records and scripts/analyze_block1_pilot.py to summarize them. The empty template intentionally produces no observations. Scope-complete totals are compared only within the same declared scope; partial or withdrawn learners remain visible, without being treated as zero-hour completions.

Observation fields:

- Session ID / learner ID / unit / revision: ____________________
- Started / ended with timezone offset / phase / category: ____________________
- Learner active / break / waiting / teacher minutes: ____________________
- Misconception, help, artifact and measurement source: ____________________

## Preserve assessment and delayed evidence

Use Unit 23 and Block1GateRecord for full observed writing, exact pre-run nested hand tracing, three compile source causes plus one logic repair, primitive/loop/rule reasoning, actual runtime/IDE identity and meaningful hosted history. Unit 10 is only interim. Keep first attempts, supported corrections and fresh retries as separate artifacts.

Record each dimension as pending, not yet, with support, independent observed or retained on fresh delayed work. Preserve assessor, date, task variation, artifact/commit path, substantial help and prior answer exposure. Apply dimensions may use permitted documentation; that differs from help that supplies the answer. Independent or retained entries need a fresh observed task and actual artifact.

Schedule +1/+7/+30-day observations from the original completion date, record the actual task/date and mark missed observations as pending. Correct early practice and elapsed days are not retention evidence. At about one week, use an unfamiliar equivalent task to test transfer rather than repeating a visible example.

No tool here adds a pass score or closes Block 1. Exact independent hand tracing is essential and cannot be averaged away. Array/string algorithms, enhanced-for use and formal complexity remain after their Block 2 prerequisites.

Observation fields:

- Dimension / required mastery level / fresh task: ____________________
- Observed level / date / assessor / actual artifact: ____________________
- Substantial help / permitted documentation / answer exposure: ____________________
- Delayed target / actual date and task / result or pending: ____________________

## Reconcile scope before promising hours

The Block 1 categories below total 120 hours and come from the Stage 1 specification. Since 16 November 2026 the website shows these same specification categories (teaching 60, problem solving and DSA 42.5, graded project 0, questions 15, assessment 2.5); the earlier provisional website grouping of 50/30/15/10/15 was retired so that the course and the specification no longer disagree.

In Block 1 the graded-project allocation is zero; the build room and integrated console exercises are ungraded practice, counted as teaching or problem solving. Correction/preparation/retry/transfer time must be logged visibly rather than hidden inside the 2.5-hour first-gate target.

Compare whole-block measurements with 120 hours only for learners who completed the declared full Units 01-23 scope including thinking preparation. First-ten-unit or incomplete observations cannot estimate a complete block. Report cohort size, missing/withdrawn cases, median, range, category coverage and teacher demand separately. No real completed scope means no measured estimate.

After reviewing actual evidence, propose revised category allocations, explain transferred or deferred topics and protect correction time. Reconcile all four Stage 1 blocks to the provisional 480 hours and the wider required programme against the 1,440-hour planning reference. This pack does not settle later-block allocations or invent them.

| Original category | Hours |
|---|---:|
| Teaching and guided practice | 60 |
| Problem solving and hand tracing | 42.5 |
| Retrieval and explanation | 15 |
| Graded project | 0 |
| Observed assessment | 2.5 |

The website shows these same specification categories.

Observation fields:

- Specification allocation / measured scope: ____________________
- Complete and partial learners / missing intervals / teacher demand: ____________________
- Proposed revision and reasons / affected prerequisites: ____________________
- Human reviewer / remaining programme-hour decisions: ____________________

## Review evidence and the next correction

Check the concept ledger: introduction and guided practice occur before the independent task, assessment retains the original mastery level, recovery targets a specific cause, and fresh delayed evidence exists. The ledger records authored locations; learner columns remain evidence to collect.

For each repeated barrier, record the affected step, preserved attempts, deciding misconception, smallest explanation/hint/task correction, source revision and fresh result. Review workload and teacher demand before adding volume. A successful author test establishes software behavior, not a successful beginner pilot.

Before Block 1 closure, a human reviewer inspects all essential fresh gate dimensions, actual IDE/hosted work, delayed transfer, representative beginner barriers and corrections, measured learner/teacher workload and revised allocation decisions. Missing evidence remains pending; a software output or signed blank form cannot supply it.

Preparation comparison keys: sequence task outputs 13 then 9; after changing done to 9, stored left remains 13 until recalculated. Range rows 4/5/12/13 are outside/inside/inside/outside. The independent stream accepts 2,0,5, giving count 3 and total 7; 99 is never read. END first gives count 0, total 0 and one false condition test. After key exposure, use fresh values with the learner before judging independent readiness.

Observation fields:

- Evidence reviewed / pending items / readiness decision and reason: ____________________
- Barrier correction / version / fresh reassessment: ____________________
- Measured workload and teacher-review decision: ____________________
- Reviewer name / date / next observation: ____________________
