**Java Marathon implementation plan**

First-round continuation, 15 November 2026: the user confirmed no learner trials.
The first-ten-unit run sheet, saved offline pack, content fingerprint and empty
cohort are prepared. Retained observations now require an earlier independent
baseline and genuinely delayed fresh work, with assistance/artifacts preserved in
reports. Phase 4 still requires actual beginners, observed barriers, corrections,
fresh transfer and measured learner/teacher time. See
BLOCK1_PILOT_ROUND_VERIFICATION.md and pilot/BLOCK1_FIRST_ROUND.md.

Implementation status, 15 November 2026: Units 01-23 learning and assessment materials are delivered within Stage 1, Block 1. Unit 23 is assessment ready; observed learner gate evidence remains outstanding. Units 01-02 provide setup and output guides. Units 03-09 cover variables, arithmetic, types, keyboard input, comparisons, decisions, boundaries and debugging. Unit 10 is an independent reading, writing and debugging checkpoint with recovery guidance. Unit 11 introduces repetition with while; Unit 12 introduces counted loops with for; Unit 13 adds input loops, sentinels, numeric retries and do/while; Unit 14 adds nested loops, counter scope, break and continue; Unit 15 introduces real debugger investigations. The initial ten-unit content milestone is delivered and has been extended by four loop lessons, a debugger lesson and basic methods.

Each lesson has gradual explanations, runnable examples, independent practice, references, progress/reviews and matching PDF notes. Units 11 and 12 each have ten steps and an 18-page PDF. Unit 12 adds a model that separates header setup, tests, body execution and updates, explains counter scope, and introduces a weekly savings schedule. Its twelve-case checker exercises weekly output, final totals and validation priority, using a separate Java process and a two-second limit per case. Teachers must also inspect the use of for and request an explanation and fresh change.

All delivered units are linked, and the Java and offline packs include the new material. Twenty-one lesson/checkpoint progress records share one backup; older backups remain readable with absent units incomplete. Unit 13 includes a fresh-input trace, three complete examples, an independent practice log, a twelve-case checker and a 20-page PDF. Its exercises distinguish zero data, rejected inputs and a stopping signal, and test a changed sentinel. Unit 14 includes a two-counter trace, three complete examples, an independent seating task with a twelve-case checker and a 17-page PDF. Unit 15 includes a verified JDK 21 jdb walkthrough, a paused-state model, an independent subtotal repair and a written evidence record. Unit 16 adds ten steps on declarations and calls, typed arguments, local scope, int value copying, void output and int/boolean returns. Its interactive call trace, three runnable examples, WorkshopCost starter/reference, helper checks and twelve console cases, MethodsRecord and printable notes are delivered. Unit 17 delivers a complete integrated console lesson with a reading log built in milestones, an independent workshop sales log, a twelve-sequence checker, a state/input model, a supplied real-debugger input launcher and a written project record. Unit 18, Save meaningful versions with Git, is delivered with ten steps, a working/staged/committed snapshot model, an independent three-commit task, a separate Java starter and GitRecord, local root/identity checks, ignore rules, history inspection and matching printable notes. Unit 19 delivers readable updates and menu choices: comments, final locals, compound updates, prefix/postfix reading, ternary grouping, classic and arrow switch, switch values and yield. Its independent TicketMenu, model, sixteen-page notes, practice/evidence and seventeen-record progress backup are connected. The language and algorithm-prerequisite audit is recorded in BLOCK1_LANGUAGE_AUDIT.md. Unit 20 delivers twelve steps on primitive/literal details, precision, UTF-16/null, output and input hazards, basic bits, large formatted reports and a fresh bound. Its seven Java examples, independent StockReport, checker/evidence, bit model, twenty-page notes and eighteenth progress record are connected. Unit 21 delivers fourteen steps on bounded algorithm design, state/progress, numeric algorithms, patterns, labelled exits and work counts. Twelve worked sources, twelve independent methods, a bounded twelve-group checker, AlgorithmsRecord, model, twenty-seven-page notes and nineteenth progress record are connected. Unit 22 delivers twelve-step remote sharing, real offline rehearsal plus hosted setup, two-way builds, focused recovery, a ref model, printable notes and twentieth progress record. Unit 23 delivers seventeen steps, runtime/IDE/subtraction-GCD prerequisite preparation, full complete-program/tracing/repair/reasoning/hosted assessment, equivalent fresh retry, targeted recovery, a 126-item six-form bank, separate learner/assessor PDFs and the twenty-first compatible progress record. Next is actual observed gate/retry, hosted/IDE, delayed transfer and beginner-pilot/workload evidence. See BLOCK1_STATUS.md for the remaining language inventory, Git practice, full gate and workload reconciliation. Phase 4 beginner-pilot evidence, the rest of Block 1 including observed remote Git evidence and outstanding assessment requirements, the block's full mastery gate, later stages and the full programme hour reconciliation remain outstanding.

