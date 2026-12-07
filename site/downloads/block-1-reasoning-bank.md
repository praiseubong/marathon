# Block 1 reasoning bank - 126 items

Require the deciding property, assumption and a fresh changed case. An option name alone is insufficient. Sample across all groups over study/review; 126 items do not prove mastery or measured workload.

Keys are for comparison after the first attempt; record answer exposure.

## B1-01-1: Runtime chain / Why this, not that
Prerequisite: JDK/JRE/JVM and source/bytecode
Why install a JDK rather than only a runtime for writing Java?
Fresh variation: Use another OS with compatible JDK 21. Name the deciding property and when the choice flips.
Assessor key: The compiler/debugger are development tools; a runtime alone executes bytecode.

## B1-01-2: Runtime chain / Break the choice
Prerequisite: JDK/JRE/JVM and source/bytecode
When is same-bytecode portability insufficient?
Fresh variation: Use another OS with compatible JDK 21. Find a counterexample to the old assumption.
Assessor key: Version requirements, native dependencies and platform paths can still matter.

## B1-01-3: Runtime chain / Consequence
Prerequisite: JDK/JRE/JVM and source/bytecode
Remove javac after a source edit. Can an old .class run judge the new source?
Fresh variation: Use another OS with compatible JDK 21. Predict removal of one protective step.
Assessor key: No; the runner can execute stale bytecode from a previous version.

## B1-01-4: Runtime chain / Trade-off defence
Prerequisite: JDK/JRE/JVM and source/bytecode
A colleague says the IDE is the runtime. Defend the toolchain model.
Fresh variation: Use another OS with compatible JDK 21. Defend the choice against its plausible alternative.
Assessor key: The IDE invokes build/run tools; the JVM executes compiled bytecode.

## B1-01-5: Runtime chain / Transfer
Prerequisite: JDK/JRE/JVM and source/bytecode
A fresh clone has source but no .class. What principle decides the next step?
Fresh variation: Use another OS with compatible JDK 21. Explain the invariant that transfers and what changes.
Assessor key: Compile the received source, then run its compatible bytecode.

## B1-01-6: Runtime chain / Diagnose the design
Prerequisite: JDK/JRE/JVM and source/bytecode
A script runs java after compilation fails. Why is its design wrong?
Fresh variation: Use another OS with compatible JDK 21. Identify a design weakness despite passing output.
Assessor key: It can silently run stale bytecode; require successful compilation first.

## B1-02-1: Main and command identity / Why this, not that
Prerequisite: Main tokens, PATH and JAVA_HOME
Why match a public class name to its filename in this setup?
Fresh variation: Rename the class ToolGreeting2. Name the deciding property and when the choice flips.
Assessor key: The compiler locates that named public class in its matching source file.

## B1-02-2: Main and command identity / Break the choice
Prerequisite: Main tokens, PATH and JAVA_HOME
JAVA_HOME names 21 but PATH finds 17. Which assumption broke?
Fresh variation: Rename the class ToolGreeting2. Find a counterexample to the old assumption.
Assessor key: JAVA_HOME alone does not select the shell command; inspect paths/versions.

## B1-02-3: Main and command identity / Consequence
Prerequisite: Main tokens, PATH and JAVA_HOME
Remove static from the supplied main. What fails in this launch route?
Fresh variation: Rename the class ToolGreeting2. Predict removal of one protective step.
Assessor key: The recognised entry point is public static void main(String[] args); this runner needs that static entry.

## B1-02-4: Main and command identity / Trade-off defence
Prerequisite: Main tokens, PATH and JAVA_HOME
Defend explaining the wrapper rather than copying it blindly.
Fresh variation: Rename the class ToolGreeting2. Defend the choice against its plausible alternative.
Assessor key: Access, static call, void result, recognised name and text-array parameter explain the launch contract.

## B1-02-5: Main and command identity / Transfer
Prerequisite: Main tokens, PATH and JAVA_HOME
After renaming the class, what changes in javac/java arguments?
Fresh variation: Rename the class ToolGreeting2. Explain the invariant that transfers and what changes.
Assessor key: Compile its matching .java file; run the new class name without an extension.

## B1-02-6: Main and command identity / Diagnose the design
Prerequisite: Main tokens, PATH and JAVA_HOME
A run shortcut targets yesterday's class and prints the expected greeting. What is weak?
Fresh variation: Rename the class ToolGreeting2. Identify a design weakness despite passing output.
Assessor key: Output alone cannot establish source identity; inspect main/module/JDK and correct the target.

## B1-03-1: IDE and diagnostics / Why this, not that
Prerequisite: SDK/source root, target, first error and pause
Why command-line execution before IDE convenience?
Fresh variation: Use a fresh project and incompatible type. Name the deciding property and when the choice flips.
Assessor key: It exposes source/compiler/bytecode/runtime roles and makes IDE coordination understandable.

## B1-03-2: IDE and diagnostics / Break the choice
Prerequisite: SDK/source root, target, first error and pause
What can make correct Java appear broken in an IDE?
Fresh variation: Use a fresh project and incompatible type. Find a counterexample to the old assumption.
Assessor key: Wrong SDK/language level, source root or run configuration may select incompatible/unrelated work.

