# Algorithm design evidence

Keep Java source, this record and local Git history separately from browser backups.

For each algorithm, write its input/output contract, pseudocode, expected result,
state trace, a fact that stays true, reason it stops, actual output and help used.

1. Trace a fresh sum/count/average with ScanSummary. Include a boundary match,
   zero contribution and a fractional average. Explain why the divisor is positive.
2. Test minimum/maximum with all-negative, equal and mixed values, including every
   position for the winning value. Swap two new values using a temporary variable.
3. Explain overlap priority in FizzBuzz and eventLabel (4/6). Test 1, 4, 6, 12, 60.
4. Trace digits of 0, 10 and 9070. Predict digitSum/digitCount, including zero digits.
5. Explain 0!, 12!, and why 13! needs a long result. Predict before changing types.
6. Check primes 0, 1, 2, 49, 97 and 9973. Explain the square-bound comparison.
7. Trace GCD(18,12), (0,12) and (12,0). This task defines GCD(0,0) as 0.
8. Derive the numeric stair pattern for rows 0, 1, 3 and 6. Count marks, not lines.
9. Trace firstPair(3,3,6) and (6,6,12), plus empty dimensions and no match.
   Explain why break search differs from inner-loop break and switch break.
10. Count sequential/nested body visits and every final false test for n=0,3,6.
    Separate source statements, body visits, condition tests and elapsed time.
11. Build AlgorithmTasks from the requirement before opening its reference.
    Keep the first failure, first divergent state, repair and regression evidence.
    Run all twelve bounded checker groups; inspect actual loops and labelled exit.
12. Fresh changes, kept separately: factorial result becomes long for 13!;
    event divisors become 5/7 with labels Five/Seven/FiveSeven. Test 5,7,35 and 60.
    Trace a triangular inner bound before using the square-work model.
13. Save a tested Git milestone after each study part. Record help/reference use.
    Revisit after 1, 7 and 30 days; explain fresh inputs with the solution closed.

Teacher: assess planning, state reasoning, implementation and work counts separately.
Inspect actual loops, method calls and the labelled exit. A checker pass or browser
tick does not establish independent ownership. Recover the specific gap and retry.
