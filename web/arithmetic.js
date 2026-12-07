/* Unit 4 interactions share the course's validated progress backup. */
'use strict';
window.setupArithmetic = ({getState, save, feedback, reviewStatuses}) => {
  const data = window.ARITHMETIC_DATA;
  const $ = selector => document.querySelector(selector);
  const $$ = selector => [...document.querySelectorAll(selector)];
  let hintIndex = 0;

  function navigate(section) {
    const selected = data.steps.find(step => step.id === section)?.id || data.steps[0].id;
    $$('[data-arithmetic-step]').forEach(step => { step.hidden = step.id !== selected; });
    $$('[data-arithmetic-link]').forEach(link => {
      if (link.dataset.arithmeticLink === selected) link.setAttribute('aria-current', 'step');
      else link.removeAttribute('aria-current');
    });
  }
  $$('[data-arithmetic-check]').forEach(form => form.addEventListener('submit', event => {
    event.preventDefault();
    const step = data.steps.find(step => step.id === form.dataset.arithmeticCheck);
    const selected = form.querySelector('input:checked');
    const target = $(`#${step.id}-feedback`);
    if (!selected) { feedback(target, 'Choose an answer first. Reread the example if you need it.', false); return; }
    const index = Number(selected.value);
    feedback(target, step.question.feedback[index], index === step.question.answer);
  }));
  function drawGroups(items, size) {
    const full = Math.trunc(items / size), left = items % size;
    $('#packing-full').textContent = full;
    $('#packing-left').textContent = left;
    $('#packing-explanation').textContent = `${full} full bags use ${full * size} pencils; ${left} pencils remain. ${full} * ${size} + ${left} = ${items}.`;
    const groups = $('#packing-groups'); groups.replaceChildren();
    for (let group = 0; group < full + Number(left > 0); group++) {
      const span = document.createElement('span'); span.className = 'packing-group';
      const count = group < full ? size : left;
      span.textContent = `${group < full ? 'Bag' : 'Left'}: ${'●'.repeat(count)}`;
      groups.append(span);
    }
  }
  $('#packing-form').addEventListener('submit', event => {
    event.preventDefault();
    const itemsText = $('#packing-items').value.trim(), sizeText = $('#packing-size').value.trim();
    const items = Number(itemsText), size = Number(sizeText);
    if (!itemsText || !sizeText || !Number.isInteger(items) || !Number.isInteger(size) || items < 0 || items > 60 || size < 1 || size > 10) {
      $('#packing-results').hidden = true;
      feedback($('#packing-feedback'), 'Use a whole-number pencil count from 0 to 60 and a whole-number bag size from 1 to 10. A bag size of zero cannot be used for division.', false);
      return;
    }
    drawGroups(items, size); $('#packing-results').hidden = false;
    feedback($('#packing-feedback'), 'Compare the full bags and leftover pencils with your prediction.', true);
  });
  $('#arithmetic-hint').addEventListener('click', () => {
    const hints = data.steps.find(step => step.hints).hints;
    $('#arithmetic-hint-text').textContent = `Hint ${hintIndex + 1}: ${hints[hintIndex]}`;
    hintIndex = Math.min(hintIndex + 1, hints.length);
    $('#arithmetic-hint').disabled = hintIndex === hints.length;
    $('#arithmetic-hint').textContent = hintIndex === hints.length ? 'All hints shown' : 'Show the next hint';
    getState().assistance = true; save();
  });
  $('#arithmetic-reference').addEventListener('toggle', () => {
    if ($('#arithmetic-reference').open) { getState().assistance = true; save(); }
  });
  $('#arithmetic-complete-form').addEventListener('submit', event => {
    event.preventDefault();
    const checks = $$('#arithmetic-complete-form input').map(input => input.checked);
    if (!checks.every(Boolean)) return;
    const state = getState(); state.checks = checks;
    if (!state.completedAt) state.completedAt = new Date().toISOString();
    save();
  });
  $('#arithmetic-review-form').addEventListener('submit', event => {
    event.preventDefault();
    const correct = $('#arithmetic-review-answer').value.replace(/\s/g, '') === data.review.answer;
    const state = getState();
    state.reviewHistory.push({at: new Date().toISOString(), correct});
    state.reviewHistory = state.reviewHistory.slice(-100);
    feedback($('#arithmetic-review-feedback'), correct ? `${data.review.explanation} Your attempt is recorded; early practice does not complete future reviews.` : 'Count complete groups of 4 first, then the remaining seats. Enter full rows first, followed by leftover seats.', correct);
    save();
  });
  function render() {
    const state = getState();
    $('#arithmetic-progress-summary').textContent = `${state.completedAt ? 'Completed (self-reported)' : 'Not completed'} · ${state.assistance ? 'Hints / reference used' : 'No help recorded'}`;
    $('#arithmetic-complete').textContent = state.completedAt ? 'Arithmetic completion saved' : 'Complete arithmetic & schedule review';
    $('#arithmetic-completion-feedback').textContent = state.completedAt ? 'Your self-reported completion is saved. Repeating this action will not reset the review dates.' : '';
    $$('#arithmetic-complete-form input').forEach((input, index) => { if (state.completedAt) input.checked = state.checks[index]; });
    const dates = $('#arithmetic-review-dates'); dates.replaceChildren();
    if (!state.completedAt) {
      const p = document.createElement('p'); p.textContent = 'Complete this lesson when ready to schedule reviews after 1, 7 and 30 calendar days.'; dates.append(p);
    } else {
      reviewStatuses(state).forEach(({offset, date, status}) => {
        const row = document.createElement('div'); row.className = 'review-item';
        const label = document.createElement('span'); label.textContent = `+${offset} day${offset > 1 ? 's' : ''} · ${date.toLocaleDateString(undefined, {day:'numeric',month:'short',year:'numeric'})}`;
        const badge = document.createElement('span'); badge.className = 'status-pill'; badge.textContent = status;
        row.append(label,badge); dates.append(row);
      });
    }
  }
  function restore() {
    $$('#arithmetic-complete-form input').forEach((input, index) => { input.checked = getState().checks[index]; });
    render();
  }
  drawGroups(17, 5); navigate();
  return {navigate, render, restore};
};
