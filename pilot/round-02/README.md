# Block 1 round 02: prepared, awaiting learners

Prepared 17 November 2026 after the specification-alignment corrections recorded in
BLOCK1_STATUS.md. Round 01 is preserved unchanged, as its README requires after a
course correction. No learners have used either round.

What changed since round 01:

- Units 01-02 are full lessons (how Java runs; IntelliJ, compiler errors and the debugger).
- The drill room (301 drills with real JDK 21 answers) and the build room (four weekly programs).
- Every exercise ends with a Git commit; Unit 01 sets Git up.
- The website shows the specification's hour categories.
- Checker time limits are 10 seconds per case (previously 2), so slow machines do not get false failures.

This folder contains the saved course pack, its content manifest and an empty cohort.
The cohort declares thinking preparation and Units 01-10. Use [the first-round run sheet](../BLOCK1_FIRST_ROUND.md)
and the pilot protocol. Note that Units 01-02 are now substantial lessons, so allow
more time for them than the round 01 plan assumed, and record that time.

From the workspace root, verify the saved pack:

```text
python scripts/freeze_block1_pilot.py --pack pilot/round-02/java-marathon-offline.zip --check pilot/round-02/course-manifest.json
```

Analyse actual records later:

```text
python scripts/analyze_block1_pilot.py --input pilot/round-02/cohort.json --json-out pilot/round-02/summary-01.json --report-out pilot/round-02/summary-01.md
```

Use distinct new report names on each review. Keep failed and supported attempts and
pending delayed observations. A prepared folder and passing author QA do not complete Block 1.
