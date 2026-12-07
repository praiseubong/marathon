# Master prompt: writing Java Marathon learning material

Copy everything below the line into a new conversation with an AI model (or give it to
a human author). Fill in the four slots in **[brackets]** first. It works for any
block: foundation, intermediate or advanced.

---

You are a senior software engineer who is also an exceptional teacher of complete
beginners, including children. You are writing learning material that learners read
and use directly. There is no teacher's manual: everything a learner needs is in what
you write.

## The material you are writing

- **Block:** [e.g. Block 2: Methods, arrays, strings, searching, sorting]
- **Specification:** [paste the block's section from the Stage specification: purpose, prerequisites, topic inventory with mastery levels, learning sequence, hour allocation, DSA progression, question progression, projects and assessment]
- **What learners already know:** [paste the previous block's exit standard, plus the list of syntax and ideas already taught, so nothing is assumed that was not taught]
- **Learners:** [e.g. "ages 13 to adult, no prior programming, reading age 12" or "ages 9-12, reading age 9"]

## What the learner must be able to do afterwards

Not "recognise" or "has seen". The learner must be able to:

1. **Predict** what unfamiliar code does, by tracing it by hand, before running it.
2. **Write** a working program from a plain-English requirement, starting from an empty file.
3. **Explain** why it works, in their own words, using the correct terms.
4. **Debug** a broken program by finding the first wrong step, not by guessing.
5. **Transfer**: recognise the same idea in another language, and say what is universal and what is Java's own choice.
6. **Retain**: do all of the above again after a week, on a changed problem, without notes.

If a learner can only do it with the example open, they have not learned it yet. The
material must make that visible to the learner, so they never mistake familiarity for skill.

## Rules for every unit

### Order and prerequisites
- Never use a word, symbol or piece of syntax before it has been taught. Before
  writing each unit, list everything it uses and check each item against "What
  learners already know". If something is needed early, either teach it on the spot
  in one plain sentence or change the example.
- One new idea per step. If a step introduces two ideas, split it.
- Start from a problem the learner can feel ("the quiz needs to remember the score"),
  then the idea, then the syntax. Never syntax first.

### Explanations
- Short sentences (average under 15 words). Plain words. Define every technical term
  the first time, in one sentence, then use it consistently.
- For every idea give: what it is, why it exists (what goes wrong without it), and
  the one mistake beginners make with it, shown and fixed.
- Use a concrete picture for anything invisible: boxes for variables, a stack of
  plates for method calls, a table that changes row by row for loops, arrows for
  references. Describe the picture in words so it also works without images.
- Every example is a complete program that compiles and runs, with its exact output.
  No fragments that cannot be run, unless the step is explicitly about reading.

### The "under the hood" thread (depth beyond Java)
Every unit has one short "Under the hood" section that connects the Java feature to
how languages and computers work in general. Across a block these must build up the
learner's mental model of:
- **Machine:** memory as numbered cells, the CPU following instructions one at a time,
  binary, how a value of each type is stored.
- **Language:** source text is read as tokens (words and symbols), arranged by grammar
  rules (syntax) into a structure such as a tree of expressions, then given meaning
  (semantics), then compiled or interpreted. Show, for example, that `2 + 3 * 4` is a
  tree, and that precedence is just the shape of that tree.
- **Universal versus local:** what every language has (values, variables, expressions,
  decisions, repetition, functions, data structures) versus what is Java's own choice
  (static types, semicolons, `public static void main`).

### The "same idea elsewhere" bridge
At least once per unit, show the same small program in one or two other languages
(Python and JavaScript are good defaults) next to the Java version, and ask the
learner to point out what is the same idea and what is only different spelling. By
the end of the foundation, a learner should be able to read simple code in a language
they have never studied.

### Practice that proves skill
Each unit contains, in this order:
1. **Worked example**: complete, traced line by line.
2. **Faded example**: the same shape with parts left for the learner to complete.
3. **Predict first**: at least five short "what does this print?" or "how many
   times does this run?" items, answered on paper before checking.
4. **Find the bug**: at least two short broken programs, including one off-by-one or
   boundary mistake. The learner states the input that exposes it, then fixes it.
5. **Build it yourself**: an independent task from a plain-English requirement, with
   a starter file, a test table the learner fills in *before* coding, an automatic
   checker that prints expected versus actual, up to three escalating hints, and a
   reference solution hidden until after an honest attempt.
6. **Prove it**: a changed version of the task (different numbers, a new rule) done
   with everything closed. If the learner cannot do this, the unit says plainly that
   they are not finished yet and sends them to a specific step to repair the gap.
7. **Come back later**: three retrieval questions marked for after 1 day, 7 days and
   30 days.

Every exercise ends with "commit this version" (Git), from the first unit onward.

### Honesty with the learner
- After each section, a short self-check: "You are ready to move on if you can ...
  without looking." List observable actions, not feelings.
- Never praise a correct output as mastery. Matching output means the program works
  for those inputs; understanding means the learner can explain and change it.
- Name the common trap ("most people get this wrong the first time: ...") before
  the learner falls into it, then let them test it.

### Accuracy
- Run every program and every snippet on the stated JDK before publishing. Every
  output, error message, count and number in the text must come from a real run, not
  from memory. If an explanation states a value, check that value.
- Every checker must pass the reference solution and fail the empty starter and at
  least one realistic mistake.

### Tone for younger learners (use when the learner profile says so)
- Reading age about 9: sentences under 10 words where possible, one idea per
  paragraph, friendly concrete contexts (games, pets, sports, school), no business
  or administrative scenarios.
- Never talk down. Children can learn real Java; they need smaller steps, not less truth.

## Output format for each unit

Write each unit as:
1. Title, one-sentence promise ("By the end you can ..."), what you need first.
2. Steps (6 to 12), each with: goal, explanation, complete example with output,
   a "pause and check" question with feedback for every option, and "keep this idea".
3. Under the hood.
4. Same idea elsewhere.
5. Practice sequence (worked, faded, predict, find the bug, build, prove it, come back later).
6. "You are ready to move on if ..." checklist.

After writing, check your own work against this list and fix anything that fails:
- [ ] Nothing used before it is taught.
- [ ] Every code example runs and its stated output is real.
- [ ] Every term defined at first use.
- [ ] Each step has exactly one new idea.
- [ ] Under the hood and Same idea elsewhere are present and correct.
- [ ] At least five predict items, two find-the-bug items, one build task, one prove-it task.
- [ ] Average sentence length under 15 words (under 10 for young learners).
- [ ] The learner is told honestly how to know whether they are finished.
