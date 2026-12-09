"""IntelliJ practice missions, shared website cards and a portable student pack."""
from pathlib import Path
from html import escape
import base64
import json
import zipfile

ROOT = Path(__file__).resolve().parents[1]
BANK = json.loads((ROOT/'content/block1-missions.json').read_text(encoding='utf-8'))


def render_introduction(route):
    missions = [m for m in BANK['missions'] if m['route'] == route]
    links = ''.join(f'<a class="mission-jump" href="#{route}/{m["step"]}"><span>{"01 / WARM-UP" if m["kind"] == "mini" else "02 / MAIN MISSION"}</span><strong>{escape(m["title"])}</strong><small data-mission-status="{m["id"]}">Not recorded</small></a>' for m in missions)
    return (f'<aside class="mission-intro" aria-label="Required coding practice"><span class="eyebrow">READ A LITTLE. BUILD SOMETHING.</span>'
            '<h2>Your two practice missions</h2><p>These are required practice for this unit. Write code locally, test it and explain one decision before moving on. The main mission uses the complete task in its lesson step.</p>'
            f'<div class="mission-jumps">{links}</div><a class="text-link" href="#missions">See your practice trail</a></aside>')


def render_step(route, step):
    return ''.join(render_card(m) for m in BANK['missions'] if m['route'] == route and m['step'] == step)


def render_card(m):
    mid = m['id']; esc = escape
    requirements = ''.join(f'<li>{esc(r)}</li>' for r in m['requirements'])
    rows = ''.join(f'<tr><td>{i}</td><td><pre>{esc(c["input"].rstrip()) or "No input"}</pre></td><td><pre>{esc(c["output"].rstrip()) or "No output"}</pre></td></tr>' for i,c in enumerate(m['cases'],1))
    tests = f'<h4>Predict, then run each case</h4><div class="teaching-table-wrap"><table class="teaching-table"><thead><tr><th>Case</th><th>Input lines</th><th>Expected output</th></tr></thead><tbody>{rows}</tbody></table></div>' if rows else '<p>Follow the full test and record instructions in this lesson step. Keep your source and real run results outside the browser as well.</p>'
    local = ''
    output = ''
    if m.get('className'):
        cls = m['className']
        local = (f'<p><strong>Your file:</strong> <code>{cls}.java</code>. Open it in the mission pack’s <code>src</code> folder. Write your solution in IntelliJ and run its main method.</p>'
                 '<details class="mission-setup"><summary>First time? Set up the IntelliJ mission project</summary><ol><li>Download and extract the mission pack.</li><li>In IntelliJ, create a Java project named MarathonMissions with JDK 21. Use ordinary Java classes with main methods.</li><li>Copy the pack’s src files into your project’s src folder. Copy mission-tests.tsv into the project root.</li><li>Open this mission’s class and use the green Run arrow beside main. Type the case’s input lines in the Run console.</li><li>For the checker commands below, open IntelliJ’s Terminal at the project root. Its Java tools must use JDK 21.</li></ol><p>Unit 01 uses the lesson’s javac/java route first; IntelliJ setup is taught in Unit 02. The checker is ready-made code; you do not need to understand it yet.</p></details>'
                 f'<p><a class="button button-outline" href="downloads/intellij-missions.zip" download>Download IntelliJ mission pack</a></p>'
                 f'<details><summary>Run the supplied checker in IntelliJ’s Terminal</summary><pre class="terminal"><code>javac -d out src/{cls}.java src/CheckMission.java\njava -cp out CheckMission {cls}</code></pre><p>It checks every case above and stops a stalled case after ten seconds. An output match still needs your explanation of the actual code.</p></details>')
        output = (f'<label for="{mid}-output">Paste the output of case 1 from your real run</label><textarea id="{mid}-output" data-mission-output rows="4" maxlength="8000" spellcheck="false" placeholder="Only program output; leave empty when no output is expected."></textarea>'
                  '<button class="button button-outline" type="button" data-compare-mission>Compare sample output</button><p data-mission-comparison class="feedback" role="status"></p>')
    hints = ''.join(f'<details class="mission-hint"><summary>Need one small clue?</summary><p>{esc(h)}</p></details>' for h in m['hints'])
    return (f'<article class="mission-card" id="mission-{mid}" data-mission="{mid}" aria-labelledby="{mid}-title"><div class="mission-card-heading"><span class="mission-tag">{"CODE WARM-UP" if m["kind"] == "mini" else "MAIN MISSION"} · UNIT {m["unit"]}</span><span class="mission-stamp" data-mission-status="{mid}">Not recorded</span></div>'
            f'<h3 id="{mid}-title">{esc(m["title"])}</h3><p>{esc(m["story"])}</p><ol class="mission-requirements">{requirements}</ol>{local}{tests}{hints}'
            f'<details><summary>Try a remix after the original works</summary><p>{esc(m["stretch"])}</p></details>'
            f'<form data-mission-form="{mid}" class="mission-evidence">{output}<label for="{mid}-notes">Your notes: name your test cases and explain one choice you made</label>'
            f'<textarea id="{mid}-notes" data-mission-notes rows="3" maxlength="4000" required placeholder="For example: I tested 0, 1 and the maximum. My counter starts at 1 because… Record any help you used too."></textarea>'
            '<fieldset><legend>Before you record this mission</legend><label class="check-label"><input type="checkbox" required><span>I wrote or repaired the code myself in my local project.</span></label><label class="check-label"><input type="checkbox" required><span>I ran every required case and kept the real results.</span></label><label class="check-label"><input type="checkbox" required><span>I can explain one decision and have recorded any help.</span></label></fieldset>'
            '<div class="button-row"><button class="button button-green" type="submit">Record completed mission</button><button class="button button-outline" type="submit" data-mission-draft formnovalidate>Save work in progress</button></div><p data-mission-feedback class="feedback" role="status"></p></form>'
            '<p class="small-note">This saves your own notes on the mission. The browser does not run Java and cannot tell whether you understand it. Keep your Java files and test results in your project folder.</p></article>')


