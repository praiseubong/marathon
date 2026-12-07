# Test coverage

The 20 November 2026 IntelliJ mission and dark-theme update is verified in
MISSIONS_VERIFICATION.md: 116 focused Java/content/download checks, 1,585 full
browser checks and 28 focused mission/theme browser checks. The full verifier
now also exercises the new mission sources. Use
`node scripts/check-browser.mjs --missions-only` to check mission evidence,
backup compatibility, appearance and responsive/offline use.

First-round pilot follow-up, 15 November 2026: 1,805 current content/route/archive
checks, 49 new revision/delayed-evidence/tool regressions and 15 focused Chromium
browser checks passed. The saved round fingerprint and empty cohort are verified;
no learner evidence has been collected. Restricted browser startup stalled before
loading the course; approved broader process access completed the suite. Existing
Java/PDF sources remain unchanged. Exact coverage, limitations and evidence are in
BLOCK1_PILOT_ROUND_VERIFICATION.md; the prior full Java/browser totals are baselines.

Last completed run: 15 November 2026.

The latest readiness/pilot continuation passed 1,802 content, route, archive and synthetic analyser checks and 1,517 full browser checks; focused readiness/pilot passed 15. All nine new PDF pages passed visual and margin review. The unchanged Java sources retain the Unit 23 JDK 21 baseline of 4,109 Java/content/download checks across 129 sources. These software results are not real beginner-pilot or learner-mastery evidence. See BLOCK1_PILOT_VERIFICATION.md.

## Readiness and pilot preparation, 15 November 2026

Explicit English planning/tracing precedes tool setup. A 26-group concept ledger,
original/provisional hour comparison, observer protocol, blank templates and local
time-analysis tool are delivered. Synthetic checks reject invalid/overlapping time,
separate teacher demand, keep withdrawals/missing data visible and never infer a
mastery pass or extrapolate incomplete scopes. Full browser QA covers all previous
units, new mobile/desktop and offline readiness, restored later-unit downloads and
gate/remote navigation. Pilot-tool publication uses a source whitelist.

Run python scripts/verify_pilot.py, then node scripts/check-browser.mjs; use
--pilot-only for focused browser QA. Actual observed beginner/gate/retention and
measured learner/teacher-hour evidence remain pending.

## Unit 23 delivery, 15 November 2026

Seventeen steps deliver supported runtime/IDE/subtraction-GCD preparation,
full complete-program/tracing/repair/reasoning/hosted assessment, equivalent fresh
retry, targeted recovery and delayed transfer. A 126-item six-form bank includes
twenty-one prerequisite-linked topic groups, deciding-property keys and variations.
Both packets, seventeen new Java sources, written evidence and the twenty-first
compatible progress record are connected. UNIT23_VERIFICATION.md records the scope,
QA corrections and evidence limits.

Final full regression passed 4,109 Java/content/download checks across 129 standalone Java sources and 1,500 Chromium browser checks, including
Unit 18 local Git/recovery. Focused gate QA passed 175 Java/content/download checks
and 206 browser checks. All 51 PDF pages passed visual and margin review; final
renders match inspected images. Mobile/desktop bank and recovery, current offline
use, malformed backup rejection and preservation of populated earlier evidence
passed. Browser completion/selector results never certify Block 1 readiness.

Run python scripts/verify.py before node scripts/check-browser.mjs: the verifier
extracts the current offline pack used by full browser QA. For focused browser
checks add --gate-only; focused Java uses tmp/qa/run_gate_verification.py. Use the
documented bundled runtimes and JDK 21. Actual independent gate/retry, hosted/IDE,
delayed transfer, beginner pilot and measured workload/hour evidence remain pending.

## Unit 22 delivery, 14 November 2026

Passed 70 focused real Git/Java/content/download checks, including a tested
baseline/fresh clone, two-way source/evidence updates, stale refs, source preservation
after fetch, refusal of divergent/uncommitted/unrelated histories, focused wrong-URL
correction, supported two-parent merge and clean-tree conflict abort. Unit 18
local Git/recovery remains covered by the full regression.

The full browser suite passed 1,290 checks; focused Unit 22 passed 83.
Every mobile step, model transition/refusal, feedback, hints/references and backup
route was checked. The current extracted pack works with networking disabled.
All sixteen PDF pages were rendered/reviewed with no margin overflow or short
spillover. Final page/teacher notes/assets/offline copies agree with sources.
UNIT22_VERIFICATION.md records the scope, QA repairs and evidence limitations.

Reproduce: python scripts/verify.py and node scripts/check-browser.mjs.
Focused: python scripts/verify_sharing.py and
node scripts/check-browser.mjs --sharing-only. Use the documented JDK 21/bundled
runtime paths. Tests use isolated repositories/profiles; they create no hosted
account and do not establish actual hosted learner sharing or mastery.
Unit 23 full gate/retry, delayed transfer, beginner pilot and measured workload
remain required before Block 1 closure.

## Unit 21 delivery, 14 November 2026

Passed 138 focused Java/content/download checks within the current full regression,
including independently derived expanded numeric/search cases, exact pattern
output, all thirteen faulty implementations, stalled execution, invalid break
targets and fresh type/rule/shape tests. Unit 18 local Git/recovery remains verified.
The full browser suite passed 1,204 checks; Unit 21's focused run passed 121.
UNIT21_VERIFICATION.md describes the exact scope and limitations.

The twenty-seven-page algorithm PDF was rendered and every page visually checked;
there is no margin overflow or near-empty spillover. Its reference continuation
starts at a method boundary. Unit 20's closing page was refreshed and reviewed;
other notes were preserved. The website, assets, Java pack, teacher notes and nested
offline distribution agree with current sources. Nineteen progress records share
a compatible backup, including missing older units and malformed-import rejection.