Quality review, 14 November 2026: Unit 18's local workflow and recovery are verified; the sixteen-page notes and early Git entry point are delivered. The original required mastery levels remain in force. BLOCK1_ACCEPTANCE.md records the remaining block acceptance work; UNIT18_VERIFICATION.md records the current focused evidence. The primitive/output topics are now delivered in Unit 20; observed remote-sharing and full-gate evidence remain required work; Unit 21 now covers the audited bounded algorithms and labelled exits.

Prepared 9 November 2026. This plan applies the approved curriculum review to a course for absolute beginners who will mostly study independently, with occasional teacher support. The status above records completed work; later phases below remain proposed work.

**Build a website as the main course, with PDF notes and Java practice downloads from the same source.**

The website should contain the complete required learning experience: explanations, code reading, worked examples, practice, staged hints, feedback, revision, projects and progress records. PDFs should provide complete printable lesson notes, worked traces, worksheets and checklists. Downloadable Java projects should provide runnable examples, exercises and tests. PDFs cannot reproduce interactive tracing or execute code, so the offline package must also include HTML lessons and practice files.

Maintain one authoritative content source. Generate the website, printable notes and downloadable packs from that source so fixes propagate consistently. Do not author and maintain a separate PDF curriculum.

**The core learner journey is learn, predict, practise, check, explain and revisit.**

A learner should see the next appropriate lesson, its prerequisites and its expected outcome. They study a worked example, predict what code will do, complete a guided task, attempt a fresh task, check the result, explain their reasoning and schedule a later review. When they struggle, the lesson offers a relevant hint or prerequisite refresher. Looking at a solution does not count as independent mastery.

The first version should make this journey work without requiring an account or continuous connectivity. Java programs run locally using the course's supported JDK and editor setup. Browser quizzes and trace activities complement real coding; they do not replace it.

**Use the approved review to consolidate the curriculum before generating lessons at scale.**

The required route centres on programming foundations, Java, code reading, problem solving, testing, Git, SQL, HTTP, backend application development, delivery and professional communication. Keep broader subjects such as a full JavaFX project, a second complete enterprise implementation and deeper reactive programming visible as extension candidates. Record their final status explicitly when consolidating the master syllabus rather than silently deleting them or including them in required-hour promises.

The existing 1,440 hours remain a planning reference until the required scope and revised allocations are reconciled. Stage 1 retains a provisional 480-hour budget. Study units are not automatically calendar days; publish estimated study time and prerequisite order, then revise estimates from the pilot.

**Phase 1 produces the curriculum source of truth.**

Deliverables:

- A consolidated master curriculum with required, supporting and extension status recorded for each topic.
- Revised specifications for the four Stage 1 blocks.
- A concept ledger linking each concept to its introduction, guided practice, independent assessment and later review.
- A dependency map distinguishing knowledge learners must already possess from supplied scaffolding that is explicitly explained.
- A project and exercise map showing where every required skill is taught before it is assessed.
- A reconciled hour budget with separate student study time and teacher review time.
- A competency rubric, diagnostic exercises and targeted recovery routes.
- A small editorial guide for naming, explanations, code layout, error feedback and reference solutions.

Apply the known corrections: basic methods before method-based exercises; basic persistence before Project 1; one consistent complexity sequence; debugger basics in Block 1; tests early enough to support object exercises; no mandatory abstract class where the project has no reason for one; realistic structure-implementation scope; protected correction time.

Acceptance: each required exercise has taught prerequisites, every required project feature has a teaching location, allocations reconcile, and mastery criteria describe observable student behaviour.

**Phase 2 builds a complete course slice and the reusable website components.**

Implement the course home, curriculum map, block overview and lesson page. Include clear navigation, readable code with a copy button, downloadable files, progressive hints, answer explanations and a lesson checklist. Use one complete sample lesson to verify the whole journey before applying the template to more lessons.

