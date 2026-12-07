# Block 1 first beginner round

Prepared for collection. No learners enrolled or observations collected.
This run sheet follows the delivered pilot protocol; it adds no numbered unit or mastery claim.

## Prepare the round

Choose an observer and representative beginners, ideally five to ten if available. Use learner IDs and record programming, typing, file and device familiarity. Agree an observation date and keep an unsuccessful start or withdrawal visible.
Download the current offline ZIP and pilot tools ZIP. Keep the original offline ZIP beside your local manifest and cohort. Extract the entire course pack before opening index.html; install a supported JDK while connected. Keep all original attempts outside the published course folder.
The displayed course edition is a planning label. Freeze the actual pack contents with the supplied fingerprint tool. From the extracted pilot tools folder, using Python 3:

```text
python scripts/freeze_block1_pilot.py --pack PATH_TO_OFFLINE_ZIP --manifest-out round-01-manifest.json --cohort-out round-01-cohort.json --pilot-id block1-round-01
python scripts/freeze_block1_pilot.py --pack PATH_TO_OFFLINE_ZIP --check round-01-manifest.json
```

Replace PATH_TO_OFFLINE_ZIP with the saved file path; quote paths containing spaces. The tool starts an empty cohort with a fingerprint revision and the first-ten-unit scope. It does not enrol learners or create results. Use new output names; existing files and input files are preserved.
The fingerprint checks every file inside the ZIP, regardless of its outer filename or ZIP timestamp/order. It does not verify files edited after extraction: use a fresh extraction of the verified pack for each round. If content changes, preserve the old pack/manifest/cohort and freeze a new round before reassessing. Keep each round in a separate cohort file.

## Observe the taught route

Open index.html, then follow the routes below in order. Begin at #setup/thinking-first before installation. Observe predictions before runs or keys; let the learner attempt the guided and fresh work. Use the existing lesson hints as needed and log exactly what help was given.

| Unit | Delivered lesson | Route |
|---|---|---|
| 01 | Your first Java program | #setup |
| 02 | Output, statements & errors | #setup/output |
| 03 | Variables & assignment | #lesson |
| 04 | Arithmetic & integer division | #arithmetic |
| 05 | Types, names & conversions | #types |
| 06 | Keyboard input | #input |
| 07 | Comparisons & boolean expressions | #booleans |
| 08 | Decisions with if/else | #decisions |
| 09 | Boundaries & debugging | #boundaries |
| 10 | Your first independent checkpoint | #checkpoint |

At Unit 10 preserve KitTrace predictions, the PracticePlanner source and runs, the original AccessDecision failure/repair, and a separate CheckpointRecord.md for each attempt. Record writing, tracing and debugging separately; inspect a fresh change and explanation. Unit 10 is an interim checkpoint. Loops, methods, Git and the Unit 23 full gate follow in the next observed slice after barriers are addressed.

## Record an actual session

Copy learnerTemplate into learners only when a real learner starts. Keep its initial scopeUnits 1-10 and includesPrelude=true. Copy sessionTemplate for each measured interval and observationTemplate for each actual or scheduled observation. The template objects themselves are ignored by the analyser.
Fill start/end timestamps with offsets, learner active/break/waiting minutes, and separate teacher minutes. Unit 0 denotes thinking preparation. Split mixed activities into separate intervals; allocate group teacher time once. Keep original artifacts and record the unit/step, first wrong state, help, and measurement source in notes. Teacher-only review uses learnerPresent=false and zero learner minutes.
Completion records describe the attempted scope, not competency. Preserve supported work and withdrawals. Do not fill missing time with guessed values or turn absence into a zero-hour completion.

## Revisit without copying the first answer

Keep the earlier independent observation with its skill dimension, date, assessor and artifact. Schedule fresh +1/+7/+30-day work from that original independent completion; a scheduled future observation remains pending. Record the real date even if the review is late.
For level=retained, add baselineDimension, baselineDate and baselineArtifact referring to that earlier independent entry in this learner record, plus positive targetDelayDays (normally 1, 7 or 30). Use a different fresh artifact, an assessor and no substantial answer help. Retained skill entries reference the same skill. A general retention entry identifies the earlier skill being revisited. Immediate success or elapsed days alone do not establish retention. The analyser checks the linked date and declared delay; the assessor inspects the actual work.

## Review barriers and time

```text
python scripts/analyze_block1_pilot.py --input round-01-cohort.json --json-out round-01-summary.json --report-out round-01-summary.md
```

Use --as-of YYYY-MM-DD for a reproducible report cutoff; otherwise the tool uses today. Recorded sessions must have ended by the cutoff, and future outcomes stay pending. Older ordinary independent observations remain usable; existing retained labels need the baseline fields before analysis.
Read every supported/failed/pending attempt as well as the totals. The report preserves assessor, artifact, fresh-task, answer-help, permitted-documentation and delayed-baseline fields. These are declared evidence references, not verified files or an automated pass.
Locate repeated barriers before changing explanations, hints or task size. Keep the old attempt and revision, make the smallest justified correction in the shared source, and use an unseen equivalent task on the corrected round. Do not add drills without a reason.
Report learner and teacher demand separately. First-ten-unit results cannot be extrapolated to the 120-hour block. Extend through Units 11-23 only after reviewing the first slice; full gate, actual IDE/hosted Git, delayed transfer and programme-hour decisions remain required before Block 1 closure.
Collected cohorts, summaries and original artifacts remain local and are excluded from the published pilot-tools ZIP.
