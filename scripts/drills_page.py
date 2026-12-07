"""Render the Block 1 micro-drill bank as a website view and a printable Markdown file."""
from html import escape as esc


def unit_anchor(unit):
    return f'drills-u{unit}'


def render_drills(bank, code):
    by_unit = {}
    for d in bank['drills']:
        by_unit.setdefault(d['unit'], []).append(d)
    index = ''.join(f'<a href="#drills/{unit_anchor(u)}"><span>{u}</span>{esc(bank["units"][u])} · {len(by_unit[u])}</a>' for u in sorted(by_unit))
    groups = []
    for u in sorted(by_unit):
        items = []
        for d in by_unit[u]:
            items.append(f'''<article class="plain-card drill-card" id="{d['id']}"><span class="download-type">{esc(bank['kinds'][d['kind']])} · {d['id']}</span><p><strong>{esc(d['prompt'])}</strong></p>{code(d['code'])}<details class="foundation-reference"><summary>I have written my answer. Show the real output.</summary><pre class="terminal console-output">{esc(d['answer'])}</pre><p>{esc(d['explanation'])}</p></details></article>''')
        groups.append(f'<section id="{unit_anchor(u)}" class="drill-group"><h2>Unit {u}: {esc(bank["units"][u])}</h2><p>{len(by_unit[u])} drills. Use them after the unit, then again a few days later.</p>{"".join(items)}</section>')
    return (f'<section data-view="drills" class="view narrow-view" aria-labelledby="drills-title"><span class="eyebrow">BLOCK 01 / DRILL ROOM</span>'
            f'<h1 id="drills-title">Short drills.<br><em>Daily, by hand.</em></h1>'
            f'<p class="lead">{len(bank["drills"])} quick exercises: predict the output, count the loop work, find the off-by-one.</p>'
            '<p>Do a few every day. For each one, write your full answer on paper before you open it: every line of output, or the exact count. Then compare. A wrong prediction is the useful part: find the first line where your trace and the real output differ, and say why.</p>'
            '<div class="callout"><strong>The answers are real.</strong><p>Every answer here was produced by compiling and running the code on JDK 21. Loop-count answers come from a copy of the loop that counts its own visits. Each drill sits under the unit that teaches all of its syntax, so do a unit\'s drills only after finishing that unit.</p></div>'
            f'<nav class="foundation-nav drill-index" aria-label="Drills by unit">{index}</nav>{"".join(groups)}</section>')


def drills_markdown(bank):
    lines = ['# Java Marathon: Block 1 micro-drills', '',
             f'{len(bank["drills"])} drills. Write your answer before checking the key at the end. ' + bank['note'], '']
    current = None
    for d in bank['drills']:
        if d['unit'] != current:
            current = d['unit']
            lines += [f'## Unit {current}: {bank["units"][current]}', '']
        lines += [f'### {d["id"]} · {bank["kinds"][d["kind"]]}', '', d['prompt'], '', '```java', d['code'], '```', '']
    lines += ['# Answer key', '']
    for d in bank['drills']:
        lines += [f'**{d["id"]}**', '', '```text', d['answer'], '```', '', d['explanation'], '']
    return '\n'.join(lines)
