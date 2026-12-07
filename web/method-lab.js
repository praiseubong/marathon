/* Restricted teaching trace of the real MethodCopies source. */
'use strict';
window.setupMethodLab = data => {
  const $ = name => document.getElementById(`${data.id}-call-${name}`);
  let phase = -1, caller = 0, second = 0, parameter = null;
  const message = text => { $('feedback').textContent = text; };
  function render() {
    $('caller').textContent = String(caller);
    $('parameter').textContent = parameter === null ? 'Out of scope (no active call)' : String(parameter);
  }
  $('form').addEventListener('submit', event => {
    event.preventDefault();
    const raw = [$('main').value.trim(), $('second').value.trim()];
    const values = raw.map(Number);
    phase = -1; parameter = null;
    $('next').disabled = true; $('results').hidden = true;
    $('output').textContent = '';
    if (raw.some(v => !v) || values.some(v => !Number.isInteger(v) || v < 0 || v > 10)) {
      message('Use whole numbers from 0 to 10, then restart.');
      return;
    }
    [caller, second] = values; phase = 0;
    render(); $('results').hidden = false; $('next').disabled = false;
    $('location').textContent = 'main: before the first addBonus(points) call.';
    message('main has its starting value. The first call has not started.');
  });
  $('next').addEventListener('click', () => {
    if (phase < 0 || phase > 9) return;
    if (phase === 0 || phase === 5) {
      parameter = phase === 0 ? caller : second;
      $('location').textContent = 'addBonus: before its parameter assignment.';
      message(`Call ${phase === 0 ? 1 : 2} started with a fresh parameter ${parameter}. main waits with points ${caller}.`);
    } else if (phase === 1 || phase === 6) {
      parameter += 2;
      $('location').textContent = 'addBonus: before its println.';
      message(`The parameter is now ${parameter}. main's points remains ${caller}.`);
    } else if (phase === 2 || phase === 7) {
      $('output').textContent += `Method points: ${parameter}\n`;
      $('location').textContent = 'addBonus: at the end of this call.';
      message('The method printed its parameter. Next return to main.');
    } else if (phase === 3 || phase === 8) {
      parameter = null;
      $('location').textContent = phase === 3 ? 'main: before its Main points println.' : 'main: before its Finished println.';
      message('The call returned. Its parameter is out of scope; main resumes after the call.');
    } else if (phase === 4) {
      $('output').textContent += `Main points: ${caller}\n`;
      $('location').textContent = 'main: before the second addBonus call.';
      message('main printed its unchanged local value. Next start a new call.');
    } else {
      $('output').textContent += 'Finished\n'; $('next').disabled = true;
      $('location').textContent = 'Program finished.';
      message('Trace finished. Both calls had their own parameter; restart for fresh arguments.');
    }
    render(); phase += 1;
  });
};
