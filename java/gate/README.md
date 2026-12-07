# Block 1 full gate pack

Read Unit 23 at #block1-gate. Preparation bridges precede the unsupported gate.
Write the COMPLETE SessionAudit class/main in attempt/ from the English brief.
GateSignals and RetrySignals method wrappers are supplied infrastructure.
attempt/ is Form A, retry/ is fresh Form B. Keep solutions/ closed until comparison;
preserve the original first attempt, trace, compile diagnostics and test evidence.
faults/ contains deliberate noncompiling source: compile one named file at a time.
Never compile the entire pack together: some public class names repeat by folder.

Copy GateChecks.java and CheckGateSignals.java into your chosen working folder.
After writing: javac SessionAudit.java GateChecks.java ; java GateChecks sessions
After retry writing: javac ParcelAudit.java GateChecks.java ; java GateChecks parcels
Signals: javac GateSignals.java RetrySignals.java CheckGateSignals.java GateChecks.java
Then java GateChecks signals (attempt) or java GateChecks retry-signals (retry).
Compile the required signal class from your own attempt and the other supplied
wrapper only if needed by the harness; the checker only calls the selected route.
Run commands separately, continuing only after successful compilation.
Checkers launch fresh processes with ten-second limits and cap stdout/stderr.
They check behavior; source inspection and fresh observed work establish ownership.
The Java arrays/process infrastructure in checkers is supplied, not assessed writing.

Use Block1GateRecord.md for all observed dimensions and pending evidence.
Keep actual Java source, real .git history and this record backed up separately.
The browser stores self-reported completion/support/review; it is not a block pass.
No root Git init, hosted account creation or publication is performed by this pack.
Teacher guide/reasoning bank downloads are available from Unit 23/Downloads.
