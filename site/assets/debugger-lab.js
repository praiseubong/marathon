'use strict';
window.setupDebuggerLab = data => {
  const $ = name => document.getElementById(`${data.id}-pause-${name}`);
  const all = selector => [...$('lab').querySelectorAll(selector)];
  let run = null;
  function render(action) {
    const model = data.debuggerModel[run.mode];
    const frame = model.frames[run.index];
    const ended = !frame;
    $('expression').textContent = '';
    $('feedback').textContent = '';
    $('feedback').className = 'feedback';
    $('snapshot').textContent = `This run: ${model.className}; breakpoint at line ${model.breakpoint}.`;
    all('[data-pause-source]').forEach(el => {
      const active = el.dataset.pauseSource === run.mode;
      el.hidden = !active;
      el.querySelectorAll('[data-pause-line]').forEach(line => line.classList.toggle('active-line', active && !ended && Number(line.dataset.pauseLine) === frame.line));
    });
    $('location').textContent = ended ? 'Program ended: no active main frame.' : `Paused before source line ${frame.line}.`;
    for (const name of ['days','minutesPerDay','day','total']) $(name).textContent = ended ? 'No active frame' : (frame[name] === null ? 'Out of scope' : String(frame[name]));
    $('output').textContent = (frame || model.frames.at(-1)).output;
    $('action').textContent = ended ? 'Execution finished. Restart for another observation.' : action;
    for (const name of ['next','continue','inspect']) $(name).disabled = ended;
  }
  $('form').addEventListener('submit', event => {
    event.preventDefault();
    const mode = $('version').value;
    if (!Object.hasOwn(data.debuggerModel, mode)) {
      $('feedback').className = 'feedback bad';
      $('feedback').textContent = 'Choose one of the supplied versions. The active run is unchanged.';
      return;
    }
    run = {mode, index:0};
    $('results').hidden = false;
    render('Reached the first breakpoint. Inspect the current values before executing its statement.');
  });
  $('next').addEventListener('click', () => {
    if (!run || run.index >= data.debuggerModel[run.mode].frames.length) return;
    run.index += 1;
    render('Next advanced to the following source-line pause. Compare the stored values with your prediction.');
  });
  $('continue').addEventListener('click', () => {
    if (!run) return;
    const model = data.debuggerModel[run.mode];
    if (run.index >= model.frames.length) return;
    const next = model.frames.findIndex((frame, index) => index > run.index && frame.line === model.breakpoint);
    run.index = next < 0 ? model.frames.length : next;
    render('Continue executed the intervening code and reached the next visit to the breakpoint.');
  });
  $('inspect').addEventListener('click', () => {
    if (!run) return;
    const frame = data.debuggerModel[run.mode].frames[run.index];
    if (!frame) return;
    $('expression').textContent = `At this pause: total + minutesPerDay = ${frame.total + frame.minutesPerDay}. Stored total remains ${frame.total}.`;
  });
};
