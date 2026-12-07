# Block 1 round 01: prepared, awaiting learners

Prepared 15 November 2026. The user confirmed that no learner trials have taken
place. This folder contains a saved course pack, its content manifest and an empty
cohort. It contains no observations, enrolments or readiness results.

Use [the first-round run sheet](../BLOCK1_FIRST_ROUND.md) and the existing pilot
protocol before collecting records. The cohort declares thinking preparation and
Units 01-10 only. Keep the original ZIP, manifest and original attempts; use a
fresh extraction of this ZIP for the round.

From the workspace root, verify the saved pack:

```text
python scripts/freeze_block1_pilot.py --pack pilot/round-01/java-marathon-offline.zip --check pilot/round-01/course-manifest.json
```

The cohort's courseRevision matches the manifest. Analyse actual records later:

```text
python scripts/analyze_block1_pilot.py --input pilot/round-01/cohort.json --json-out pilot/round-01/summary-01.json --report-out pilot/round-01/summary-01.md
```

Use distinct new report names on each review; input records and existing reports
are preserved. Keep failed/supported attempts and pending delayed observations.
Collected results remain local and are excluded from published course/tool packs.
After a course correction, preserve this round and freeze a separate new revision.

The next step is an actual beginner observation followed by corrections based on
the evidence. A prepared folder and passing author QA do not complete Block 1.