## B1-03-3: IDE and diagnostics / Consequence
Prerequisite: SDK/source root, target, first error and pause
Ignore a first missing semicolon and fix all later messages. What can happen?
Fresh variation: Use a fresh project and incompatible type. Predict removal of one protective step.
Assessor key: Cascades may vanish after one cause; speculative edits can add defects.

## B1-03-4: IDE and diagnostics / Trade-off defence
Prerequisite: SDK/source root, target, first error and pause
Defend correcting one source fault and recompiling at a time.
Fresh variation: Use a fresh project and incompatible type. Defend the choice against its plausible alternative.
Assessor key: A focused change isolates the cause and tests whether later messages were cascades.

## B1-03-5: IDE and diagnostics / Transfer
Prerequisite: SDK/source root, target, first error and pause
Transfer the jdb pause idea to an IDE debugger.
Fresh variation: Use a fresh project and incompatible type. Explain the invariant that transfers and what changes.
Assessor key: Pause at a real reached line, inspect actual values and step/resume while checking source/build identity.

## B1-03-6: IDE and diagnostics / Diagnose the design
Prerequisite: SDK/source root, target, first error and pause
A submission is only a breakpoint screenshot. Why is it insufficient?
Fresh variation: Use a fresh project and incompatible type. Identify a design weakness despite passing output.
Assessor key: It does not explain the reached statement, locals or next action; observe the actual session.

## B1-04-1: Variables and names / Why this, not that
Prerequisite: Declaration, assignment and primitive copying
Why store a calculation rather than assume it changes with its operands?
Fresh variation: Use available=13, copied=available, then available=6. Name the deciding property and when the choice flips.
Assessor key: The variable records one evaluation; later operand edits do not revisit assignment.

## B1-04-2: Variables and names / Break the choice
Prerequisite: Declaration, assignment and primitive copying
When is int an invalid choice for a value?
Fresh variation: Use available=13, copied=available, then available=6. Find a counterexample to the old assumption.
Assessor key: A fractional meaning, stated range or overflow risk may require another type.

## B1-04-3: Variables and names / Consequence
Prerequisite: Declaration, assignment and primitive copying
Remove initialisation before a local read. What happens?
Fresh variation: Use available=13, copied=available, then available=6. Predict removal of one protective step.
Assessor key: The compiler rejects potentially uninitialised local use; it is not automatically zero.

## B1-04-4: Variables and names / Trade-off defence
Prerequisite: Declaration, assignment and primitive copying
Defend meaningful names rather than a,b,c in a report.
Fresh variation: Use available=13, copied=available, then available=6. Defend the choice against its plausible alternative.
Assessor key: Names expose roles and prevent reasoning mistakes even when output happens to match.

## B1-04-5: Variables and names / Transfer
Prerequisite: Declaration, assignment and primitive copying
Transfer copied primitive values to a changing stock count.
Fresh variation: Use available=13, copied=available, then available=6. Explain the invariant that transfers and what changes.
Assessor key: The copy retains the value at assignment until explicitly reassigned.

## B1-04-6: Variables and names / Diagnose the design
Prerequisite: Declaration, assignment and primitive copying
Working code uses total as both loop index and money accumulator. What is wrong?
Fresh variation: Use available=13, copied=available, then available=6. Identify a design weakness despite passing output.
Assessor key: Mixed roles hide invariants; use separate state for counting and accumulation.

## B1-05-1: Primitive ranges / Why this, not that
Prerequisite: All eight primitives and appropriate ranges
Why int rather than double for a bounded loop counter?
Fresh variation: Change a bounded total from 450 to 4000000000. Name the deciding property and when the choice flips.
Assessor key: Its meaning is integral and its supported range fits int; fractions add no value.

## B1-05-2: Primitive ranges / Break the choice
Prerequisite: All eight primitives and appropriate ranges
Give a total breaking int when each operand fits.
Fresh variation: Change a bounded total from 450 to 4000000000. Find a counterexample to the old assumption.
Assessor key: 2000*2000000 is 4000000000, beyond int; widen before multiplication.

## B1-05-3: Primitive ranges / Consequence
Prerequisite: All eight primitives and appropriate ranges
Remove early long conversion from a large product assigned to long. What happens?
Fresh variation: Change a bounded total from 450 to 4000000000. Predict removal of one protective step.
Assessor key: Int arithmetic may overflow first; later widening cannot repair it.

## B1-05-4: Primitive ranges / Trade-off defence
Prerequisite: All eight primitives and appropriate ranges
Defend byte only for a genuine -128..127 constraint.
Fresh variation: Change a bounded total from 450 to 4000000000. Defend the choice against its plausible alternative.
Assessor key: The small range is a requirement, not a universal optimisation; narrowing can change values.

## B1-05-5: Primitive ranges / Transfer
Prerequisite: All eight primitives and appropriate ranges
Choose types for decimal mass and four-billion units.
Fresh variation: Change a bounded total from 450 to 4000000000. Explain the invariant that transfers and what changes.
Assessor key: Mass may use double with finite/range checks; the integral total needs long and early wide arithmetic.

## B1-05-6: Primitive ranges / Diagnose the design
Prerequisite: All eight primitives and appropriate ranges
A person name is stored as char. Why is this a bad design?
Fresh variation: Change a bounded total from 450 to 4000000000. Identify a design weakness despite passing output.
Assessor key: char holds one UTF-16 code unit; a name needs String with multiple code units.

