"""Render the Block 1 build room: four weekly programs plus the menu-tool pointer."""
from html import escape as esc
from arithmetic import table_html


def build_commands(build):
    cls = build['className']
    extra = ' SecretNumber.java' if cls == 'GuessingGame' else ''
    return (f'javac {cls}.java{extra} Check{cls}.java\njava {cls}\njava Check{cls}\n'
            f'git add {cls}.java\ngit commit -m "{build["commit"]}"')


def render_builds(data, code, read_java):
    cards = []
    for b in data['builds']:
        cls = b['className']
        hints = ''.join(f'<details class="build-hint"><summary>Hint {n}</summary><p>{esc(h)}</p></details>' for n, h in enumerate(b['hints'], 1))
        cards.append(
            f'<article class="plain-card build-card" id="{b["id"]}">'
            f'<span class="download-type">BUILD {b["number"]} · AFTER UNIT {b["after"]["number"]}</span>'
            f'<h2>{esc(b["title"])}</h2>'
            f'<p><strong>Uses:</strong> {esc(b["uses"])}. Start after <a href="#{b["after"]["route"]}">Unit {b["after"]["number"]}: {esc(b["after"]["title"])}</a>.</p>'
            '<h3>Requirement</h3><ul>' + ''.join(f'<li>{esc(r)}</li>' for r in b['requirement']) + '</ul>'
            f'<h3>A sample run</h3><pre class="terminal console-output">{esc(b["transcript"])}</pre>'
            '<h3>Predict these before you run anything</h3>'
            + table_html({'headers': ['Input', 'Expected result'], 'rows': b['tests']}) +
            f'<h3>Build, check and commit</h3><p>Open practice/{cls}.java from the practice pack. The checker runs more cases than the table above.</p>'
            f'<pre class="terminal"><code>{esc(build_commands(b))}</code></pre>'
            f'<p><a class="button button-green" href="downloads/java-practice.zip" download>Download the practice pack</a></p>'
            f'<h3>Stuck?</h3>{hints}'
            f'<details id="{b["id"]}-reference" class="foundation-reference"><summary>I have finished and tested my own version. Show a reference.</summary>'
            + code(read_java(f'solutions/{cls}.java')) +
            '<p>Compare structure, not just output. If you opened this before finishing, write the program again from an empty file tomorrow.</p></details>'
            '<h3>Stretch</h3><ul>' + ''.join(f'<li>{esc(s)}</li>' for s in b['stretch']) + '</ul></article>')
    m = data['menuTool']
    cards.append(f'<article class="plain-card build-card" id="build-menu"><span class="download-type">BUILD {m["number"]} · AFTER UNIT {m["after"]["number"]}</span>'
                 f'<h2>{esc(m["title"])}</h2><p>{esc(m["text"])}</p><a class="button button-outline" href="#{m["after"]["route"]}">Open Unit {m["after"]["number"]}</a></article>')
    routine = ''.join(f'<li>{esc(r)}</li>' for r in data['routine'])
    index = ''.join(f'<a href="#builds/{b["id"]}"><span>{b["number"]}</span>{esc(b["title"])}</a>' for b in data['builds']) + f'<a href="#builds/build-menu"><span>{m["number"]}</span>{esc(m["title"])}</a>'
    return ('<section data-view="builds" class="view narrow-view" aria-labelledby="builds-title"><span class="eyebrow">BLOCK 01 / BUILD ROOM</span>'
            '<h1 id="builds-title">Small programs.<br><em>Really yours.</em></h1>'
            f'<p class="lead">{esc(data["intro"])}</p>'
            f'<div class="callout"><strong>The routine for every build</strong><ol>{routine}</ol></div>'
            f'<nav class="foundation-nav" aria-label="Builds">{index}</nav>{"".join(cards)}</section>')
