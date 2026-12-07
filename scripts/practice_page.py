"""'Fill the gaps' and 'Prove it' blocks for each unit, on the website and in the PDF."""
from html import escape as esc


def faded_html(f, code):
    clues = ''.join(f'<li><strong>Blank {b["n"]}:</strong> {esc(b["clue"])}</li>' for b in f['blanks'])
    answers = ''.join(f'<li><strong>Blank {b["n"]}:</strong> <code>{esc(b["answer"])}</code></li>' for b in f['blanks'])
    typed = f'<p>Type these input lines when it asks: <code>{esc(" / ".join(f["stdin"].strip().splitlines()))}</code></p>' if f['stdin'] else ''
    return (f'<section class="practice-ladder faded-step"><span class="eyebrow">STEP UP · FILL THE GAPS FIRST</span>'
            f'<h3>Finish this program before the full task</h3>'
            f'<p>This program has the same shape as the one you just studied, but it is not the same. {len(f["blanks"])} line(s) are missing. '
            'Write each missing line on paper first. Then type the whole program into a file named '
            f'<code>{esc(f["className"])}.java</code>, run it, and compare.</p>{code(f["code"])}<ol>{clues}</ol>{typed}'
            f'<p>When it is right, it prints exactly:</p><pre class="terminal console-output">{esc(f["output"])}</pre>'
            f'<details class="foundation-reference"><summary>I have run my version. Show the missing lines.</summary><ul>{answers}</ul>'
            '<p>If yours differs but prints the same output, compare the two and decide whether both are correct.</p></details></section>')


def prove_html(p):
    rows = ''.join(
        f'<tr><td><pre>{esc(c["input"].rstrip()) or "(no input)"}</pre></td><td><details><summary>Predict first, then show</summary><pre>{esc(c["output"])}</pre></details></td></tr>'
        for c in p['cases'])
    return (f'<section class="practice-ladder prove-step"><span class="eyebrow">PROVE IT · EVERYTHING CLOSED</span>'
            f'<h3>Prove you can do it without help</h3>'
            '<p>Close this lesson, your notes, your earlier code and the reference. '
            f'From an empty file, write <code>{esc(p["className"])}.java</code> with this change:</p>'
            f'<p class="callout"><strong>{esc(p["change"])}</strong></p>'
            '<p>For each input below, write the output you expect before you run anything. Then run your program and compare.</p>'
            f'<div class="teaching-table-wrap"><table class="teaching-table"><thead><tr><th>Input lines</th><th>Expected output</th></tr></thead><tbody>{rows}</tbody></table></div>'
            '<p><strong>You have finished this unit only when every row matches, without opening anything.</strong> '
            'If you got stuck, that is useful information, not failure: go back to the unit\'s build step, practise, and try this again tomorrow.</p></section>')


def faded_pdf(f, p, code):
    story = [p('Fill the gaps first', 'Sub'),
             p(f'Same shape as the worked example, but different. Write each missing line, then type the program as {f["className"]}.java and run it.'),
             code(f['code'])] + [p(f'Blank {b["n"]}: {b["clue"]}') for b in f['blanks']]
    if f['stdin']:
        story.append(p('Input lines: ' + ' / '.join(f['stdin'].strip().splitlines())))
    story += [p('It should print:'), code(f['output'])]
    return story


def prove_pdf(pr, p, code):
    story = [p('Prove it: everything closed', 'Sub'), p(f'From an empty file, write {pr["className"]}.java with this change: {pr["change"]}'),
             p('Predict each output before running. Expected outputs are in the answer section.')]
    for n, c in enumerate(pr['cases'], 1):
        story.append(p(f'Case {n} input: ' + (' / '.join(c['input'].strip().splitlines()) or '(no input)')))
    return story


def prove_answers_pdf(pr, p, code):
    # One compact line per case (" / " separates output lines) so answers never spill onto near-empty pages.
    story = [p('Prove it: expected outputs (" / " marks a new line)', 'Sub')]
    for n, c in enumerate(pr['cases'], 1):
        story.append(p(f'Case {n}: ' + ' / '.join(c['output'].splitlines())))
    return story
