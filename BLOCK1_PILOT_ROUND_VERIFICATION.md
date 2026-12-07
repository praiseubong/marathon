# Block 1 first-round preparation verification

15 November 2026. The user confirmed that no learners have tried the lessons.
This continuation prepares collection and corrects evidence-tool gaps. It does
not supply learner observations or close Block 1.

## Delivered

- `pilot/BLOCK1_FIRST_ROUND.md` derives Units 01-10 and their routes from the
  shared course source. It starts at thinking preparation and follows the
  existing hints, original attempts, interim checkpoint and delayed work.
- `scripts/freeze_block1_pilot.py` fingerprints the actual expanded contents of
  the supplied offline ZIP. Repacking the same files in a different order or with
  different outer timestamps/name preserves the revision. Added, missing or
  changed files are detected. Noncanonical paths, duplicates and symlinks are
  refused without extraction. The tool preserves existing inputs and outputs.
- `pilot/round-01/` holds the saved offline pack, verified manifest and empty
  cohort. Its course revision is
  `block1-sha256:02a63820e82a12da4362d46fb39f3fb2eaf551d870c142db1bb5f8a5ca968fbe`.
  The declared scope is thinking preparation plus Units 01-10. There are no
  learners, sessions, results or enrolments.
- Retained observations now need an earlier independent skill/date/artifact in
  the same learner record, a positive declared delay, an assessor and different
  fresh work without substantial answer help. Same-day, early, supported-baseline
  and future outcome claims are rejected. Scheduled outcomes remain pending.
  Ordinary independent records remain compatible; older retained labels need
  actual baseline fields before analysis. Input records are preserved.
- JSON and Markdown reports retain assessor/artifact/help/documentation fields,
  all attempt levels, declared baseline and actual elapsed days. The report cutoff
  defaults to today or can be supplied with `--as-of`. Future-ended time records
  are rejected. A declared artifact still needs human inspection.
- The teacher/download cards link the run sheet and upgraded tools. The offline
  pack includes them. Explicit publication allowlists exclude local cohorts,
  manifests, saved snapshots and generated reports. Portable extracted tools
  work with Python's standard library and their supplied blank template.

The fingerprint checks the saved ZIP, not edits made after extraction. Use a
fresh extraction of the verified pack and preserve separate rounds/revisions.
Elapsed days and matching output do not establish learner retention or ownership.
No tool awards a pass, reconciles hours, or substitutes for the required assessor.

## Current verification

- 1,805 content, route, archive and existing synthetic analyser checks passed.
- 49 new revision, retention, report, cutoff, preservation and portable-tool
  regression checks passed. Fixtures are synthetic QA and are not learner data.
- 15 focused Chromium browser checks passed with no uncaught browser errors,
  covering mobile/desktop preparation, five pilot downloads, restored later-unit
  navigation, unchanged gate progress and a real local tools download. The final
  mobile download screenshot was visually checked and fits without horizontal
  overflow.

Restricted Chromium attempts stalled at `Page.enable` before loading the course.
An approved run with broader process access passed the focused suite. Browser QA
uses a separate local profile for each process; the user's browser is unaffected.

No Java source or PDF source changed; the build reused existing PDFs. The previous
4,109 Java/content/download checks across 129 JDK 21 sources, including Unit 18
local Git/recovery, and 1,517 full browser checks remain historical baselines.
This continuation does not claim another full Java run, full browser run or PDF
layout review. Current archives retain the previously verified Java source bytes.

## Reproduce

```text
python -c "import sys; sys.path.insert(0, 'scripts'); from build import main; main(pdf_units=set())"
python scripts/verify_pilot.py
python scripts/verify_pilot_evidence.py
node scripts/check-browser.mjs --pilot-only
python scripts/freeze_block1_pilot.py --pack pilot/round-01/java-marathon-offline.zip --check pilot/round-01/course-manifest.json
```

Evidence: `tmp/qa/verify-pilot-round.log`, `pilot-results.json`,
`verify-pilot-evidence.log`, `pilot-evidence-results.json`,
`browser-pilot-round-focused.log`, `browser-pilot-results.json` and
`pilot-downloads-mobile.png`. Frozen round outputs remain local even after rebuild.

Next: observe real beginners, preserve failures/help, measure learner and teacher
time, correct repeated barriers and collect fresh delayed work. Extend through the
full Unit 23 gate, actual IDE/hosted Git and human workload/acceptance review.
Block 1 remains open. No Block 2 work or new numbered unit was added.