Reproduce with `python scripts/verify.py` followed by `node scripts/check-browser.mjs`.
The full Java script refreshes tmp/qa/offline for the browser's networking-disabled
checks. Focused runs: `python scripts/verify_algorithms.py` and
`node scripts/check-browser.mjs --algorithms-only`. Use the documented bundled
Python and JDK 21 runtime paths on this workstation.

Unit 22 remote Git sharing, full gate/retry, observed ownership, delayed learner
retention, representative beginner pilots and measured workload remain outstanding.
Array algorithms and formal complexity retain their Block 2 prerequisites.

## Unit 20 delivery, 14 November 2026

The full JDK 21.0.12.1 regression includes 135 focused Unit 20 checks and the
existing Unit 18 local Git/recovery verification. UNIT20_VERIFICATION.md describes
scope and limitations. The twenty-page primitive/output PDF was rendered and every
page visually checked. There are no near-empty spillover pages or characters
outside the margins. The corrected complete-line input example appears once in
both formats. Current Java and offline packs agree with sources; other PDFs were
preserved. Eighteen progress records share a compatible backup.

Checks cover bounded large totals, early widening, non-finite mass, validation
priority, whitespace, masks, exact formatting, German-locale output, changed
bounds, compiler/runtime hazards and faulty/stalled solution rejection. Full
browser checks include networking-disabled use from a refreshed extraction;
the final focused run checks every Unit 20 mobile step, feedback and backups.

Reproduce with `python scripts/verify.py`, followed by
`node scripts/check-browser.mjs`. For Unit 20 alone use
`python scripts/verify_primitive_output.py` and
`node scripts/check-browser.mjs --primitive-output-only`.
Full Java verification refreshes tmp/qa/offline before the full browser run.
Use the documented bundled Python and JDK 21 paths on this workstation.

Unit 18 local Git materials remain verified. Unit 21 algorithm/pseudocode and
operation-count practice is next. Block 1 closure, observed ownership, delayed
learner retention, representative beginner pilots and measured workload remain
outstanding; software checks do not supply that evidence.

## Java coverage

All seventy-nine standalone source files are compiled and exercised using JDK 21. Same-named starters and solutions are compiled in separate folders.

