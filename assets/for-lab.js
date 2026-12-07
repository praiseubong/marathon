'use strict';
window.setupForLab = data => {
  const $ = suffix => document.getElementById(`${data.id}-for-${suffix}`);
  let run = null;
  function render() {
    $('round').textContent = run.phase === 'setup' ? 'Not initialised' : ['finish','done'].includes(run.phase) ? 'Out of scope' : String(run.round);
    for (const key of ['tests','visits','updates','condition','output','action']) $('' + key).textContent = String(run[key]);
    $('next').disabled = run.phase === 'done';
  }
  $('form').addEventListener('submit', event => {
    event.preventDefault();
    const raw = $('count').value.trim(), limit = Number(raw);
    if (!raw || !Number.isInteger(limit) || limit < 0 || limit > 4) {
      run = null;
      $('results').hidden = true;
      $('output').textContent = '';
      $('next').disabled = true;
      $('feedback').className = 'feedback bad';
      $('feedback').textContent = 'Choose a whole-number limit from 0 through 4, then restart.';
      return;
    }
    run = {limit, round: null, tests: 0, visits: 0, updates: 0, phase: 'setup', condition: 'Not evaluated yet', output: '', action: 'Before for. Next: execute int round = 1 once.'};
    $('snapshot').textContent = `This run stores limit = ${limit}.`;
    $('results').hidden = false;
    $('feedback').className = 'feedback';
    $('feedback').textContent = 'Include setup, every update and the final false test.';
    render();
  });
  $('next').addEventListener('click', () => {
    if (!run || run.phase === 'done') return;
    if (run.phase === 'setup') {
      run.round = 1;
      run.phase = 'test';
      run.action = 'Setup stored round = 1. Next: test round <= limit. Setup will not repeat.';
    } else if (run.phase === 'test') {
      const enters = run.round <= run.limit;
      run.tests += 1;
      run.condition = `${run.round} <= ${run.limit} is ${enters}`;
      if (enters) {
        run.visits += 1;
        run.phase = 'body';
        run.action = 'Condition true: enter the body. Next: print round.';
      } else {
        run.phase = 'finish';
        run.action = 'Condition false: skip body and update; leave for. round is now out of scope. Next: print Finished.';
      }
    } else if (run.phase === 'body') {
      run.output += `${run.round}\n`;
      run.phase = 'update';
      run.action = `Printed ${run.round}. Next: execute the header update round = round + 1.`;
    } else if (run.phase === 'update') {
      run.round += 1;
      run.updates += 1;
      run.phase = 'test';
      run.action = `Header update stored round = ${run.round}. Next: test again; do not repeat setup.`;
    } else {
      run.output += 'Finished\n';
      run.phase = 'done';
      run.action = 'Printed Finished once after for. This run has ended.';
    }
    render();
  });
};
