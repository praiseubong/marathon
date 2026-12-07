"""Render the local Git snapshot teaching model."""
from html import escape


def render_git_lab(uid):
    choices = ''.join(f'<option value="{escape(text)}">{escape(text)}</option>' for text in
                      ['Hello, Java!', 'Hello, Git!', 'Hello, version history!'])
    cells = ''.join(f'<div><span>{label}</span><strong id="{uid}-snapshot-{key}"></strong></div>' for key, label in
                    [('working', 'Saved working file'), ('staged', 'Selected next snapshot'), ('head', 'Latest commit')])
    return f'''<div class="score-lab" id="{uid}-snapshot-lab"><h3>What will the next commit contain?</h3>
<p>The model starts with one committed baseline. Predict each column before acting.</p>
<form id="{uid}-snapshot-form"><label for="{uid}-snapshot-greeting">Greeting for the next saved edit</label>
<div class="input-row"><select id="{uid}-snapshot-greeting">{choices}</select><button class="button button-green" type="submit">Save edit</button></div></form>
<div class="memory-grid git-snapshots">{cells}</div>
<p id="{uid}-snapshot-feedback" role="status"></p>
<h4>Short status for HelloVersions.java</h4><pre class="terminal" id="{uid}-snapshot-status"></pre>
<h4>Working diff: saved file versus staging</h4><pre class="terminal" id="{uid}-snapshot-working-diff"></pre>
<h4>Staged diff: staging versus latest commit</h4><pre class="terminal" id="{uid}-snapshot-staged-diff"></pre>
<div class="trace-controls"><button id="{uid}-snapshot-stage" type="button" class="button button-outline">Stage saved file</button>
<button id="{uid}-snapshot-commit" type="button" class="button button-green" disabled>Commit selected contents</button>
<button id="{uid}-snapshot-reset" type="button" class="button button-outline">Reset to baseline</button></div>
<h4>Saved versions, oldest first</h4><ol id="{uid}-snapshot-history"></ol>
<p class="small-note">This is a snapshot simulation for one tracked Java file. It does not execute Git or write a repository. Its diffs show greeting text only; real Git displays complete source lines. Perform the same sequence in your separate local practice folder.</p></div>'''