| Source | Verified behaviour |
|---|---|
| java/examples/HelloJava.java | Prints `Hello, Java!` |
| java/examples/BookCounter.java | Prints `5`; interactive trace agrees with source statements |
| java/examples/QuizScore.java | Prints `0, 1, 2`; changing the start to 5 produces `5, 6, 7` |
| java/practice/QuizPractice.java | Runnable empty starter; deliberately produces no output until the learner adds statements |
| java/solutions/QuizPractice.java | Prints `5, 7`; changing the start to 10 produces `12, 14` |
| java/practice/ReadingTracker.java | Empty starter is correctly rejected by the supplied output checker |
| java/solutions/ReadingTracker.java | Prints `17, 17, 15`; changing the total to 30 produces `23, 23, 21` |
| java/practice/CheckPractice.java | Accepts the reference output; rejects empty output and a wrong final result with exit status 1 |
| java/examples/PencilBags.java | Outputs for 17, 20, 3, 0 and 22 pencils with groups of 5 |
| java/practice/BraceletPlanner.java | Empty starter is correctly rejected by the supplied checker |
| java/solutions/BraceletPlanner.java | Outputs for 29, 30, 3 and 0 beads with groups of 6, plus 29 beads with groups of 4 |
| java/practice/CheckBracelets.java | Accepts the reference output; rejects the empty starter and a swapped-operator mistake |
| java/examples/LearningSummary.java | Ada / 3.5 / true, an exact whole-number average, and a changed boolean |
| java/practice/ReadingSummary.java | Empty starter is correctly rejected by the supplied checker |
| java/solutions/ReadingSummary.java | Four pages/session cases, plus changed name and completion fact |
| java/practice/CheckReadingSummary.java | Accepts the original result; rejects the empty starter and a cast placed after integer division |
| java/examples/NameEcho.java | Reads a full name with spaces, an empty line and surrounding spaces; output compared exactly |
| java/examples/InteractiveReadingSummary.java | Normal, whole-number, changed and zero-page averages; trimmed and signed numeric input; invalid number text; early end of input; zero and negative task values |
| java/practice/BasketPlanner.java | Empty starter is correctly rejected by the supplied checker |
| java/solutions/BasketPlanner.java | Five input sequences, including exact multiples, fewer fruit than basket size and zero fruit; zero basket size fails with ArithmeticException |
| java/practice/CheckBasketPlanner.java | Supplies input automatically, accepts the reference, rejects the empty starter and a wrong operator, and restores standard input/output |
| java/examples/ReadingRules.java | At/below/above target, zero and negative counts, trimmed input and int limits; skips invalid averages; malformed or missing input still fails as described |
| java/practice/ParcelCheck.java | Empty starter is rejected by the supplied checker |
| java/solutions/ParcelCheck.java | Both inclusive endpoints, outside weights, alternative destinations, case/space/empty-text policy; maximum-1500 change tested below/at/above the new limit |
| java/practice/CheckParcel.java | Seven supplied cases pass with the reference; rejects the empty starter, exclusive endpoints, OR inside a range, AND between alternatives, String identity and OR between mandatory requirements |
| java/examples/ReadingDecision.java | Both paths and the shared final line at 0, 9, 10, 20 and 30; matches the branch-model input cases |
| java/examples/ReadingAdvice.java | Every advice branch, threshold neighbours, int limits and trimmed input; malformed or ended input still fails before decisions |
| java/practice/ParcelDecision.java | Empty starter is rejected by the supplied checker |
| java/solutions/ParcelDecision.java | All seven original cases, fresh input/text variants and the destination-first requirement change |
| java/practice/CheckParcelDecision.java | Accepts all seven original cases; rejects an empty starter, excluded endpoints, wrong priority, independent ifs, a final line inside only one branch and inverted validity |
| java/examples/ReadingBoundaryBug.java | All eleven model inputs, including four passing representative cases and the expected failure at 10; trimmed, malformed and ended input |
| java/examples/ReadingBoundaryFixed.java | The same eleven model inputs match the requirement; trimmed, malformed and ended input |
| java/practice/WorkshopBooking.java | Deliberately faulty starter: invalid requests, wrong subtraction, exact-fit rejection and preserved availability priority observed; three incremental repairs checked |
| java/solutions/WorkshopBooking.java | Twelve original cases, negative requests, int limits, trimmed input, malformed/ended input and a fresh maximum-6 rule |
| java/practice/CheckWorkshopBooking.java | Accepts all twelve reference cases; rejects the starter, partial repairs, each of its three faults independently, an exclusive maximum and missing continuation; rejects the maximum-6 variant under original expectations |
| java/examples/KitTrace.java | Both prescribed starting values and zero; whole shares, remainders, fractional values, stored booleans and later assignments match the reference explanation |
| java/practice/PracticePlanner.java | Empty starter compiles and is rejected by the supplied checker |
| java/solutions/PracticePlanner.java | Twelve specified cases, adjacent limits, blank and spaced names, trimmed numbers, int limits and malformed/ended input; changed maximum-8 requirement |
| java/practice/CheckPracticePlanner.java | Accepts the reference; rejects the starter, late casting, wrong remainder, excluded endpoints, OR in a range, wrong error priority, missing continuation, changed name whitespace and division before validation |
| java/practice/AccessDecision.java | Deliberate branch-order defect reproduced; changing the later comparison alone remains faulty; restricting the earlier condition is a verified alternative repair |
| java/solutions/AccessDecision.java | Invalid, lower, threshold, upper and int-limit inputs; fresh threshold of 8; malformed and ended input |
| java/examples/CountRounds.java | Limits 0 through 4 produce the expected sequence and final continuation; outputs match the browser model cases |
| java/examples/ReadingLog.java | Zero, one and several records, maximum daily values, invalid counts, malformed text and ended input |
| java/practice/PracticeMinutes.java | Empty starter compiles and is rejected by the supplied checker |
| java/solutions/PracticeMinutes.java | All twelve original cases, trimmed numbers, extra input, int limits, malformed/ended input and the changed maximum of seven sessions |
| java/practice/CheckPracticeMinutes.java | Accepts the reference; rejects the starter, exclusive count, reset total, excluded minute endpoints, missing skip message and wrong accumulation; stops both printing and silent non-progress loops |
| java/examples/CountRoundsFor.java | Limits 0 through 4 agree with the for model's output; setup, update and exit counts are checked in the browser |
| java/examples/ReadingLogFor.java | The same zero/one/many/invalid day behaviour as ReadingLog; trimmed input, malformed text and ended input |
| java/practice/SavingsPlan.java | Empty starter compiles and is rejected by the supplied checker |
| java/solutions/SavingsPlan.java | Twelve original cases, each weekly label and balance, trimmed input, extra lines, int limits, both-zero inputs, malformed/ended input and maximum-7 changes |
| java/practice/CheckSavingsPlan.java | Accepts the reference; rejects wrong bounds, double updates, late accumulation, a reset total, excluded deposit endpoints, wrong validation priority and missing continuation; stops printing and silent non-progress loops |
| java/examples/PagesUntilStop.java | Immediate stop, zero, one and several entries, upper value, trimmed input, trailing unread input, 100-entry contract cap, malformed text and missing sentinel |
| java/examples/ChooseTarget.java | Valid first input, endpoint targets, repeated rejection, negative sentinel-like data, int extremes, whitespace, trailing input, malformed text and EOF |
| java/examples/ChooseTargetDo.java | Same accepted target and prompt/error sequences as the while version; body-first behaviour is also checked through snippets |
| java/practice/PracticeLog.java | Empty starter compiles and is rejected by the supplied checker |
| java/solutions/PracticeLog.java | Twelve original cases, mixed rejected/accepted values, zero data, both int extremes, 100 accepted entries, malformed/ended input and fresh -9 stopping rule |
| java/practice/CheckPracticeLog.java | Accepts the reference; rejects adding the sentinel, counting invalid data, excluding endpoints, stopping on every negative value, wrong range operator, reset totals and extra prompts; stops silent, printing and rejection-path loops |
| java/examples/SeatLabels.java | All sixteen combinations of rows 0-3 and seats per row 0-3; row-first output and final label total agree with the browser model |
| java/examples/SkipSeat.java | Unavailable seats 1, 2 and 4, plus no unavailable seat; skipped prints and preserved for updates |
| java/examples/FirstFreeSeat.java | First free seat 1 through 4; earlier unavailable messages, one choice and the final continuation |
| java/practice/WorkshopSeats.java | Empty starter compiles and is rejected by the supplied checker |
| java/solutions/WorkshopSeats.java | Twelve original cases, both invalid neighbours of all four input ranges, zero dimensions, trimmed and trailing input, malformed/ended input and the fresh last-seat rule |
| java/practice/CheckWorkshopSeats.java | Accepts the reference; rejects short loop bounds, missing row/counter resets, reset totals, break in place of continue, a maximum based on seat number, a late limit check and rejection of zero rows; stops silent and printing loops |
| java/examples/DailyTotalBug.java | Deliberate daily reset: original, zero-day, one-day, changed and upper configurations reproduce the explained output; real jdb pauses locate the faulty transition |
| java/examples/DailyTotalFixed.java | Preserved running total for original and changed constants; real jdb locals, source positions, scope and output match the browser model |
| java/practice/WeekTotals.java | Deliberate subtotal fault: later weekly amounts accumulate while the overall total can still be correct; real second-week debugger observations expose the cause |
| java/solutions/WeekTotals.java | Original, zero-week, zero-session, one-week, changed and upper configurations; new preparation-minutes rule; real second-week pause and step verify the repair |
| java/practice/CheckWeekTotals.java | Accepts the original reference; rejects the starter, reset totals, per-session resets, short bounds and the changed rule under original expectations; stops silent and printing infinite loops |
| java/examples/MethodGreeting.java | Calls a no-argument display helper; original and changed greeting |
| java/examples/MethodCopies.java | Caller and parameter values, repeated calls and local scope agree with the browser trace |
| java/examples/ReadingMethods.java | Calculation and validation helpers, original and changed input |
| java/practice/WorkshopCost.java | Empty starter compiles and is rejected by the checker |
| java/solutions/WorkshopCost.java | Direct helper contracts, twelve original transcripts, boundaries and a fresh fee rule |
| java/practice/CheckWorkshopCost.java | Accepts the reference; rejects incorrect helpers, output faults and nontermination |
| java/examples/ReadingClub.java | Complete menu transcripts, zero and boundary entries, rejection, summary and exit state |
| java/practice/WorkshopSales.java | Empty starter compiles and is rejected by the checker |
| java/solutions/WorkshopSales.java | Twelve original transcripts, fresh sequences, 100 accepted entries and a fee variation |
| java/practice/CheckWorkshopSales.java | Accepts the reference; rejects incorrect totals, rates and control flow; bounds nontermination |
| java/practice/DebugWorkshopSales.java | Supplies reproducible input for real jdb pauses and faulty/repaired credit transitions |

