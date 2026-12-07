'use strict';
window.setupChoicesLab = data => {
  const $ = suffix => document.getElementById(`${data.id}-update-${suffix}`);
  let start = 0, phase = -1, count = null, before = null, after = null, output = [];
  const show = () => {
    $('count').textContent = count === null ? 'Not started' : String(count);
    $('before').textContent = before === null ? 'Not declared' : String(before);
    $('after').textContent = after === null ? 'Not declared' : String(after);
    $('output').textContent = output.join('\n');
    $('next').disabled = phase < 0 || phase === 6;
  };
  $('form').addEventListener('submit', event => {
    event.preventDefault();
    const raw = $('start').value.trim(), value = Number(raw);
    if (!raw || !Number.isInteger(value) || value < 0 || value > 10) {
      phase = -1; count = before = after = null; output = [];
      $('feedback').textContent = 'Choose a whole number from 0 to 10, then restart.';
      $('action').textContent = 'No active trace.'; show(); return;
    }
    start = value; phase = 0; count = start; before = after = null; output = [];
    $('action').textContent = `Executed int count = ${start};`;
    $('feedback').textContent = `Active starting count: ${start}. Predict before the next statement.`;
    show();
  });
  $('next').addEventListener('click', () => {
    if (phase < 0 || phase === 6) return;
    phase++;
    if (phase === 1) {
      before = count; count++;
      $('action').textContent = `int before = count++; supplied ${before}, then count became ${count}.`;
    } else if (phase === 2) {
      ++count; after = count;
      $('action').textContent = `int after = ++count; count became ${count}, then supplied ${after}.`;
    } else if (phase === 3) {
      count -= 2; $('action').textContent = `count -= 2; now count is ${count}.`;
    } else {
      const names = ['before', 'after', 'count'];
      output.push(String([before, after, count][phase - 4]));
      $('action').textContent = `Executed println(${names[phase - 4]}).${phase === 6 ? ' Trace finished.' : ''}`;
    }
    show();
  });
};
