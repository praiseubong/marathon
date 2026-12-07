"""'Go deeper' sections: how a unit's idea works inside, and the same program in Python and JavaScript."""
from html import escape as esc


def depth_html(entry, code):
    parts = ['<section class="go-deeper" aria-label="Go deeper"><span class="eyebrow">GO DEEPER</span><h3>Under the hood</h3>']
    parts += [f'<p>{esc(p)}</p>' for p in entry['underTheHood']]
    if entry.get('code'):
        parts.append(f'<pre class="terminal"><code>{esc(entry["code"])}</code></pre>')
    e = entry.get('elsewhere')
    parts.append('<h3>The same idea elsewhere</h3>')
    if e:
        parts.append(f'<p>{esc(e["intro"])}</p>')
        if e.get('stdin'):
            parts.append(f'<p>Input typed: <code>{esc(e["stdin"].strip())}</code></p>')
        java = (e.get('javaMethods', '') + '\n\n' if e.get('javaMethods') else '') + e['java']
        for label, text, out in [('Java (inside main)', java, e['outputs']['java']), ('Python', e['python'], e['outputs']['python']),
                                 ('JavaScript', e['javascript'], e['outputs']['javascript'])]:
            parts.append(f'<h4>{label}</h4>{code(text)}<p class="small-note">Output:</p><pre class="terminal console-output">{esc(out)}</pre>')
    same, different = (e or entry).get('same', []), (e or entry).get('different', [])
    parts.append('<p><strong>The same in every language:</strong></p><ul>' + ''.join(f'<li>{esc(s)}</li>' for s in same) + '</ul>')
    parts.append('<p><strong>Only the spelling differs:</strong></p><ul>' + ''.join(f'<li>{esc(s)}</li>' for s in different) + '</ul>')
    if e:
        parts.append('<p class="small-note">Try it: predict each output before reading it. You do not need Python or JavaScript installed; the point is that you can already read them.</p>')
    parts.append('</section>')
    return ''.join(parts)


def depth_pdf(entry, p, code):
    """Flowables for the PDF version of the same section."""
    story = [p('Go deeper: under the hood', 'Sub')] + [p(t) for t in entry['underTheHood']]
    if entry.get('code'):
        story.append(code(entry['code']))
    e = entry.get('elsewhere')
    story.append(p('The same idea elsewhere', 'Sub'))
    if e:
        story.append(p(e['intro']))
        java = (e.get('javaMethods', '') + '\n\n' if e.get('javaMethods') else '') + e['java']
        for label, text, out in [('Java (inside main)', java, e['outputs']['java']), ('Python', e['python'], e['outputs']['python']),
                                 ('JavaScript', e['javascript'], e['outputs']['javascript'])]:
            story += [p(label, 'Sub'), code(text), p('Output: ' + out.replace('\n', ' / '))]
    for heading, items in [('The same in every language', (e or entry).get('same', [])), ('Only the spelling differs', (e or entry).get('different', []))]:
        story += [p(heading, 'Sub')] + [p('- ' + s) for s in items]
    return story