Nine runnable snippet cases cover declaration, value output, literal-name output, replacement, incrementing, reset versus increment, guided subtraction, copied values and the review exercise. Four deliberately invalid examples are checked for the specific compiler diagnostic: uninitialised local read, duplicate declaration, assignment to a literal and missing semicolon.

Arithmetic adds seven runnable snippet cases: every code fragment stored in the lesson, precedence/grouping variations, and truncation with positive and negative integer division. Division and remainder by a zero-valued variable are each compiled and verified to fail at runtime with ArithmeticException, as taught.

Types adds eight runnable snippet cases covering all code fragments, widening and conversion order. Results include positive/negative narrowing, int overflow, floating-point approximation and unchanged original variables after casting. Six compiler-error cases verify fractional-to-int assignment, implicit narrowing, text-to-boolean, text-to-int, misspelled variable casing and lowercase string.

Keyboard input adds three runnable snippet cases with supplied input, plus the missing-Scanner-import compiler diagnostic. Invalid numeric input covers a word, a fraction, blank text, an interior space and an out-of-range integer. Too few supplied lines produce NoSuchElementException. Successfully parsed zero sessions produce Infinity or NaN in the floating-point average; negative counts also parse but violate the task requirements. These cases check the lesson's diagnosis rather than claiming that the beginner programs validate or retry input.

A separate real-terminal check ran NameEcho with JDK 21 in a PTY: the prompt appeared, typing Ada Okafor without Enter left the process waiting, and pressing Enter caused the program to print the name and exit successfully. This check is additional to the automated totals.

Comparisons adds all eight displayed snippets, variants for short-circuiting and typed text, all six numeric comparisons around a boundary, complete AND/OR/NOT and boolean-equality truth tables, grouping and stored-value checks, and Java results for every browser-model boundary case. Reversing the division guard and using single & or | are verified to fail with ArithmeticException. Chained numeric ranges, assignment in place of numeric equality, numeric-to-boolean assignment and ! applied to an int are rejected with the expected compiler diagnostic. The boolean-assignment example is also verified to compile, showing why compiler success does not establish intent. These checks live in scripts/verify_booleans.py and run through the main verifier.

Decisions adds all six displayed fragments, false/true paths, both result assignments, ordered classification, independent actions, an intentionally empty if body and its repaired versions, seat updates and a later condition seeing a changed count. Five expected compiler diagnostics cover a non-boolean condition, a name outside block scope, a result unassigned on the false path, redeclaration and a disconnected else. These checks live in scripts/verify_decisions.py and run through the main verifier.

Debugging adds the two displayed code fragments and four endpoint/middle/outside review variants. Model expectations are compared with an independent list derived from the requirement and with both real Java versions. The booking checker is tested with the original starter, successive repairs and individual faults. Fresh maximum-6 cases are verified against changed expectations; the original checker rejects the new rule as explained in the lesson. These checks live in scripts/verify_boundaries.py and run through the main verifier.

The checkpoint adds all six source files, the review fragment and a changed-data trace. Original and changed requirements are tested separately: the original planner checker rejects the maximum-8 variant as explained in the lesson. Independent expected outputs exercise every original checker case, and incorrect implementations are rejected with the intended output or exception. These checks live in scripts/verify_checkpoint.py and run through the main verifier.

While-loop checks cover all displayed runnable fragments, the repaired missing update, countdown starting values of zero and one, and a stored boolean remaining unchanged after an assignment to the compared integer. Scope and non-boolean conditions are rejected with their expected compiler diagnostics. Missing-update, empty-body and cached-boolean examples compile, then are killed by a one-second test timeout with output discarded. The student checker is separately tested against silent and printing non-progress loops using its own two-second per-case timeout. Repeated input without a counter update is verified to reach the end of supplied input. These checks live in scripts/verify_loops.py and run through the main verifier.

