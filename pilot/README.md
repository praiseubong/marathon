# Block 1 pilot records

Use the readiness and pilot guide and BLOCK1_PILOT.md. This is evidence collection,
not a new numbered lesson. The empty cohort template contains no observations.
Keep source, original traces, diagnostics, history and assessor records separately.

Start with BLOCK1_FIRST_ROUND.md. Freeze the actual offline pack with
scripts/freeze_block1_pilot.py and retain the pack beside its manifest. The tool
can prepare an empty cohort with a content fingerprint as courseRevision; a
displayed edition/date alone does not identify the delivered lesson contents.
It checks the saved pack, not changes made after extraction. Use a fresh
extraction of that verified pack and keep separate records for each revision.

The cohort file includes blank learnerTemplate, sessionTemplate and
observationTemplate objects. Copy learnerTemplate into learners, fill the null ID
and experience fields, and confirm the round's scope. Copy sessionTemplate into
that learner's sessions only for an actual measured interval, filling the null
fields. Copy observationTemplate into observations when recording a dated result
or a pending observation. The three template objects are ignored by the analyser;
only objects inside learners are observations. Never copy a synthetic QA fixture
as learner evidence.

Each learner object requires:

- id: a nonempty learner ID, unique in the cohort.
- priorExperience: a nonempty description of relevant programming/tool familiarity.
- scopeUnits: a unique ascending list of the units observed, from 1 to 23.
- includesPrelude: true if thinking-first preparation is in the declared scope.
- completedUnits: a unique list within scopeUnits; these are scope completion
  records, not mastery claims.
- preludeCompleted: true only when the declared thinking preparation is finished.
- sessions: a list of actual time records.
- observations: a list of assessment observations, which may be empty/pending.
- withdrawalReason: text or null; withdrawn learners remain visible in the report.

Each session requires id, unit (0 for declared thinking preparation), phase
(study/setup/attempt/recovery/retry/transfer), category
(teaching/dsa/questions/project/assessment), startedAt and endedAt (ISO timestamps
with explicit offsets), activeMinutes, breakMinutes, waitingMinutes and
teacherMinutes. Minute values are finite and nonnegative. Activity/break/waiting
must fit elapsed time. Teacher time is separate and may overlap study. Split mixed
activities into nonoverlapping sessions, with distinct IDs. A graded-project
session is refused because Block 1 has zero graded-project scope; ungraded console
practice belongs in dsa or teaching as appropriate. Include notes and artifact
paths as optional text. Missing elapsed minutes remain unclassified in the report.
For asynchronous teacher review, set learnerPresent to false with all learner
minute values zero. That interval contributes teacher demand without adding a
learner session or filling a missing unit's study log. Allocate shared teacher
time once across learners, rather than recording a full group interval for each.

Each observation requires dimension (writing/trace/debugging/reasoning/runtime/
ide/algorithms/git/retention), level (pending/not-yet/supported/independent/retained),
date (YYYY-MM-DD), assessor, artifact, freshTask and substantialHelp. Pending
observations may have null assessor/artifact. For independent or retained evidence,
record an actual assessor and artifact, a fresh task and no substantial answer help.
Allowed documentation at Apply is recorded separately in optional
permittedDocumentation. No observation or summary automatically closes Block 1.

For level=retained, baselineDimension, baselineDate and baselineArtifact must
reference an earlier independent observation in the same learner record. A skill
entry references that same skill; a general retention entry names the earlier
skill being revisited. targetDelayDays is a positive integer, normally 1, 7 or 30,
measured from that original independent completion. The actual date must meet
that delay and the retained artifact must differ from the baseline. A retained
label without these fields is refused; preserve the old record and supply the
actual baseline before analysis. Ordinary independent entries need no new fields.
Only a delayed retained entry clears the general retention evidence gap; an
immediate independent entry cannot do so. Artifact references remain claims for
an assessor to inspect; the analyser does not verify the files or certify mastery.

Run with Python 3 (standard library only):

    python scripts/analyze_block1_pilot.py --input pilot/block1-pilot-template.json

For real records, copy the template to your chosen local file and add learners.
Write local summaries to distinct new paths:

    python scripts/analyze_block1_pilot.py --input pilot/my-round.json --json-out pilot/my-summary.json --report-out pilot/my-summary.md

Output paths cannot overwrite the input and existing output files are refused.
The tool groups identical scopes and reports complete and partial learners
separately. It compares a completed full scope with the 120-hour planning reference;
it never extrapolates the first ten units or fills missing learners with zero.
The full programme's 480/1,440-hour reconciliation remains a separate review.

Use --as-of YYYY-MM-DD for a reproducible report cutoff, otherwise today is used.
Recorded sessions must have ended by that date; a future scheduled observation
uses level=pending until it actually happens. Reports retain all observation
levels, assessor/artifact/help fields and baseline/elapsed days for human review.
Never replace failed/supported attempts with a later result.

To freeze a round (output parents must exist; use distinct new output names):

    python scripts/freeze_block1_pilot.py --pack PATH_TO_OFFLINE_ZIP --manifest-out round-01-manifest.json --cohort-out round-01-cohort.json --pilot-id block1-round-01
    python scripts/freeze_block1_pilot.py --pack PATH_TO_OFFLINE_ZIP --check round-01-manifest.json

The publication ZIP uses an explicit allowlist of the supplied README, run sheet,
blank template and two tools. Actual cohorts, manifests, saved course packs and
reports are excluded even if stored under pilot/.