The sample should cover a narrow concept such as variables and assignment, with explicitly linked prerequisite material for running a program and displaying output. It must include a working Java example, state trace, guided completion task, independent variation, feedback and a review exercise.

Add these initial course areas:

| Area | Required behaviour |
|---|---|
| Start here | Readiness checklist, supported setup, first-run verification and common setup fixes. |
| Curriculum | Blocks, prerequisites, outcomes, expected effort and required versus extension labels. |
| Lessons | Complete explanations and the learn/practise/check/revisit sequence. |
| Practice | Code reading, debugging and coding tasks, filtered by prerequisites already studied. |
| Projects | Brief, acceptance criteria, milestones, submission checklist and assessment rubric. |
| Revision | Due review tasks, previous errors and links to relevant prerequisite refreshers. |
| Downloads | PDF notes, offline HTML packs, example code, exercise starters and tests. |
| Teacher guide | Common misconceptions, marking guidance, review prompts and reference solutions. |

The first version uses a static website with lightweight interactive components. The delivered implementation uses a Python generator, structured JSON lesson content and browser JavaScript, so the website requires no runtime dependencies or package installation. Shared content generates both HTML and PDF notes. Keep learner-facing pages free of unnecessary implementation details.

Acceptance: the sample is usable on a phone and laptop, keyboard navigation works, code remains legible, downloads match the lesson, and the worked example runs on the pinned Java environment.

**Phase 3 produces the first ten learning units.**

These are learning units, not a promise that each takes one day. Their scope and duration should be checked in the pilot.

| Unit | Main outcome |
|---|---|
| 1 | Understand the course workflow, complete setup and run a first Java program. |
| 2 | Change displayed output, understand basic statements and fix a simple compiler error. |
| 3 | Declare and update variables, and trace changing values. |
| 4 | Evaluate arithmetic expressions, including integer division and precedence. |
| 5 | Choose basic types and names, and recognise a small set of conversion hazards. |
| 6 | Read simple keyboard input using explained starter code. |
| 7 | Evaluate comparisons and boolean expressions. |
| 8 | Use if/else to implement a decision from a written requirement. |
| 9 | Test decision boundaries and diagnose incorrect conditions. |
| 10 | Complete a cumulative code-reading task and a small independent program, then correct identified weaknesses. |

Later Block 1 units introduce loops, debugger use with changing state, basic methods, scope and an integrated console program. Version control grows with the work: introduce saving a meaningful change early, then add remote-sharing steps when students can manage the local workflow.

Each lesson pack includes:

1. Outcome, prerequisites and a short readiness check.
2. Plain-language explanation and a worked example.
3. Exact files, setup steps, run commands and expected results.
4. Execution trace or state diagram where relevant.
5. Guided completion exercise.
6. Independent variation with clear acceptance criteria.
7. Staged hints and common-error feedback.
8. Runnable checks and a reference solution with reasoning.
9. A requirement change or debugging task.
10. A brief explanation prompt and delayed review task.

Worked examples can be visible during initial learning. Solutions to independent tasks should be deliberately revealed after an attempt; the next task then checks independent performance again. Client-side reveal controls are learning aids, not secure exam protection.

Acceptance: examples compile, outputs match, tests cover meaningful boundaries, no exercise introduces an unexplained required concept, and the lesson can be followed without the author present.

**Phase 4 pilots the ten units and revises them using student evidence.**

Use a small group of representative beginners, ideally around five to ten if available. Record active study time, setup failures, independent-task results, hints used, repeated misconceptions and retention on a fresh task approximately a week later. Collect where the explanation became unclear as well as whether the final answer was correct.

Use the findings to adjust lesson size, explanations, hints, practice difficulty, review intervals and hour estimates. Do not use page views or completed-question counts as evidence of understanding. Do not increase drill volume automatically when learners need more explanation or feedback.

Acceptance: remaining barriers are identified and addressed; teacher-support demand is measured; the time budget is updated from observed work; and students have demonstrated fresh-task performance rather than only repeated a visible example.

**Phase 5 completes Stage 1 in reviewed batches.**

Produce the remainder of Block 1, then Blocks 2, 3 and 4 using the corrected lesson format. Build the practice bank alongside the lessons so every task has an actual prerequisite location. Reuse a small number of familiar application domains while also including unfamiliar contexts in independent assessments.

Preserve the revised progression:

- Block 1: execution, values, decisions, loops, basic methods and debugging.
- Block 2: decomposition, arrays, strings, references, searching, basic complexity, selected sorting and recursion.
- Block 3: objects, valid state, composition, interfaces, polymorphism, appropriate inheritance, equality, exceptions and tests.
- Block 4: generics, collection choices, representative structure implementations, persistence and the independent console project.

Code-reading tasks advance from snippets to methods, objects and multiple files. Require students to locate behaviour, explain data flow, identify side effects, modify a requirement and verify the change.

Acceptance: each block has independent assessments, equivalent retry tasks, review material, a functioning download pack and a teacher guide. The Stage 1 project must build and run, meet its required behaviours, include meaningful tests and be explainable by its author.

**Phase 6 expands the professional route and adds platform features only when needed.**

Develop the later Java, data, backend, delivery and interview material against the consolidated curriculum. Introduce unfamiliar-codebase work, collaboration and operational debugging as assessed activities. Keep extension material visibly separate from the required learning route.

Cross-device accounts, teacher dashboards, submissions, cohort reports and server-side assessments can follow once the pilot establishes the need and support capacity. A hosted Java runner is a separate infrastructure project requiring isolated execution, resource limits and maintenance. It is not required for the initial course and should not delay the learning materials.

Acceptance: later project requirements are taught and tested, the workload remains reconciled, and completion claims reflect demonstrated competencies.

**Offline access and progress need explicit behaviour.**

Design for reading lessons on a phone and coding on a laptop. Do not make video the only explanation or require large downloads for ordinary reading. Provide searchable text, compressed optional media and printable notes.

Offer offline lesson packs that contain the necessary HTML, supporting assets and Java files. Website offline caching can help after a student has downloaded or visited the relevant material, but first access still requires obtaining the content. PDF notes complement the offline pack; they are not the complete coding environment.

Store initial progress in the current browser and provide export/import backup. Explain that clearing browser storage can remove local progress and that this is not automatic cross-device synchronisation. Let students use the materials without entering unnecessary personal information.

Track lesson completion separately from competency evidence. Suggested competency states are not yet demonstrated, with support, independent, and retained/transferable. Review schedules should use completed study work and actual dates rather than assume every learner studies daily.

**Teacher support should focus on judgment and ownership.**

Automated checks provide fast feedback on observable behaviour. They cannot establish all design qualities or prove that the learner understands a submitted solution. Reserve occasional teacher time for recurring misconceptions, project design reviews and a short fresh change to a student's own code.

Provide a help-request format: intended behaviour, actual behaviour, exact error, smallest relevant code and what the learner already tried. Provide teachers with expected misconceptions and targeted recovery exercises so support is repeatable.

Treat AI as a source of explanations and staged hints during practice. Students should disclose substantial assistance on projects, and complete designated independent checks without generated solutions. Do not present automated AI grading as a replacement for project ownership checks.

**Verification is part of producing each batch.**

- Compile and run Java examples and exercise checks on the pinned JDK 21 setup; keep required beginner work free of preview features.
- Keep displayed code tied to runnable source files so examples and downloads do not drift.
- Check known normal, boundary and invalid cases appropriate to each exercise.
- Verify expected outputs and explanation accuracy; tests are evidence, not a proof that every behaviour is correct.
- Check concept prerequisites, links, downloads and revision labels.
- Review mobile layout, keyboard operation, contrast, code overflow and interactive trace accuracy.
- Render and inspect PDF output for readable code, unbroken tables and sensible page breaks.
- Test an offline pack with networking disabled, including its local file and asset links.
- Have a person complete representative lessons without author guidance.

**The first implementation milestone is a reviewable learning experience.**

The first milestone consists of the curriculum map, website shell, one complete interactive lesson, its matching PDF notes, offline HTML pack, Java examples, exercises, feedback and progress export. The next milestone is the first ten learning units ready for a beginner pilot. The rest of Stage 1 follows measured feedback from that pilot.

No fixed delivery date or shortened graduation promise is made before content-production capacity, student study hours and teacher review capacity are established. Work can still proceed immediately on the curriculum consolidation and the sample learning experience.

Block 1 continuation, 15 November 2026: thinking-first preparation, the 26-group concept ledger, beginner-pilot protocol, measured-time analyser and original/provisional hour comparison are delivered. Phase 4 remains awaiting actual representative-beginner observations, corrections, fresh transfer and measured learner/teacher time. No new numbered unit, hour allocation or Block 2 work was added. See BLOCK1_PILOT.md and BLOCK1_PILOT_VERIFICATION.md.