For-loop checks cover each displayed code fragment, both changed review limits, zero-based inclusive-endpoint mistakes, a shortened one-based range, a step size that does not land on the endpoint, an outside counter and an empty for body whose following block runs once. Expected compiler failures cover counter and total scope, a non-boolean condition, a non-assignment update expression, and using the header counter after an empty loop. An unchanged counter is compiled and killed by a bounded test. The original checker rejects the changed maximum-7 solution, as explained in the lesson. These checks live in scripts/verify_for.py and run through the main verifier.

Input-loop checks also run the do/while review with starts 5, 0, 1 and -1, compare a first-false while body, and verify assignment before the trailing condition. Expected compiler errors cover a do-body variable outside scope, a missing trailing semicolon and a first condition reading an uninitialised value. A stale sentinel value is compiled then stopped by a bounded nontermination test. A read after the sentinel is exposed by EOF instead of silently accepting the extra read. These checks live in scripts/verify_input_loops.py and run through the main verifier.

Nested-loop checks cover every displayed code block, empty inner and outer loops, the changed break/continue review, and the repaired while-continue hazard. A do/while example verifies that continue reaches its trailing condition. Expected compiler failures cover inner-counter scope, row-count scope, redeclaring an active counter, and break/continue outside loops. The faulty while example is stopped by a bounded test. Changed seating expectations are verified separately, and the original checker rejects the new last-seat rule as described. These checks live in scripts/verify_nested_loops.py and run through the main verifier.

Unit 15 checks every review fragment and its changed constants. Its checker validates the original fixed configuration only; changed configurations and the preparation-minutes requirement are verified separately. The real JDK 21 debugger sessions compile with -g, set deferred breakpoints, inspect locals, evaluate an expression without assignment, list source, show the stack, step to each recorded pause, continue to a repeated breakpoint and clear it. The independent starter and repair are inspected at the first session of week two. Transcripts are saved under tmp/qa/jdb-*-transcript.txt. These checks live in scripts/verify_debugger.py and scripts/verify_debugger_session.py and run through the main verifier.

The verifier discovers Java files and fails when an unaccounted-for source is added. It also compares the downloaded Java sources against the tested files and checks that the Java pack includes its current README, DebuggingNotes.md, CheckpointRecord.md and DebuggerRecord.md templates.

## Website and delivery coverage

- All five beginner checkpoints: no answer, each incorrect answer, and the correct answer with its matching feedback.
- Step navigation, score update/reset/limit, multi-variable trace, prediction and guided practice.
- Quiz grading, hints, incomplete versus completed checklists, calendar review scheduling and persistence after reload.
- Progress export, import confirmation/cancellation, and rejection of malformed, oversized or invalid backups without overwriting saved progress.
- Recovery from corrupt saved progress and continued practice/export when browser storage is unavailable.
- Search, mobile navigation and overflow checks at a 390-pixel viewport.
- Extracted offline website interactions with networking disabled; no uncaught browser errors.
- Generated HTML and published assets match their sources; Java and offline ZIP contents match the published files; PDF download matches the output PDF.
- Arithmetic: all checkpoint choices and seven mobile steps, valid packing boundaries and invalid inputs, staged hints, separate completion/reviews, unchanged variables progress, compatibility with old backups and round-trip restoration of both lessons.
- Types: all checkpoint choices and nine mobile steps; conversion-before/after-division with fractional, whole and zero-point cases; invalid-input recovery; staged hints; isolated completion and review dates; unchanged earlier lessons; importing/exporting one-, two- and three-lesson progress; search and offline operation.
- Keyboard input: all checkpoint choices and eight mobile steps; Unit 05's forward link; the model's initial, waiting and finished states; typing without submission, complete names, surrounding spaces, empty lines, restart and markup displayed as text; hints and independent completion/review dates; persistence after reload; malformed backup rejection; three-lesson compatibility and four-lesson export/restore; search and offline operation.
- Comparisons: all checkpoint choices and ten mobile steps; Unit 06's forward link; range-model boundaries, keyboard submission, unchanged labelled results until evaluation, invalid-input recovery; hints, separate completion/review records and reload; four-lesson compatibility, malformed record rejection and five-lesson backup restoration; search and offline operation.
- Decisions: all checkpoint choices and ten mobile steps; Unit 07's forward link; before-run, evaluated, selected, executed, skipped and completed trace states for both branches; common continuation only once; keyboard restart; stored run values preserved after editing; invalid-input recovery; hints, independent completion/reviews and reload; five-lesson compatibility, malformed progress rejection and six-lesson restoration; search and offline operation. Browser checks live in scripts/check-decisions.mjs and are called by the main browser suite.

The 16-page variables PDF retains its prior visual review. All eleven pages of the new arithmetic PDF were rendered and visually inspected: page breaks, code, tables and reference sections are readable without clipping or overlap.

All fourteen pages of the types PDF were rendered and inspected. The arithmetic PDF's updated final page now identifies Unit 05 as available. Desktop and mobile views of the new lesson and conversion model were also inspected. The delivered notes use the same content source as the website.

All seventeen pages of the keyboard-input PDF were rendered and visually inspected. Code, tables, independent exercises, references and teacher notes are readable without clipping or overlap. The updated types PDF's model heading and final page were inspected; the final page now directs students to the available Unit 06. Keyboard-input desktop and mobile model screenshots and the desktop lesson introduction were inspected, alongside automated mobile overflow checks for all eight steps.