## B1-06-1: Literals and text / Why this, not that
Prerequisite: Suffixes/underscores, UTF-16 and null recognition
Why an L suffix for an integer literal outside int range?
Fresh variation: Use 5000000000L and a supplementary symbol. Name the deciding property and when the choice flips.
Assessor key: The literal must itself be long; a clear uppercase L avoids ambiguity.

## B1-06-2: Literals and text / Break the choice
Prerequisite: Suffixes/underscores, UTF-16 and null recognition
When is one char insufficient for one displayed symbol?
Fresh variation: Use 5000000000L and a supplementary symbol. Find a counterexample to the old assumption.
Assessor key: A supplementary character needs two UTF-16 code units (a surrogate pair).

## B1-06-3: Literals and text / Consequence
Prerequisite: Suffixes/underscores, UTF-16 and null recognition
Remove quotes from String literal text. What changes?
Fresh variation: Use 5000000000L and a supplementary symbol. Predict removal of one protective step.
Assessor key: Java reads identifiers/tokens rather than literal text, usually causing a name error.

## B1-06-4: Literals and text / Trade-off defence
Prerequisite: Suffixes/underscores, UTF-16 and null recognition
Defend underscores in a large literal.
Fresh variation: Use 5000000000L and a supplementary symbol. Defend the choice against its plausible alternative.
Assessor key: Allowed digit-position underscores improve readability without changing value.

## B1-06-5: Literals and text / Transfer
Prerequisite: Suffixes/underscores, UTF-16 and null recognition
Apply null-placeholder recognition to supplied reference code.
Fresh variation: Use 5000000000L and a supplementary symbol. Explain the invariant that transfers and what changes.
Assessor key: null denotes no object reference, not the text "null"; do not dereference it.

## B1-06-6: Literals and text / Diagnose the design
Prerequisite: Suffixes/underscores, UTF-16 and null recognition
name=="Ada" works in one test. Why is the design unreliable?
Fresh variation: Use 5000000000L and a supplementary symbol. Identify a design weakness despite passing output.
Assessor key: It compares identity, which may coincide; use content equals when nonnull.

## B1-07-1: Division and narrowing / Why this, not that
Prerequisite: Widening/casts and integer division
Why cast an operand before division for an average?
Fresh variation: Use 11/4 and a negative fractional cast. Name the deciding property and when the choice flips.
Assessor key: Integer division loses the fraction before a later conversion can preserve it.

## B1-07-2: Division and narrowing / Break the choice
Prerequisite: Widening/casts and integer division
Give a case distinguishing (double)(a/b) from (double)a/b.
Fresh variation: Use 11/4 and a negative fractional cast. Find a counterexample to the old assumption.
Assessor key: 7 and 2 yield 3.0 versus 3.5.

## B1-07-3: Division and narrowing / Consequence
Prerequisite: Widening/casts and integer division
Remove the explicit double-to-int cast. What fails?
Fresh variation: Use 11/4 and a negative fractional cast. Predict removal of one protective step.
Assessor key: The compiler rejects possible loss; a cast acknowledges truncation toward zero.

## B1-07-4: Division and narrowing / Trade-off defence
Prerequisite: Widening/casts and integer division
Defend checking the denominator before arithmetic.
Fresh variation: Use 11/4 and a negative fractional cast. Defend the choice against its plausible alternative.
Assessor key: Zero or invalid counts can make the calculation invalid or meaningless.

## B1-07-5: Division and narrowing / Transfer
Prerequisite: Widening/casts and integer division
Transfer average reasoning to total 11 across four sessions.
Fresh variation: Use 11/4 and a negative fractional cast. Explain the invariant that transfers and what changes.
Assessor key: (double)total/sessions gives 2.75; converting after division does not.

## B1-07-6: Division and narrowing / Diagnose the design
Prerequisite: Widening/casts and integer division
Tests only use exactly divisible totals. Why is that weak?
Fresh variation: Use 11/4 and a negative fractional cast. Identify a design weakness despite passing output.
Assessor key: They miss misplaced casts; add a non-divisible total and zero-count path.

## B1-08-1: Overflow and precision / Why this, not that
Prerequisite: Overflow, finite values and binary approximation
Why not exact == for every computed decimal double?
Fresh variation: Use Integer.MAX_VALUE+1 and 0.2+0.1. Name the deciding property and when the choice flips.
Assessor key: Many decimal fractions are approximated in binary and calculations round.

## B1-08-2: Overflow and precision / Break the choice
Prerequisite: Overflow, finite values and binary approximation
Find a value breaking a trusted int increment.
Fresh variation: Use Integer.MAX_VALUE+1 and 0.2+0.1. Find a counterexample to the old assumption.
Assessor key: Integer.MAX_VALUE plus 1 wraps to Integer.MIN_VALUE.

## B1-08-3: Overflow and precision / Consequence
Prerequisite: Overflow, finite values and binary approximation
Remove a finite guard from measurement validation. What can evade naive checks?
Fresh variation: Use Integer.MAX_VALUE+1 and 0.2+0.1. Predict removal of one protective step.
Assessor key: NaN comparisons are false and infinity needs exclusion; check finite values explicitly.

## B1-08-4: Overflow and precision / Trade-off defence
Prerequisite: Overflow, finite values and binary approximation
Defend demonstrating overflow/precision with actual runs.
Fresh variation: Use Integer.MAX_VALUE+1 and 0.2+0.1. Defend the choice against its plausible alternative.
Assessor key: Predictions reveal intermediate overflow or rounding that a type-name claim hides.

