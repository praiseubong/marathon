"""Bounded action trace of CountRoundsFor for the website."""


def render_for_lab(uid):
    rows=''.join(f'<tr><td>{label}</td><td id="{uid}-for-{key}"></td></tr>' for key,label in [('round','round in the for statement'),('tests','Condition evaluations'),('visits','Body visits begun'),('updates','Header updates'),('condition','Most recent condition test')])
    return f'''<div class="score-lab" id="{uid}-for-lab"><h3>Follow setup, test, body and update</h3><p>This models CountRoundsFor. Predict the output before starting.</p><pre class="terminal">for (int round = 1; round &lt;= limit;
        round = round + 1) {{
    System.out.println(round);
}}
System.out.println("Finished");</pre><form id="{uid}-for-form" novalidate><label for="{uid}-for-count">Limit for the next run (whole number 0-4)</label><div class="input-row"><input id="{uid}-for-count" type="number" min="0" max="4" step="1" value="3" required><button class="button button-green" type="submit">Start / restart trace</button></div></form><p id="{uid}-for-feedback" class="feedback" aria-live="polite">Predict first, then start.</p><div id="{uid}-for-results" hidden><p id="{uid}-for-snapshot"></p><div class="teaching-table-wrap"><table class="teaching-table"><thead><tr><th>Value or observation</th><th>Current state</th></tr></thead><tbody>{rows}</tbody></table></div><p id="{uid}-for-action" aria-live="polite"></p><h4>Program output</h4><pre id="{uid}-for-output" class="terminal console-output" aria-live="polite"></pre></div><button id="{uid}-for-next" type="button" class="button button-outline" disabled>Next action</button><p class="small-note">Start prepares a trace; Next action executes setup first. The counter is out of scope after the false test. Editing the next limit does not change an active run. Run CountRoundsFor.java locally to execute real Java.</p></div>'''