All seventeen comparisons PDF pages were rendered and visually inspected. Explicit page breaks keep the OR/grouping section and reference answers together without stranding a takeaway. The updated final keyboard-input page now directs students to the available Unit 07 and was inspected again. Existing PDFs were preserved except for this preceding-lesson update.

Comparisons desktop/mobile lesson introductions and the boundary model were visually inspected. Keyboard Enter submission passed using Chromium's complete key event sequence; the first test attempt omitted the character event and was corrected in the test harness. No website change was needed for form submission. All ten steps fit the tested mobile viewport, and the extracted offline lesson works with networking disabled.

All eighteen decisions PDF pages were rendered and visually inspected. The complete examples, scope tables, branch cases, independent reference and teacher guidance are readable without clipping or overlap. The updated final comparisons page directs students to Unit 08 and was inspected again. Other PDFs were preserved.

Decisions desktop/mobile introductions and the branch model were visually inspected. The browser suite caught a duplicate handler that appended the final trace message twice; removing the duplicate fixed it, and all 282 browser checks then passed. The Java sources and PDFs were unchanged by that fix. Generated HTML, teacher notes, assets, PDF copies, all 30 packaged Java sources and both ZIPs were rechecked with tmp/qa/verify_decisions_delivery.py before the successful browser run. The offline extraction was refreshed from the corrected package.

Unit 10 browser coverage checks eight mobile stages, the forward link from Unit 09, closed references, explicit outside-help recording, reference and hint assistance, separate completion and review records, reload, preservation of earlier progress, malformed imports, seven-record compatibility, eight-record export/import, search and offline access. The completion wording explicitly distinguishes a recorded attempt from independent readiness. These checks live in scripts/check-checkpoint.mjs and run through the main browser suite.

All fifteen checkpoint PDF pages were rendered and visually inspected, including the unfamiliar trace, planner requirements, faulty access decision, rubric and both reference programs. The updated final Unit 09 page directs learners to Unit 10 and was inspected again. The written record is included in the Java pack; learner-authored source and written evidence are separate from browser progress backups.

Checkpoint introductions and the recovery rubric were inspected at desktop and mobile sizes. After a wording correction in the overview and Java README, the website and ZIPs were rebuilt while preserving the reviewed PDFs. A delivery consistency check confirmed current HTML, teacher notes, assets, all 41 tested Java sources, the record templates, PDFs and archive contents. No Java or browser logic changed after the passing suites.

Unit 09 browser coverage checks all eight question sets and ten mobile steps, the forward link from Unit 08, four passing representative cases, failure when 10 is added, all eleven rows of both model versions, empty selection, stale-result clearing, keyboard submission and recovery. It also checks staged hints, separate completion/reviews, reload, preservation of six earlier records, malformed-import rejection, six-lesson compatibility, seven-lesson backup round-trip, search and offline operation. These checks live in scripts/check-boundaries.mjs and run through the main browser suite.

All eighteen debugging PDF pages were rendered and visually inspected, including the full faulty starter, test table, repair instructions and reference. The updated final decisions page now directs learners to Unit 09 and was inspected again. The debugging introduction and populated test-selection model were inspected at desktop and mobile sizes. No clipping or overlap was observed.

Unit 11 browser coverage checks all eight question sets and ten mobile steps, the forward link from Unit 10, and every model phase for limits zero through four. It distinguishes the final false condition test from the single continuation, preserves active run values when the next limit is edited, and tests restart, invalid-input recovery and keyboard submission. It also checks hints, separate completion and review dates, reload, preservation of all eight earlier progress records, malformed imports, older-backup compatibility, nine-record export/import, search and offline execution. These checks live in scripts/check-loops.mjs and run through the main browser suite.

All eighteen while-loop PDF pages were rendered and visually inspected, including complete programs, trace tables, independent requirements, hints, the reference and teacher guidance. The updated final checkpoint page directs learners to Unit 11 and was inspected again. Desktop and mobile introductions and loop models were reviewed; no clipping or overlap was observed. The verifier confirmed all 46 Java sources, record templates, assets, current PDFs and archive contents match their sources. Only root documentation changed after the successful suites, so the verified website and downloads remain unchanged.

Unit 12 browser coverage checks all eight question sets and ten mobile steps, the forward link from Unit 11, and every model action for limits zero through four. Setup is separate from the first test; the final false test skips body and update and ends counter scope. It also covers one-time continuation, editing versus restart, invalid-input recovery, keyboard submission, hints, independent completion and review dates, reload, preservation of nine earlier progress records, malformed imports, older-backup compatibility, ten-record export/import, search and offline execution. These checks live in scripts/check-for.mjs and run through the main browser suite.

All eighteen for-loop PDF pages were rendered and visually inspected, including both complete examples, the independent task, bounds and scope explanations, reference and teacher guidance. The updated final while-loop page directs students to Unit 12 and was inspected again. No clipping or overlap was observed. The earlier eight PDFs were preserved.

The first Unit 12 browser run checked a progress summary before the reloaded document finished loading. Inspection confirmed that saved completion and quiz data were intact, the page displayed them after loading, and no runtime error occurred. The browser harness now waits for Page.loadEventFired on reload and navigation instead of relying only on fixed delays. Progress assertions were retained; no course data or application logic needed changing for this timing issue.

All 481 browser checks then passed. The Unit 12 introduction and trace were visually reviewed at desktop and mobile sizes, including the mobile state table, output and Next action button. All 51 Java sources and the current PDF, Java and offline downloads passed content and archive checks. Only test-harness and root documentation changes followed the build; the verified application assets and lesson content were unchanged.