## B1-08-5: Overflow and precision / Transfer
Prerequisite: Overflow, finite values and binary approximation
Apply approximate equality to a measured sum with a stated tolerance.
Fresh variation: Use Integer.MAX_VALUE+1 and 0.2+0.1. Explain the invariant that transfers and what changes.
Assessor key: Use a context-appropriate error bound rather than exact == or a universal magic tolerance.

## B1-08-6: Overflow and precision / Diagnose the design
Prerequisite: Overflow, finite values and binary approximation
Code assigns an overflowing int product to a larger type. What is wrong?
Fresh variation: Use Integer.MAX_VALUE+1 and 0.2+0.1. Identify a design weakness despite passing output.
Assessor key: Operand types determine intermediate arithmetic; widen before the operation.

## B1-09-1: Boolean logic / Why this, not that
Prerequisite: AND/OR/NOT, truth tables and short circuit
Why OR outside a range but AND inside it?
Fresh variation: Change allowed values to 5..12. Name the deciding property and when the choice flips.
Assessor key: Outside means either bound violated; inside requires both bounds satisfied.

## B1-09-2: Boolean logic / Break the choice
Prerequisite: AND/OR/NOT, truth tables and short circuit
Disprove x<0 && x>10 as an outside-range rule.
Fresh variation: Change allowed values to 5..12. Find a counterexample to the old assumption.
Assessor key: -1 is outside but cannot simultaneously be below 0 and above 10.

## B1-09-3: Boolean logic / Consequence
Prerequisite: AND/OR/NOT, truth tables and short circuit
Remove the short-circuit guard from count!=0 && total/count>2. What fails?
Fresh variation: Change allowed values to 5..12. Predict removal of one protective step.
Assessor key: At count zero, eager division can throw ArithmeticException.

## B1-09-4: Boolean logic / Trade-off defence
Prerequisite: AND/OR/NOT, truth tables and short circuit
Defend parentheses even when precedence currently gives the right result.
Fresh variation: Change allowed values to 5..12. Defend the choice against its plausible alternative.
Assessor key: Explicit grouping expresses intent and reduces maintenance misreading.

## B1-09-5: Boolean logic / Transfer
Prerequisite: AND/OR/NOT, truth tables and short circuit
Translate neither red nor blue and transfer the truth-table method.
Fresh variation: Change allowed values to 5..12. Explain the invariant that transfers and what changes.
Assessor key: !red && !blue equals !(red || blue); demonstrate all four boolean pairs.

## B1-09-6: Boolean logic / Diagnose the design
Prerequisite: AND/OR/NOT, truth tables and short circuit
Working validation duplicates contradictory checks. What improves its design?
Fresh variation: Change allowed values to 5..12. Identify a design weakness despite passing output.
Assessor key: Define one consistent named predicate and an ordered validation path.

## B1-10-1: Updates and bits / Why this, not that
Prerequisite: Compound updates, prefix/postfix and flag masks
Why standalone updates over multiple mutations in one expression?
Fresh variation: Use count=4, flags=5 and mask=1. Name the deciding property and when the choice flips.
Assessor key: Separate steps expose evaluation order and stored old/new values.

## B1-10-2: Updates and bits / Break the choice
Prerequisite: Compound updates, prefix/postfix and flag masks
What breaks an unbounded-addition assumption for byte x+=1?
Fresh variation: Use count=4, flags=5 and mask=1. Find a counterexample to the old assumption.
Assessor key: At 127 compound narrowing wraps the incremented value to -128.

## B1-10-3: Updates and bits / Consequence
Prerequisite: Compound updates, prefix/postfix and flag masks
Replace count++ by ++count in an assignment. What changes?
Fresh variation: Use count=4, flags=5 and mask=1. Predict removal of one protective step.
Assessor key: Postfix supplies the old value; prefix supplies the updated one.

## B1-10-4: Updates and bits / Trade-off defence
Prerequisite: Compound updates, prefix/postfix and flag masks
Defend a documented bit mask for independent small flags.
Fresh variation: Use count=4, flags=5 and mask=1. Defend the choice against its plausible alternative.
Assessor key: Each bit can represent a separate property; named masks distinguish integer bits from logical conjunction.

## B1-10-5: Updates and bits / Transfer
Prerequisite: Compound updates, prefix/postfix and flag masks
Transfer the flag check to flags 5 and mask 1.
Fresh variation: Use count=4, flags=5 and mask=1. Explain the invariant that transfers and what changes.
Assessor key: 0101 & 0001 is 0001; that bit is set.

## B1-10-6: Updates and bits / Diagnose the design
Prerequisite: Compound updates, prefix/postfix and flag masks
Code uses integer flags&&mask or an unexplained shift. What is wrong?
Fresh variation: Use count=4, flags=5 and mask=1. Identify a design weakness despite passing output.
Assessor key: && takes booleans; use suitable bitwise operations with named masks and clear scope.

## B1-11-1: Loop choice and boundaries / Why this, not that
Prerequisite: for/while/do-while, retries and zero
Why for for known records and while for retries?
Fresh variation: Use zero records and several invalid attempts. Name the deciding property and when the choice flips.
Assessor key: A counted header tracks known progress; retries depend on validity with an unknown count.

