'use strict';
window.setupInputLoopLab = data => {
  const $ = suffix => document.getElementById(`${data.id}-stream-${suffix}`);
  let run = null;
  function render() {
    $('pages').textContent = run.pages === null ? 'Not read yet' : String(run.pages);
    for (const key of ['lines','entries','total','tests','condition','output','action']) $(key).textContent = String(run[key]);
    $('read').textContent = run.read.length ? run.read.join(', ') : 'None';
    const waiting = run.phase === 'waiting';
    $('line').disabled = !waiting;
    $('submit').disabled = !waiting;
    $('next').disabled = waiting || run.phase === 'done';
  }
  $('start').addEventListener('click', () => {
    run = {pages:null, lines:0, entries:0, total:0, tests:0, condition:'Not evaluated yet', output:'', read:[], phase:'prompt', action:'Setup stored entries = 0 and totalPages = 0. Next: print the first prompt.'};
    $('line').value = '';
    $('results').hidden = false;
    $('feedback').className = 'feedback';
    $('feedback').textContent = 'Step to a prompt, then submit one input line.';
    render();
  });
  $('form').addEventListener('submit', event => {
    event.preventDefault();
    if (!run || run.phase !== 'waiting') return;
    const raw = $('line').value.trim(), value = Number(raw);
    if (!/^[+-]?\d+$/.test(raw) || !Number.isInteger(value) || value < -1 || value > 100) {
      $('feedback').className = 'feedback bad';
      $('feedback').textContent = 'For this model, enter -1 or a whole number from 0 through 100. The Java example assumes those inputs; it does not ask again if you type something that is not a number.';
      return;
    }
    run.pages = value;
    run.lines += 1;
    run.read.push(String(value));
    run.phase = 'test';
    run.action = `Read and stored pages = ${value}. No data has been processed yet for this line. Next: test pages != -1.`;
    $('line').value = '';
    $('feedback').className = 'feedback';
    $('feedback').textContent = 'The line has been read. Step to the condition before processing it.';
    render();
  });
  $('next').addEventListener('click', () => {
    if (!run || ['waiting','done'].includes(run.phase)) return;
    $('feedback').className = 'feedback';
    $('feedback').textContent = '';
    if (run.phase === 'prompt') {
      run.output += 'Pages (-1 to finish):\n';
      run.phase = 'waiting';
      run.action = 'The prompt is printed. Waiting at input.nextLine(): type and submit one line.';
    } else if (run.phase === 'test') {
      const enters = run.pages !== -1;
      run.tests += 1;
      run.condition = `pages != -1 is ${enters} (pages = ${run.pages})`;
      run.phase = enters ? 'add' : 'summary';
      run.action = enters ? 'Condition true: this is data. Next: add pages to totalPages.' : 'Condition false: the sentinel is excluded from data. No more reads. Next: print the summary.';
    } else if (run.phase === 'add') {
      run.total += run.pages;
      run.phase = 'count';
      run.action = `Stored totalPages = ${run.total}. Next: increase the data-entry count, even if pages is 0.`;
    } else if (run.phase === 'count') {
      run.entries += 1;
      run.phase = 'prompt';
      run.action = `Stored entries = ${run.entries}. Next: print the prompt for a fresh read.`;
    } else {
      run.output += `Entries:\n${run.entries}\nTotal pages:\n${run.total}\nLog finished\n`;
      run.phase = 'done';
      run.action = 'Printed the summary once after the loop. This run has ended.';
    }
    render();
    if (run.phase === 'waiting') $('line').focus();
  });
};