Unit 13 browser coverage checks all question choices and ten mobile steps, the forward link from Unit 12, and every input-stream action for immediate stopping, zero, one and several entries, and the upper data value. It separates typing, reading, testing, adding, counting and prompting; excludes the sentinel; and prints the summary once. It checks signed/trimmed keyboard input, model input errors, restart, ignored extra actions after stopping, hints, independent completion and review dates, reload, preservation of all ten earlier records, malformed imports, ten-record compatibility, eleven-record export/import, search and offline execution. These checks live in scripts/check-input-loops.mjs and run through the main browser suite.

All twenty input-loop PDF pages were rendered and visually inspected, including the full examples, do/while explanation, independent log requirements, test cases, hints, reference and teacher guidance. The updated final for-loop page directs students to Unit 13 and was inspected again. No clipping or overlap was observed. The other nine current lesson PDFs were preserved.

Desktop and mobile screenshots exposed stale input guidance above the completed trace: the model still asked the learner to step to the condition after the run ended. The model now clears that guidance when advancing, with assertions covering the processed-data and completed states. The website and packs were rebuilt, preserving the reviewed PDFs byte for byte. A delivery check in tmp/qa/verify_input_loops_delivery.py confirmed current HTML, teacher notes, assets, all 57 tested Java sources, record templates, PDF copies and both archives, then refreshed the offline extraction. Java and lesson content were unchanged by this browser correction.

All 537 browser checks passed after that correction. The final screenshots cover the Unit 13 introduction and stream model at desktop and mobile sizes, including the state table, program output and disabled controls after stopping. Only root documentation changed after the verified build.

Unit 14 browser coverage checks all eight question sets and ten mobile steps, the forward link from Unit 13, and every model action for all sixteen combinations of rows 0-3 and seats 0-3. The checks distinguish printing from the later count update, verify every inner restart and both counters leaving scope, and count final false tests separately from body visits. They also cover one-time summaries, preserved active dimensions while editing, invalid-input recovery, keyboard restart, hints, independent completion and review dates, reload, preservation of eleven earlier records, malformed imports, eleven-record compatibility, twelve-record export/import, search and offline execution. These checks live in scripts/check-nested-loops.mjs and run through the main browser suite.

All seventeen Unit 14 PDF pages were rendered and visually inspected, including the complete examples, counter-scope explanation, independent requirements, test cases, reference and teacher guidance. The updated final input-loop page directs learners to Unit 14 and was inspected again. The other ten current lesson PDFs were preserved. No clipping or overlap was observed.

All 608 browser checks passed. The Unit 14 introduction and model were visually reviewed at desktop and mobile sizes, including the state table, program output and disabled Next action after completion. The full verifier confirmed all 63 Java sources, record templates, current assets, PDFs and both archives. Only root documentation changed after the verified build. The temporary targeted Java runner initially omitted a shared wrapping helper; after correcting that runner, the remaining fragment checks passed, followed by the successful full suite. No lesson-code change was needed for that test-runner issue.

Unit 15 browser coverage checks all eight question sets and ten mobile steps, the link from Unit 14, and every recorded faulty and repaired pause. It compares locals, scope, source highlighting and output; checks expression inspection without assignment, Next versus Continue, mixed commands, end-of-run controls, active-version preservation, invalid selections and keyboard restart. Progress coverage includes hints, independent completion/review dates, reload, preservation of twelve earlier records, malformed imports, twelve-record compatibility and thirteen-record export/import. Search and the extracted offline lesson are also exercised. These checks live in scripts/check-debugger.mjs and run through the main browser suite.

The Unit 15 introduction and debugger model were visually reviewed at desktop and mobile sizes, including the paused source, locals table, output area, keyboard focus and action controls. All seventeen Unit 15 PDF pages were visually inspected, including the real jdb commands, numbered source, independent requirements, configurations, references and teacher guidance. The updated final Unit 14 page directs learners to Unit 15 and was inspected again. No clipping or overlap was observed. A checker comment that still named an earlier task was corrected, and a duplicated real-debugger test block was removed. The website and download packs were rebuilt while preserving all reviewed PDFs byte for byte.

All 2,496 Java/content/download checks and 677 browser checks passed on the completed Unit 15 build. The Java run used Temurin JDK 21.0.12.1, including real jdb sessions and program-output checks at every recorded pause. All 68 Java source files, record templates, current assets, PDFs and both archives were verified. The browser suite checked the freshly extracted current offline pack while the Java suite continued independently. Only root documentation changed after the verified build. A duplicate sandboxed verifier attempt failed at compiler resource cleanup; the already-running approved full verifier completed successfully.

## Run the checks

The first sandboxed Java run could not write its compiled class file; the first sandboxed Chromium run timed out on Page.enable before testing the course. Both suites passed after running with approval outside the sandbox. These were execution-environment failures; no course changes were needed to resolve them.

From the workspace root, using Python with ReportLab and pypdf, Node.js, JDK 21 and a local Chromium executable:

```text
python scripts/verify.py
node scripts/check-browser.mjs
```

Run these sequentially: the first command extracts the offline pack used by the second. The browser tests use a separate test profile and do not change student progress in the user's browser.

Detailed results: `VERIFICATION.md` and `tmp/qa/browser-results.json`.

## Remaining validation

Browser checks ran in Chromium with an emulated mobile viewport. Firefox, Safari, physical mobile devices, assistive-technology use and native clipboard behaviour have not been validated by this suite. A fresh beginner pilot is still needed to establish comprehension, independent problem-solving and retention; passing software tests does not establish those learning outcomes.

## Unit 16 verification