## B1-11-2: Loop choice and boundaries / Break the choice
Prerequisite: for/while/do-while, retries and zero
Expose <= in a zero-based counted loop.
Fresh variation: Use zero records and several invalid attempts. Find a counterexample to the old assumption.
Assessor key: records=0 must enter zero times but i=0;i<=records enters once.

## B1-11-3: Loop choice and boundaries / Consequence
Prerequisite: for/while/do-while, retries and zero
Remove fresh reading from a retry. What fails?
Fresh variation: Use zero records and several invalid attempts. Predict removal of one protective step.
Assessor key: The invalid value never changes, so acceptance is unreachable.

## B1-11-4: Loop choice and boundaries / Trade-off defence
Prerequisite: for/while/do-while, retries and zero
Defend do/while for required prompting but not zero records.
Fresh variation: Use zero records and several invalid attempts. Defend the choice against its plausible alternative.
Assessor key: It guarantees a first body visit, suitable only when required.

## B1-11-5: Loop choice and boundaries / Transfer
Prerequisite: for/while/do-while, retries and zero
Transfer a stopping signal to exclude it from totals.
Fresh variation: Use zero records and several invalid attempts. Explain the invariant that transfers and what changes.
Assessor key: Test the sentinel before accumulation/counting and refresh input.

## B1-11-6: Loop choice and boundaries / Diagnose the design
Prerequisite: for/while/do-while, retries and zero
A loop finishes but counts rejected values. Why is it wrong?
Fresh variation: Use zero records and several invalid attempts. Identify a design weakness despite passing output.
Assessor key: Termination alone does not establish the accepted-record invariant.

## B1-12-1: Nesting and jumps / Why this, not that
Prerequisite: Nested scope and continue/break/labels
Why labelled break to stop both search loops?
Fresh variation: Trace GateTraceB before running. Name the deciding property and when the choice flips.
Assessor key: An unlabelled break leaves the nearest loop/switch; a label names the enclosing target.

## B1-12-2: Nesting and jumps / Break the choice
Prerequisite: Nested scope and continue/break/labels
Expose an inner-only break in first-match search.
Fresh variation: Trace GateTraceB before running. Find a counterexample to the old assumption.
Assessor key: An early-row match can be overwritten in later rows unless the outer search exits.

## B1-12-3: Nesting and jumps / Consequence
Prerequisite: Nested scope and continue/break/labels
Remove continue from a skipped-seat rule. What changes?
Fresh variation: Trace GateTraceB before running. Predict removal of one protective step.
Assessor key: The body can reach accumulation/printing without another protective branch.

## B1-12-4: Nesting and jumps / Trade-off defence
Prerequisite: Nested scope and continue/break/labels
Defend counting only reached tests after exit.
Fresh variation: Trace GateTraceB before running. Defend the choice against its plausible alternative.
Assessor key: A break can skip updates and final false tests.

## B1-12-5: Nesting and jumps / Transfer
Prerequisite: Nested scope and continue/break/labels
Transfer break reasoning to a switch inside a loop.
Fresh variation: Trace GateTraceB before running. Explain the invariant that transfers and what changes.
Assessor key: Unlabelled break leaves that nearest switch, and the loop may continue.

## B1-12-6: Nesting and jumps / Diagnose the design
Prerequisite: Nested scope and continue/break/labels
A result is hardcoded to the known match. Why is it weak?
Fresh variation: Trace GateTraceB before running. Identify a design weakness despite passing output.
Assessor key: It does not search the stated inputs; inspect loops and use fresh/no-match tests.

## B1-13-1: Methods and state / Why this, not that
Prerequisite: Parameters, copies, returns and scope
Why a boolean helper for repeated validation?
Fresh variation: Pass an updated caller value on a second call. Name the deciding property and when the choice flips.
Assessor key: It names one consistent predicate with typed input and a returned decision.

## B1-13-2: Methods and state / Break the choice
Prerequisite: Parameters, copies, returns and scope
When does an int parameter change not update the caller?
Fresh variation: Pass an updated caller value on a second call. Find a counterexample to the old assumption.
Assessor key: Primitive values are copied; return and assign explicitly for caller changes.

## B1-13-3: Methods and state / Consequence
Prerequisite: Parameters, copies, returns and scope
Remove return on a required value path. What fails?
Fresh variation: Pass an updated caller value on a second call. Predict removal of one protective step.
Assessor key: A value method may not complete without its promised result.

## B1-13-4: Methods and state / Trade-off defence
Prerequisite: Parameters, copies, returns and scope
Defend returning instead of printing in a calculation helper.
Fresh variation: Pass an updated caller value on a second call. Defend the choice against its plausible alternative.
Assessor key: Return keeps the calculation reusable and gives the caller output control.

## B1-13-5: Methods and state / Transfer
Prerequisite: Parameters, copies, returns and scope
Transfer a helper to another bounded report. What stays local?
Fresh variation: Pass an updated caller value on a second call. Explain the invariant that transfers and what changes.
Assessor key: Each call has its own parameters/locals; caller changes require explicit assignments.

## B1-13-6: Methods and state / Diagnose the design
Prerequisite: Parameters, copies, returns and scope
Three duplicated bounds pass current tests. Why improve them?
Fresh variation: Pass an updated caller value on a second call. Identify a design weakness despite passing output.
Assessor key: One named invariant avoids inconsistent future changes.

