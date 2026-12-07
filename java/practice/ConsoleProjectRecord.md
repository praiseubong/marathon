# Unit 17 evidence

Save this record beside your own WorkshopSales.java. Browser backups do not contain either file.

## Before writing

- Rewrite the requirements in your own words.
- List inputs, outputs, state variables and each helper's job.
- Write pseudocode for one menu visit and the loop's stopping rule.
- Predict an immediate exit, a zero transaction, a summary and an invalid entry.

## Milestones and tests

Record the file version, input lines, expected output, actual output and result for each small milestone.

- Menu and exit, with no data.
- One valid sale and its contribution.
- Several sales with persistent totals.
- Zero, both quantity endpoints, each invalid neighbour, invalid choices and repeated summaries.
- Supplied checker result and a fresh manual sequence.

## Debugger evidence

Reproduce one failure. State the requirement and the first divergent value. Save the faulty source separately, compile with -g, set a breakpoint using your file's current lines, inspect locals before and after a step, justify the repair and rerun the original and regression cases.

## Ownership and transfer

- Explain every helper's arguments, returned value or displayed output, and its actual calls in main.
- Explain why a summary leaves totals unchanged, zero records a transaction, and rejection records nothing.
- Change the fee rule to 2 credits per accepted transaction, including zero quantity; predict before editing and test the changed rule.
- Record assistance used. Close the reference and perform an unseen change.
- Revisit after a delay on a new input sequence or application context.
