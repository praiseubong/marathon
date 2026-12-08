# Writing style for learner-facing lessons

Every explanation a learner reads must meet this standard. The model is a good
teacher sitting next to a beginner, not an assessment rulebook. Day 1 (the two
"Before Java" lessons in `content/block1-pilot.json`) is the reference example.

## The voice

- Talk to the learner: "you", "we", "let's". Never "the learner", "evidence",
  "supported attempt", "independent readiness" or other assessment language.
- Short sentences. One idea per sentence, one idea per paragraph.
- Plain words first. When a technical word is needed, give its meaning the first
  time, in the same sentence: "a **variable** is a named box that holds one value".
- Encourage without flattery. Mistakes are normal and useful; say so once, plainly.

## The shape of every lesson step

1. **Why this matters** (2-3 sentences): what problem this idea solves.
2. **The idea**, introduced in small parts, each with its own short heading.
   New words in bold with a meaning beside them.
3. **A worked example**, done one step at a time, showing every value. Say what
   to notice ("Look at the fourth row...").
4. **Common mistake** box: the mistake beginners actually make, why it happens
   and how to avoid it.
5. **Your turn**: a numbered task with changed values. Tell the learner to write
   the answer before opening the solution.
6. **Check your answer**: a closed box right after the task (not at the end of
   the page) with the full answer and the reasoning, not just the final number.
7. **Before you move on**: 2-3 "I can..." statements the learner can test
   themselves against. These also become the day's finish check.

## Rules

- Show before you ask: never set a task that uses something not yet shown.
- Every table and code block gets a sentence that says how to read it.
- Use concrete numbers in examples, then change them for the learner's turn.
- Answers explain *why*, so a learner who got it wrong can find where they went wrong.
- Keep the teacher and pilot notes (`paragraphs`, `fields`) separate from the
  learner text (`lesson`, `goal`, `takeaway`).
- Read it aloud. If a sentence makes you stop and reread, rewrite it.
