# IntelliJ missions and theme verification

20 November 2026.

The current website contains 46 visible practice missions: a warm-up and main
task for every delivered unit. Twenty new Java starters have 68 published test
cases and a supplied process checker. Three other warm-ups practise local Git,
receiving source and real debugger states. Main missions expose the existing
independent tasks at their relevant lesson steps. Each card asks learners to
write or repair code, run required cases and explain one decision. Hints and
remixes support another attempt without replacing independent gate evidence.

Mission drafts, notes, sample outputs and self-reported completion use the
existing progress backup. Old backups default to empty mission records. Imports
validate the records and allow up to 2 MB, so substantial notes can be exported
and imported. Light/dark theme follows system appearance initially and saves an
explicit learner preference. Teaching models, code, forms and dialogs have dark
surfaces; mobile layout and reduced-motion preferences are supported.

Validation completed:

- **116 mission content/Java/download checks passed on JDK 21.** All 20 reference
  programs passed their 68 published cases. All incomplete/faulty starters were
  rejected. The checker stopped endless loops and excessive output with bounded
  diagnostics. The portable starter pack matches its source and contains no
  reference solutions. The optional Unit 02 compiler-fault file does not break
  the initial imported project.
- **1,585 full browser regression checks passed**, with no uncaught browser
  exceptions. This exercises the existing lessons, models, review/progress,
  import/export, responsive layout and generated offline course.
- **28 focused mission/theme browser checks passed** for task placement,
  navigation, drafts, output feedback, completed practice, reload, export/import,
  malformed and large backups, legacy backups, system appearance, saved theme,
  inline-code contrast, phone layout and networking-disabled offline use.
- The current site matches the renderer. Local assets/downloads/routes exist,
  IDs are unique, JavaScript/Python syntax is valid, and offline files match the
  published site apart from the intended offline-download link change. Pilot
  rounds 01 and 02 still match their original file fingerprints.
- Desktop and phone screenshots were visually reviewed in both themes. QA
  images and logs are under `tmp/qa`.
- The existing CheckAlgorithms timeout was corrected from two to ten seconds
  to match its diagnostic message. Its reference passed all twelve bounded
  algorithm groups on JDK 21, and refreshed downloads contain the correction.

Run the focused checks with:

    python scripts/verify_missions.py
    node scripts/check-browser.mjs --missions-only

Run the existing complete browser regression with:

    node scripts/check-browser.mjs

It needs the current offline ZIP extracted under `tmp/qa/offline`; the standard
`python scripts/verify.py` also performs that extraction and now includes the
mission Java suite. The older full Java regression was not completed for this
change; its historical totals in VERIFICATION.md do not include the new sources.
The new Java exercises were independently verified as described above.

Java code runs in the learner's local JDK/IntelliJ, not in the browser. Practice
records are self-reported and do not certify mastery. No learner pilot outcomes
were collected, and preserved pilot packs precede this update. The new mission
workbook complements the existing lesson PDFs.