## B1-14-1: Numeric algorithms / Why this, not that
Prerequisite: Digits/extrema/factorial/primes and GCD
Why zero handling in digit count and subtraction GCD?
Fresh variation: Use zero, square 49 and GCD 35/14. Name the deciding property and when the choice flips.
Assessor key: Zero has one digit, while subtracting zero makes no progress; contracts differ.

## B1-14-2: Numeric algorithms / Break the choice
Prerequisite: Digits/extrema/factorial/primes and GCD
Expose a prime test omitting the square boundary.
Fresh variation: Use zero, square 49 and GCD 35/14. Find a counterexample to the old assumption.
Assessor key: 49 needs divisor 7; divisor*divisor<n can miss that factor.

## B1-14-3: Numeric algorithms / Consequence
Prerequisite: Digits/extrema/factorial/primes and GCD
Start factorial product at zero. What fails?
Fresh variation: Use zero, square 49 and GCD 35/14. Predict removal of one protective step.
Assessor key: Every multiplication stays zero, violating 0! and positive factorials.

## B1-14-4: Numeric algorithms / Trade-off defence
Prerequisite: Digits/extrema/factorial/primes and GCD
Defend modulo over subtraction for 98/7.
Fresh variation: Use zero, square 49 and GCD 35/14. Defend the choice against its plausible alternative.
Assessor key: Modulo combines thirteen subtraction visits into one remainder step while preserving common divisors.

## B1-14-5: Numeric algorithms / Transfer
Prerequisite: Digits/extrema/factorial/primes and GCD
Transfer maximum to all-negative candidates.
Fresh variation: Use zero, square 49 and GCD 35/14. Explain the invariant that transfers and what changes.
Assessor key: Initialise with an actual candidate or valid bound, not zero above them all.

## B1-14-6: Numeric algorithms / Diagnose the design
Prerequisite: Digits/extrema/factorial/primes and GCD
Patterns have trailing spaces and return-only methods log. What is wrong?
Fresh variation: Use zero, square 49 and GCD 35/14. Identify a design weakness despite passing output.
Assessor key: Exact contracts prohibit extra characters/output, including blank lines.

## B1-15-1: Input lines / Why this, not that
Prerequisite: Lines, parsing and token/line trap
Why full-line input for names with spaces?
Fresh variation: Use padded names and " +12 ". Name the deciding property and when the choice flips.
Assessor key: Token reads split whitespace; nextLine preserves the whole line.

## B1-15-2: Input lines / Break the choice
Prerequisite: Lines, parsing and token/line trap
Give input exposing nextInt then nextLine.
Fresh variation: Use padded names and " +12 ". Find a counterexample to the old assumption.
Assessor key: After 12 and Enter, nextLine can read the empty remainder rather than the later name.

## B1-15-3: Input lines / Consequence
Prerequisite: Lines, parsing and token/line trap
Remove trim before padded numeric parsing. What fails?
Fresh variation: Use padded names and " +12 ". Predict removal of one protective step.
Assessor key: Integer.parseInt rejects surrounding whitespace; trim where the numeric contract permits it.

## B1-15-4: Input lines / Trade-off defence
Prerequisite: Lines, parsing and token/line trap
Defend preserving names while trimming numbers.
Fresh variation: Use padded names and " +12 ". Defend the choice against its plausible alternative.
Assessor key: Different fields have different contracts; do not alter a valid name to parse numbers.

## B1-15-5: Input lines / Transfer
Prerequisite: Lines, parsing and token/line trap
Transfer a retry to invalid minutes: what refreshes?
Fresh variation: Use padded names and " +12 ". Explain the invariant that transfers and what changes.
Assessor key: Read a new line/value on each retry; a stale invalid value makes no progress.

## B1-15-6: Input lines / Diagnose the design
Prerequisite: Lines, parsing and token/line trap
A rejection increments accepted count but valid tests pass. Why is it wrong?
Fresh variation: Use padded names and " +12 ". Identify a design weakness despite passing output.
Assessor key: Invalid attempts must change neither required-record progress nor totals.

## B1-16-1: Output and comments / Why this, not that
Prerequisite: Formatting, locale, escapes/text blocks and comments
Why printf for an exact two-decimal report?
Fresh variation: Use average 7.5 with two decimals. Name the deciding property and when the choice flips.
Assessor key: Formatting states the contract; Locale.ROOT stabilises the dot.

## B1-16-2: Output and comments / Break the choice
Prerequisite: Formatting, locale, escapes/text blocks and comments
When does %d fail for a double?
Fresh variation: Use average 7.5 with two decimals. Find a counterexample to the old assumption.
Assessor key: It needs an integral argument; use a floating conversion such as %.2f.

## B1-16-3: Output and comments / Consequence
Prerequisite: Formatting, locale, escapes/text blocks and comments
Remove a required line ending. What changes?
Fresh variation: Use average 7.5 with two decimals. Predict removal of one protective step.
Assessor key: Output lines join and violate the transcript.

## B1-16-4: Output and comments / Trade-off defence
Prerequisite: Formatting, locale, escapes/text blocks and comments
Defend a bound comment rather than assignment narration.
Fresh variation: Use average 7.5 with two decimals. Defend the choice against its plausible alternative.
Assessor key: The reason/invariant helps readers; obvious narration adds noise.

