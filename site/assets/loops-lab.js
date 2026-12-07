'use strict';
window.setupLoopLab = data => {
  const $ = suffix => document.getElementById(`${data.id}-loop-${suffix}`);
  let run = null;
  function render() {
    $('round').textContent = String(run.round);
    $('tests').textContent = String(run.tests);
    $('visits').textContent = String(run.visits);
    $('condition').textContent = run.lastTest;
    $('output').textContent = run.output;
    $('action').textContent = run.action;
    $('next').disabled = run.phase === 'done';
  }
  $('form').addEventListener('submit', event => {
    event.preventDefault();
    const text = $('count').value.trim(), limit = Number(text);
    if (!text || !Number.isInteger(limit) || limit < 0 || limit > 4) {
      run = null;
      $('results').hidden = true;
      $('output').textContent = '';
      $('next').disabled = true;
      $('feedback').className = 'feedback bad';
      $('feedback').textContent = 'Choose a whole-number limit from 0 through 4, then restart.';
      return;
    }
    run = {limit, round: 1, tests: 0, visits: 0, phase: 'test', lastTest: 'Not evaluated yet', output: '', action: 'Setup stored round = 1. Next: test round <= limit.'};
    $('snapshot').textContent = `This run stores limit = ${limit}.`;
    $('results').hidden = false;
    $('feedback').className = 'feedback';
    $('feedback').textContent = 'Step through each action; include the final false test.';
    render();
  });
  $('next').addEventListener('click', () => {
    if (!run || run.phase === 'done') return;
    if (run.phase === 'test') {
      const enters = run.round <= run.limit;
      run.tests += 1;
      run.lastTest = `${run.round} <= ${run.limit} is ${enters}`;
      if (enters) {
        run.visits += 1;
        run.phase = 'print';
        run.action = 'Condition true: enter the body. Next: print round.';
      } else {
        run.phase = 'finish';
        run.action = 'Condition false: skip the body and leave the loop. Next: print Finished.';
      }
    } else if (run.phase === 'print') {
      run.output += `${run.round}\n`;
      run.phase = 'update';
      run.action = `Printed ${run.round}; round has not changed. Next: round = round + 1.`;
    } else if (run.phase === 'update') {
      run.round += 1;
      run.phase = 'test';
      run.action = `Stored round = ${run.round}. Next: test the condition again using this value.`;
    } else {
      run.output += 'Finished\n';
      run.phase = 'done';
      run.action = 'Printed Finished after the loop. This run has ended.';
    }
    render();
  });
};