def render_room():
    groups = []
    for unit in sorted({m['unit'] for m in BANK['missions']}):
        missions = [m for m in BANK['missions'] if m['unit'] == unit]
        links = ''.join(f'<li><div><span class="mission-tag">{"WARM-UP" if m["kind"] == "mini" else "MAIN MISSION"}</span><h3>{escape(m["title"])}</h3><span data-mission-status="{m["id"]}">Not recorded</span></div><a class="button button-outline" href="#{m["route"]}/{m["step"]}">Open mission</a></li>' for m in missions)
        groups.append(f'<article class="plain-card mission-unit" data-mission-unit="{unit}"><span class="eyebrow">UNIT {unit}</span><ul>{links}</ul></article>')
    options = ''.join(f'<option value="{u}">Unit {u}</option>' for u in sorted({m['unit'] for m in BANK['missions']}))
    return ('<section data-view="missions" class="view narrow-view" aria-labelledby="missions-title"><span class="eyebrow">YOUR PRACTICE TRAIL</span><h1 id="missions-title">Less scrolling.<br><em>More building.</em></h1>'
            '<p class="lead">46 practice missions. Write, run, debug and remix your own Java in IntelliJ, one taught concept at a time.</p><div class="mission-trail"><strong id="mission-total">0 of 46 missions recorded</strong><progress id="mission-progress" value="0" max="46" aria-label="Recorded practice missions"></progress><p id="mission-next">Start with Unit 01, then follow the lessons in order.</p></div>'
            '<p>Your trail counts the missions you tick off yourself, including ones you did with help. It is separate from finishing lessons, and it is not a teacher’s mark. Your mission notes are included when you export your progress; your Java files stay in your IntelliJ project.</p>'
            '<p><a class="button button-green" href="downloads/intellij-missions.zip" download>Get the IntelliJ starter pack</a> <a class="button button-outline" href="downloads/intellij-missions.md" download>Download the mission workbook</a></p>'
            f'<label for="missions-filter">Show missions for</label><select id="missions-filter"><option value="all">All units</option>{options}</select><div class="mission-unit-list">'+''.join(groups)+'</div></section>')


def workbook():
    lines = ['# Java Marathon: IntelliJ practice missions', '', 'Write code, predict results, run every case and explain one decision. Do the relevant lesson step before its mission. Keep your Java files and test results; ticking a mission off does not mean a teacher has checked it.', '', 'The 20 new coding starters and supplied checker are in intellij-missions.zip. Main missions use the existing java-practice.zip tasks. Unit 01 starts with the JDK terminal route before IntelliJ is taught in Unit 02.', '']
    for m in BANK['missions']:
        lines += [f'## Unit {m["unit"]}: {m["title"]}', '', f'Lesson: #{m["route"]}/{m["step"]}', '', m['story'], '']
        lines += [f'{i}. {r}' for i,r in enumerate(m['requirements'],1)]
        if m.get('className'):
            lines += ['', f'File: src/{m["className"]}.java', '', '```text', f'javac -d out src/{m["className"]}.java src/CheckMission.java', f'java -cp out CheckMission {m["className"]}', '```']
        for i,c in enumerate(m['cases'],1):
            lines += ['', f'Case {i} input:', '```text', c['input'].rstrip() or '(no input)', '```', 'Expected output:', '```text', c['output'].rstrip() or '(no output)', '```']
        lines += ['', 'Remix: '+m['stretch'], '', 'What I saved: ____________________', 'Tests and explanation: ____________________', 'Help used: ____________________', '']
    return '\n'.join(lines)+'\n'


def test_manifest():
    lines = ['# class\tbase64 UTF-8 input\tbase64 UTF-8 expected output']
    for m in BANK['missions']:
        for c in m['cases']:
            lines.append('\t'.join([m['className'],base64.b64encode(c['input'].encode()).decode(),base64.b64encode(c['output'].encode()).decode()]))
    return '\n'.join(lines)+'\n'


def make_pack(destination):
    manifest = test_manifest()
    (ROOT/'java/missions/mission-tests.tsv').write_text(manifest,encoding='utf-8')
    with zipfile.ZipFile(destination,'w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted((ROOT/'java/missions').rglob('*')):
            if p.is_file() and p.suffix != '.class': z.write(p,p.relative_to(ROOT/'java/missions'))
        z.writestr('mission-workbook.md',workbook())