## B1-16-5: Output and comments / Transfer
Prerequisite: Formatting, locale, escapes/text blocks and comments
Transfer quote/newline requirements into literal text.
Fresh variation: Use average 7.5 with two decimals. Explain the invariant that transfers and what changes.
Assessor key: Use escaped quote/newline; text blocks have defined multiline indentation behavior.

## B1-16-6: Output and comments / Diagnose the design
Prerequisite: Formatting, locale, escapes/text blocks and comments
Output changes with locale after passing locally. What is weak?
Fresh variation: Use average 7.5 with two decimals. Identify a design weakness despite passing output.
Assessor key: Machine defaults are hidden assumptions; use explicit locale and exact tests.

## B1-17-1: If and String selection / Why this, not that
Prerequisite: Ordered branches, equals, scope and dangling else
Why equals rather than == for command text?
Fresh variation: Use equal content in distinct String references. Name the deciding property and when the choice flips.
Assessor key: Content is required; == compares reference identity.

## B1-17-2: If and String selection / Break the choice
Prerequisite: Ordered branches, equals, scope and dangling else
When can missing braces change else ownership?
Fresh variation: Use equal content in distinct String references. Find a counterexample to the old assumption.
Assessor key: Else binds to the nearest unmatched if, not visual indentation.

## B1-17-3: If and String selection / Consequence
Prerequisite: Ordered branches, equals, scope and dangling else
Remove validation return/else protecting arithmetic. What can fail?
Fresh variation: Use equal content in distinct String references. Predict removal of one protective step.
Assessor key: Invalid values can fall through into valid-only calculation/output.

## B1-17-4: If and String selection / Trade-off defence
Prerequisite: Ordered branches, equals, scope and dangling else
Defend flattening ordered validation.
Fresh variation: Use equal content in distinct String references. Defend the choice against its plausible alternative.
Assessor key: One explicit priority path can be clearer than deeply nested branches.

## B1-17-5: If and String selection / Transfer
Prerequisite: Ordered branches, equals, scope and dangling else
Transfer name comparison to menu commands.
Fresh variation: Use equal content in distinct String references. Explain the invariant that transfers and what changes.
Assessor key: Compare content and define each intended path with clear scope.

## B1-17-6: If and String selection / Diagnose the design
Prerequisite: Ordered branches, equals, scope and dangling else
Independent ifs print mutually exclusive messages. Why redesign?
Fresh variation: Use equal content in distinct String references. Identify a design weakness despite passing output.
Assessor key: Overlapping predicates can print several messages; use an ordered chain or appropriate switch.

## B1-18-1: Switch forms / Why this, not that
Prerequisite: Fall-through, arrow actions and yield
Why arrow actions for independent choices?
Fresh variation: Use choice 2 and a multi-statement result block. Name the deciding property and when the choice flips.
Assessor key: They prevent accidental fall-through; classic sharing can be intentional and documented.

## B1-18-2: Switch forms / Break the choice
Prerequisite: Fall-through, arrow actions and yield
Find a missing-break case printing the next case.
Fresh variation: Use choice 2 and a multi-statement result block. Find a counterexample to the old assumption.
Assessor key: Classic case 1 can continue through case 2 until an exit.

## B1-18-3: Switch forms / Consequence
Prerequisite: Fall-through, arrow actions and yield
Remove yield from a result block. What fails?
Fresh variation: Use choice 2 and a multi-statement result block. Predict removal of one protective step.
Assessor key: A required result path must produce a value; yield supplies it.

## B1-18-4: Switch forms / Trade-off defence
Prerequisite: Fall-through, arrow actions and yield
Defend if/else for ranges against switch everywhere.
Fresh variation: Use choice 2 and a multi-statement result block. Defend the choice against its plausible alternative.
Assessor key: Simple switch selects discrete cases; inequalities may be clearer as predicates.

## B1-18-5: Switch forms / Transfer
Prerequisite: Fall-through, arrow actions and yield
Transfer action selection to a label-valued switch.
Fresh variation: Use choice 2 and a multi-statement result block. Explain the invariant that transfers and what changes.
Assessor key: An expression produces an assigned/returned result rather than only actions.

## B1-18-6: Switch forms / Diagnose the design
Prerequisite: Fall-through, arrow actions and yield
A menu uses undocumented fall-through for totals. What is weak?
Fresh variation: Use choice 2 and a multi-statement result block. Identify a design weakness despite passing output.
Assessor key: Hidden case coupling obscures state changes; make shared intent explicit.

## B1-19-1: Work counts / Why this, not that
Prerequisite: Bodies/tests/updates and changed nested bounds
Why differ two sequential n-loops from n-by-n nesting?
Fresh variation: Double n=3 to 6, then use a triangular bound. Name the deciding property and when the choice flips.
Assessor key: Sequential bodies total 2n; nesting repeats n visits for each of n outer values.

## B1-19-2: Work counts / Break the choice
Prerequisite: Bodies/tests/updates and changed nested bounds
When is n*n not the nested body count?
Fresh variation: Double n=3 to 6, then use a triangular bound. Find a counterexample to the old assumption.
Assessor key: Changing/triangular bounds or early exits change reached paths.

