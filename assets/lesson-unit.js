/* Common interactions for additional small-step lessons. */
'use strict';
window.setupLessonUnit = (data, {getState, save, feedback, reviewStatuses}) => {
  const uid = data.id;
  const $ = suffix => document.getElementById(`${uid}-${suffix}`);
  const all = selector => [...document.querySelectorAll(selector)];
  let hintIndex = 0;
  $('support')?.addEventListener('click', () => { getState().assistance = true; save(); });
  if ($('test-form')) window.setupBoundaryLab(data);
  if ($('loop-form')) window.setupLoopLab(data);
  if ($('for-form')) window.setupForLab(data);
  if ($('stream-form')) window.setupInputLoopLab(data);
  if ($('nest-form')) window.setupNestedLab(data);
  if ($('pause-form')) window.setupDebuggerLab(data);
  if ($('call-form')) window.setupMethodLab(data);
  if ($('menu-form')) window.setupMenuLab(data);
  if ($('snapshot-form')) window.setupGitLab(data);
  if ($('update-form')) window.setupChoicesLab(data);
  if ($('bits-form')) window.setupPrimitiveLab(data);
  if ($('work-form')) window.setupAlgorithmLab(data);
  if ($('remote-lab')) window.setupRemoteLab(data);
  if ($('evidence-lab')) window.setupGateRecovery(data);
  if ($('bank-lab')) window.setupGateBank(data,()=>{getState().assistance=true;save();});
  function navigate(section) {
    const selected = data.steps.find(step => step.id === section)?.id || data.steps[0].id;
    all(`[data-${uid}-step]`).forEach(step => { step.hidden = step.id !== selected; });
    all(`[data-${uid}-link]`).forEach(link => {
      if (link.getAttribute(`data-${uid}-link`) === selected) link.setAttribute('aria-current', 'step');
      else link.removeAttribute('aria-current');
    });
  }
  all(`[data-${uid}-check]`).forEach(form => form.addEventListener('submit', event => {
    event.preventDefault();
    const step = data.steps.find(step => step.id === form.getAttribute(`data-${uid}-check`));
    const selected = form.querySelector('input:checked');
    const target = document.getElementById(`${step.id}-feedback`);
    if (!selected) { feedback(target, 'Choose an answer first. Reread the example if you need it.', false); return; }
    const index = Number(selected.value);
    feedback(target, step.question.feedback[index], index === step.question.answer);
  }));
  if ($('console-form')) {
    let waiting = false;
    $('console-start').addEventListener('click', () => {
      waiting = true;
      $('console-state').textContent = 'Waiting at input.nextLine(): type a line and press Enter.';
      $('console-output').textContent = 'Reader name:\n';
      $('console-value').textContent = 'Not read yet';
      $('console-line').value = '';
      $('console-line').disabled = false;
      $('console-submit').disabled = false;
      $('console-start').textContent = 'Run again / restart';
      $('console-line').focus();
    });
    $('console-form').addEventListener('submit', event => {
      event.preventDefault();
      if (!waiting) return;
      const line = $('console-line').value;
      waiting = false;
      $('console-value').textContent = JSON.stringify(line);
      $('console-output').textContent = `Reader name:\n${line}\n`;
      $('console-state').textContent = 'Finished: the line was stored, then println displayed it. Run again to supply another answer.';
      $('console-line').disabled = true;
      $('console-submit').disabled = true;
    });
  }
  if ($('branch-form')) {
    let phase = -1, pages = 0, selected = '';
    $('branch-form').addEventListener('submit', event => {
      event.preventDefault();
      const raw = $('branch-count').value.trim(), value = Number(raw);
      phase = -1;
      $('branch-output').textContent = '';
      $('branch-next').disabled = true;
      if (!raw || !Number.isInteger(value) || value < 0 || value > 30) {
        $('branch-results').hidden = true;
        feedback($('branch-feedback'), 'Use a whole number from 0 to 30 for this first reading decision. Correct the count and start again.', false);
        return;
      }
      pages = value; selected = ''; phase = 0;
      for (const key of ['condition', 'if', 'else', 'after']) $('branch-' + key).textContent = 'Not reached';
      $('branch-snapshot').textContent = `This run stores pagesRead = ${pages}`;
      $('branch-results').hidden = false;
      $('branch-next').disabled = false;
      feedback($('branch-feedback'), 'Ready after input. No condition has been evaluated and no message has printed yet.', true);
    });
    $('branch-next').addEventListener('click', () => {
      if (phase < 0 || phase > 2) return;
      if (phase === 0) {
        const condition = pages >= 10;
        selected = condition ? 'if' : 'else';
        $('branch-condition').textContent = `Evaluated: ${condition}`;
        $('branch-if').textContent = condition ? 'Selected; not executed yet' : 'Skipped';
        $('branch-else').textContent = condition ? 'Skipped' : 'Selected; not executed yet';
        feedback($('branch-feedback'), `${pages} >= 10 is ${condition}. The ${selected} body is selected. Advance to execute its message.`, true);
      } else if (phase === 1) {
        const message = selected === 'if' ? 'Target met' : 'Keep reading';
        $('branch-' + selected).textContent = 'Executed';
        $('branch-output').textContent = message + '\n';
        feedback($('branch-feedback'), `Printed ${message}. The other body stays skipped. Next comes the statement after the choice.`, true);
      } else {
        $('branch-after').textContent = 'Executed';
        $('branch-output').textContent += 'Check finished\n';
        $('branch-next').disabled = true;
        feedback($('branch-feedback'), 'Printed Check finished after the choice. This trace is finished; restart for a new run.', true);
      }
      phase += 1;
    });
  }
  if ($('conditions-form')) {
    $('conditions-form').addEventListener('submit', event => {
      event.preventDefault();
      const raw = $('condition-count').value.trim();
      const count = Number(raw);
      if (!raw || !Number.isInteger(count) || count < -5 || count > 30) {
        $('conditions-results').hidden = true;
        feedback($('conditions-feedback'), 'Enter a whole number from -5 to 30. Negative values are allowed here so you can test a rejected count.', false);
        return;
      }
      const lower = count >= 10, upper = count <= 20;
      const inside = lower && upper;
      const outside = count < 10 || count > 20;
      for (const [key, value] of Object.entries({lower, upper, inside, outside, not: !inside})) {
        $('condition-' + key).textContent = String(value);
      }
      $('condition-snapshot').textContent = `Last evaluated pagesRead: ${count}`;
      $('condition-explanation').textContent = inside
        ? `${count} meets both inclusive limits. inRange is true, outsideRange is false, and !inRange is false.`
        : `${count} fails the ${lower ? 'upper' : 'lower'} limit. inRange is false, outsideRange is true, and !inRange is true.`;
      $('conditions-results').hidden = false;
      feedback($('conditions-feedback'), 'Compare these answers with your prediction. Explain the condition that changed.', true);
    });
  }
  if ($('lab-form')) {
    const formatDouble = value => Number.isInteger(value) ? value.toFixed(1) : String(value);
    function calculate(total, sessions) {
      const truncated = Math.trunc(total / sessions);
      const fractional = total / sessions;
      $('integer-result').textContent = formatDouble(truncated);
      $('late-result').textContent = formatDouble(truncated);
      $('early-result').textContent = formatDouble(fractional);
      $('lab-explanation').textContent = `Integer division first: ${total} / ${sessions} gives ${truncated}, then conversion stores ${formatDouble(truncated)}. Convert an operand first: ${formatDouble(total)} / ${sessions} gives ${formatDouble(fractional)}. The original int values remain ${total} and ${sessions}.`;
    }
    $('lab-form').addEventListener('submit', event => {
      event.preventDefault();
      const totalText = $('total').value.trim(), sessionsText = $('sessions').value.trim();
      const total = Number(totalText), sessions = Number(sessionsText);
      if (!totalText || !sessionsText || !Number.isInteger(total) || !Number.isInteger(sessions) || total < 0 || total > 100 || sessions < 1 || sessions > 10) {
        $('lab-results').hidden = true;
        feedback($('lab-feedback'), 'Use whole numbers: 0-100 points and 1-10 sessions. An average needs a positive session count in this lesson.', false);
        return;
      }
      calculate(total, sessions); $('lab-results').hidden = false;
      feedback($('lab-feedback'), 'Compare the operation order with your prediction.', true);
    });
    calculate(7, 2);
  }
  $('hint').addEventListener('click', () => {
    const hints = data.steps.find(step => step.hints).hints;
    if (hintIndex >= hints.length) return;
    $('hint-text').textContent = `Hint ${hintIndex + 1}: ${hints[hintIndex++]}`;
    $('hint').disabled = hintIndex === hints.length;
    $('hint').textContent = hintIndex === hints.length ? 'All hints shown' : 'Show the next hint';
    getState().assistance = true; save();
  });
  $('reference').addEventListener('toggle', () => { if ($('reference').open) { getState().assistance = true; save(); } });
  $('complete-form').addEventListener('submit', event => {
    event.preventDefault();
    const checks = [...$('complete-form').querySelectorAll('input')].map(input => input.checked);
    if (!checks.every(Boolean)) return;
    const state = getState(); state.checks = checks;
    if (!state.completedAt) state.completedAt = new Date().toISOString();
    save();
  });
  $('review-form').addEventListener('submit', event => {
    event.preventDefault();
    const correct = $('review-answer').value.replace(/\s/g, '') === data.review.answer;
    const state = getState(); state.reviewHistory.push({at: new Date().toISOString(), correct}); state.reviewHistory = state.reviewHistory.slice(-100);
    feedback($('review-feedback'), correct ? `${data.review.explanation} Attempt recorded; early practice does not complete future reviews.` : data.review.incorrect, correct);
    save();
  });
  function render() {
    const state = getState();
    $('progress-summary').textContent = `${state.completedAt ? 'Completed (self-reported)' : 'Not completed'} · ${state.assistance ? (data.supportPrompt ? 'Support / references recorded' : 'Hints / reference used') : 'No help recorded'}`;
    $('complete').textContent = state.completedAt ? 'Lesson completion saved' : (data.completionLabel || 'Complete this lesson & schedule review');
    if ($('support-feedback')) $('support-feedback').textContent = state.assistance ? 'Support or reference use recorded. Keep details and timing in your written record.' : 'No support recorded yet.';
    $('completion-feedback').textContent = state.completedAt ? 'Your self-reported completion is saved. Repeating this action will not reset the review dates.' : '';
    if (state.completedAt) [...$('complete-form').querySelectorAll('input')].forEach((input, index) => { input.checked = state.checks[index]; });
    const dates = $('review-dates'); dates.replaceChildren();
    if (!state.completedAt) {
      const p = document.createElement('p'); p.textContent = 'Complete this lesson when ready to schedule reviews after 1, 7 and 30 calendar days.'; dates.append(p);
    } else reviewStatuses(state).forEach(({offset, date, status}) => {
      const row = document.createElement('div'); row.className = 'review-item';
      const label = document.createElement('span'); label.textContent = `+${offset} day${offset > 1 ? 's' : ''} · ${date.toLocaleDateString(undefined, {day:'numeric',month:'short',year:'numeric'})}`;
      const badge = document.createElement('span'); badge.className = 'status-pill'; badge.textContent = status;
      row.append(label,badge); dates.append(row);
    });
  }
  function restore() { [...$('complete-form').querySelectorAll('input')].forEach((input, index) => { input.checked = getState().checks[index]; }); render(); }
  navigate();
  return {navigate, render, restore};
};