The methods checks live in scripts/verify_methods.py and scripts/check-methods.mjs and run through the main suites. They exercise all three complete examples, guided and review fragments, typed calls, parameter copies, nested call evaluation, helper returns, all 140 valid cost combinations, boundary and invalid console inputs, whitespace, parsing/EOF behavior, the fee variation and deliberately incorrect helpers or callers. Compiler diagnostics cover wrong type/count, caller-local scope, void used as a value, missing/wrong returns and a nested declaration. The browser suite checks call phases, invalid model input, active-run snapshots, feedback, mobile width, assistance, completion/reviews, shared backup restore, thirteen-record compatibility and offline access. Unit 16 software verification does not establish learner mastery.

Unit 16-specific Java checks: 113 passed. The 17-page methods PDF and updated 17-page debugger PDF were rendered and visually reviewed; two sparse page breaks in the initial methods draft were corrected. Desktop and 390-pixel mobile views were reviewed. Final source, teacher notes, both injected lesson datasets, Java ZIP and offline ZIP were checked again after the generator integration fix.

## Unit 17 checks

The integrated-console checks live in scripts/verify_console.py and scripts/check-console.mjs. Unit-specific Java checks passed 106 checks before full regression, including twelve original transcripts, new sequences, int extremes, 100 accepted transactions, whitespace and unread trailing input, malformed/ended input, helper contracts, the fee variation, deliberately faulty totals/rates/control flow and two checker timeouts. Real JDK 21 jdb runs verify the first and second sale pauses and the faulty 21 versus repaired 35 transition using DebugWorkshopSales. Browser coverage includes menu/entry input phases, zero and boundary data, invalid choices, state-preserving summaries/rejections, transcript agreement, restart, mobile width, hints, completion/reviews, backup compatibility and offline use.

Full regression passed 2,873 Java/content/download checks and 821 browser checks. The first browser run exposed an unescaped newline in a test expression; correcting the test resolved the failure without changing application behavior. All eighteen console PDF pages were rendered and visually reviewed, with the reference note shortened to remove an orphaned word. The refreshed final methods PDF page and console model at desktop and mobile widths were also reviewed. A final delivery check in tmp/qa/verify_console_delivery.py confirmed current generated HTML, teacher notes, assets, all 79 Java sources, record templates, PDF copies, both archives and the extracted offline pack. The final layout change was checked against the regenerated PDF and fresh rendered website; Java source was unchanged after its passing full regression. Only test reporting and root documentation changed after delivery verification.
## Units 18-19 continuation verification, 14 November 2026

The full JDK 21.0.12.1 regression passed 3,187 Java/content/download checks across
86 standalone Java sources. All 997 Chromium checks passed. An earlier targeted
run passed 168 real Java/Git/delivery checks. The latest full results are in
VERIFICATION.md; browser details are in tmp/qa/browser-results.json.

Unit 18's local repositories, staged/working snapshots, ignored class output and
three source versions were verified again. The previous chat had left the final
regression unfinished. Historical browser assertions expecting fifteen records
now derive the current count from the delivered progress-bearing units.

Unit 19 checks in scripts/verify_choices.py and scripts/check-choices.mjs cover
all update-model starts 0-10 against actual Java outputs, classic/arrow selection,
yield and scope, final assignment, dangling else, simple grouping, complete input
transcripts, direct helper contracts and the 7/4 price variation. The independent
checker rejects faulty helpers, callers and subtotal resets and stops a missing
input-read loop. It tests twelve original cases with separate processes and
two-second limits. Browser coverage includes option feedback, ten mobile steps,
model restart/input validation, assistance, completion/reviews, malformed backups,
seventeen-record export/import, older-backup compatibility, search and offline use.

All sixteen Unit 19 PDF pages were rendered and visually reviewed, with dense code
pages inspected separately. Sparse initial breaks were corrected before the final
build. Desktop/mobile introduction and model views were inspected. The changed
last Git PDF page was re-rendered and reviewed. Existing other PDFs were preserved.
The final Java ZIP, assets, nested practice ZIP and offline distribution agree with
the saved sources. Root status/reporting edits followed the passing build.

The sandbox initially prevented javac from closing compiler resources; running
the verification outside it succeeded. The first browser run exposed an object
versus JSON-string comparison in the new test; correcting the assertion resolved
it without changing product behavior. Full Java and browser suites then passed.

Beginner-pilot comprehension, observed independent ownership, delayed fresh-task
retention, other browsers/physical devices and the full Block 1 gate remain
unvalidated. Unit 20 is next planned, as recorded in BLOCK1_STATUS.md and
BLOCK1_LANGUAGE_AUDIT.md; software counts do not establish block completion.


## Unit 18 quality follow-up, 14 November 2026

Passed 87 focused checks through scripts/verify_git.py and 1,002 full browser
checks. The added real Git cases exercise pre-HEAD removal of an accidentally
selected class, named source unstaging that preserves another selected file,
and removing already tracked generated output while preserving both its working
file and old commit contents. Both corrections use their stated preconditions.
The review inspected the ten-step learning route, independent task, hints,
evidence, teacher ownership checks, reviews, current notes and archive contents.

The revised sixteen-page Git PDF was rendered and all pages visually inspected.
The recovery page was also inspected at full size. The evidence template was
cleaned after the first build; the current practice ZIP and nested offline ZIP
were checked again. The setup guide now introduces the Git habit early. No Java
teaching source changed, so the prior full Java regression was retained alongside
the fresh targeted evidence. UNIT18_VERIFICATION.md records the exact scope.

BLOCK1_ACCEPTANCE.md separates completed local Git materials from required
remote-sharing work and observed learner evidence. BLOCK1_LANGUAGE_AUDIT.md now
retains the original required levels rather than downgrading missing syntax.