## B1-19-3: Work counts / Consequence
Prerequisite: Bodies/tests/updates and changed nested bounds
Remove a final false test from a completed loop count. What is missed?
Fresh variation: Double n=3 to 6, then use a triangular bound. Predict removal of one protective step.
Assessor key: The condition determining exit is reached without entering the body.

## B1-19-4: Work counts / Trade-off defence
Prerequisite: Bodies/tests/updates and changed nested bounds
Defend separating body visits, comparisons and updates.
Fresh variation: Double n=3 to 6, then use a triangular bound. Defend the choice against its plausible alternative.
Assessor key: They are distinct operations with different counts.

## B1-19-5: Work counts / Transfer
Prerequisite: Bodies/tests/updates and changed nested bounds
Transfer the taught counts to n=6.
Fresh variation: Double n=3 to 6, then use a triangular bound. Explain the invariant that transfers and what changes.
Assessor key: Sequential bodies/tests are 12/14; fixed nested bodies/tests are 36/49 including both conditions.

## B1-19-6: Work counts / Diagnose the design
Prerequisite: Bodies/tests/updates and changed nested bounds
A chart gives every nested loop one cost without reading its bounds. Why is it weak?
Fresh variation: Double n=3 to 6, then use a triangular bound. Identify a design weakness despite passing output.
Assessor key: Inspect fixed/triangular/exit paths; formal notation belongs later.

## B1-20-1: Git snapshots / Why this, not that
Prerequisite: Working/index/history, ignores and meaningful commits
Why inspect staged diff rather than only working text?
Fresh variation: Stage B, save C, then commit. Name the deciding property and when the choice flips.
Assessor key: A commit uses index contents; a later working edit can remain outside it.

## B1-20-2: Git snapshots / Break the choice
Prerequisite: Working/index/history, ignores and meaningful commits
Break save=commit with a concrete case.
Fresh variation: Stage B, save C, then commit. Find a counterexample to the old assumption.
Assessor key: Saving without add/commit changes the file but not history.

## B1-20-3: Git snapshots / Consequence
Prerequisite: Working/index/history, ignores and meaningful commits
Remove class-file tracking discipline. What may enter history?
Fresh variation: Stage B, save C, then commit. Predict removal of one protective step.
Assessor key: Generated output may be selected; ignore it and inspect/correct named tracking.

## B1-20-4: Git snapshots / Trade-off defence
Prerequisite: Working/index/history, ignores and meaningful commits
Defend meaningful source/evidence commits over one unexplained upload.
Fresh variation: Stage B, save C, then commit. Defend the choice against its plausible alternative.
Assessor key: Tested inspected milestones reveal intent and aid review/recovery.

## B1-20-5: Git snapshots / Transfer
Prerequisite: Working/index/history, ignores and meaningful commits
Transfer edit-after-add to a fresh message.
Fresh variation: Stage B, save C, then commit. Explain the invariant that transfers and what changes.
Assessor key: The earlier staged message is committed; the newer working message awaits restaging.

## B1-20-6: Git snapshots / Diagnose the design
Prerequisite: Working/index/history, ignores and meaningful commits
Many empty commits exist without explanations. Why is the history weak?
Fresh variation: Stage B, save C, then commit. Identify a design weakness despite passing output.
Assessor key: Raw count cannot prove a useful habit; inspect meaningful snapshots and tests.

## B1-21-1: Remote sharing / Why this, not that
Prerequisite: Origin/stale refs, push/fetch/pull and preservation
Why build a fresh clone after checking remote IDs?
Fresh variation: Commit without push, then fetch in receiver. Name the deciding property and when the choice flips.
Assessor key: Git transports source/history, not Java builds; compile the received version.

## B1-21-2: Remote sharing / Break the choice
Prerequisite: Origin/stale refs, push/fetch/pull and preservation
Break clean status=server sync with a concrete case.
Fresh variation: Commit without push, then fetch in receiver. Find a counterexample to the old assumption.
Assessor key: Another clone pushed since the last fetch; cached origin/main can be stale.

## B1-21-3: Remote sharing / Consequence
Prerequisite: Origin/stale refs, push/fetch/pull and preservation
Remove commit before push of a saved edit. What arrives?
Fresh variation: Commit without push, then fetch in receiver. Predict removal of one protective step.
Assessor key: Only existing commits; the uncommitted saved edit is not transferred.

## B1-21-4: Remote sharing / Trade-off defence
Prerequisite: Origin/stale refs, push/fetch/pull and preservation
Defend ff-only refusal against forcing divergent work.
Fresh variation: Commit without push, then fetch in receiver. Defend the choice against its plausible alternative.
Assessor key: Refusal preserves both histories for inspection; force can overwrite intended work.

## B1-21-5: Remote sharing / Transfer
Prerequisite: Origin/stale refs, push/fetch/pull and preservation
Transfer local rehearsal to hosted sharing: what extra evidence?
Fresh variation: Commit without push, then fetch in receiver. Explain the invariant that transfers and what changes.
Assessor key: Actual account/owner/access, shared source/ID and an authenticated receiving build/round trip.

## B1-21-6: Remote sharing / Diagnose the design
Prerequisite: Origin/stale refs, push/fetch/pull and preservation
Local output passes and origin exists but no hosted inspection. Why is that incomplete?
Fresh variation: Commit without push, then fetch in receiver. Identify a design weakness despite passing output.
Assessor key: The nickname may point anywhere; verify actual destination and received commits.
