/* Practice evidence is local and self-reported; Java runs in the learner's IDE. */
'use strict';
window.validateMissionProgress = value => {
  if (value === undefined) return {};
  if (!value || typeof value !== 'object' || Array.isArray(value)) throw Error('The mission progress is invalid.');
  const result = {};
  const allowed = new Set(window.MISSION_DATA.missions.map(m => m.id));
  for (const [id, entry] of Object.entries(value)) {
    if (!allowed.has(id) || !entry || !Array.isArray(entry.checks) || entry.checks.length !== 3 || !entry.checks.every(v => typeof v === 'boolean') || typeof entry.notes !== 'string' || entry.notes.length > 4000 || typeof entry.output !== 'string' || entry.output.length > 8000 || (entry.completedAt !== null && (typeof entry.completedAt !== 'string' || !/^\d{4}-\d{2}-\d{2}T/.test(entry.completedAt) || !Number.isFinite(Date.parse(entry.completedAt)) || !entry.checks.every(Boolean) || !entry.notes.trim()))) throw Error('The mission progress is invalid.');
    result[id] = {checks: [...entry.checks], notes: entry.notes, output: entry.output, completedAt: entry.completedAt};
  }
  return result;
};

window.setupMissions = ({getState, save}) => {
  const bank = window.MISSION_DATA.missions;
  const normalise = text => text.replace(/\r\n?/g, '\n').trimEnd();
  const entryFor = id => getState().missions[id];
  const cards = [...document.querySelectorAll('[data-mission]')];
  function compare(mission, output, target) {
    const expected = mission.cases[0].output;
    const matches = normalise(output) === normalise(expected);
    target.textContent = matches ? 'The sample output matches. Run the other cases in IntelliJ and explain your code too.' : 'The sample differs. Compare input, line order, spelling and calculations with case 1. Paste program output without the command or typed input.';
    target.className = 'feedback ' + (matches ? 'good' : 'bad');
    return matches;
  }
  function render() {
    const recorded = bank.filter(m => entryFor(m.id)?.completedAt).length;
    document.getElementById('mission-total').textContent = `${recorded} of ${bank.length} missions recorded`;
    document.getElementById('mission-progress').value = recorded;
    const next = bank.find(m => !entryFor(m.id)?.completedAt);
    document.getElementById('mission-next').textContent = next ? `Next practice stop: Unit ${next.unit} — ${next.title}. Read its lesson step first.` : 'Your practice trail is recorded. Return for the remixes and fresh delayed tasks.';
    document.querySelectorAll('[data-mission-status]').forEach(label => {
      const entry = entryFor(label.dataset.missionStatus);
      label.textContent = entry?.completedAt ? 'Practice recorded' : entry ? 'In progress' : 'Not recorded';
      label.classList.toggle('is-recorded', !!entry?.completedAt);
    });
  }
  function restore() {
    for (const card of cards) {
      const entry = entryFor(card.dataset.mission);
      card.querySelectorAll('input[type=checkbox]').forEach((input, i) => { input.checked = entry?.checks[i] || false; });
      card.querySelector('[data-mission-notes]').value = entry?.notes || '';
      const output = card.querySelector('[data-mission-output]');
      if (output) output.value = entry?.output || '';
      card.querySelector('[data-mission-feedback]').textContent = entry?.completedAt ? 'Your practice evidence is recorded. Keep the real source and results in your project.' : '';
      const comparison = card.querySelector('[data-mission-comparison]');
      if (comparison) comparison.textContent = '';
    }
    render();
  }
  for (const card of cards) {
    const mission = bank.find(m => m.id === card.dataset.mission);
    const form = card.querySelector('[data-mission-form]');
    card.querySelector('[data-compare-mission]')?.addEventListener('click', () => compare(mission, card.querySelector('[data-mission-output]').value, card.querySelector('[data-mission-comparison]')));
    form.addEventListener('submit', event => {
      event.preventDefault();
      const draft = !!event.submitter?.hasAttribute('data-mission-draft');
      const notes = card.querySelector('[data-mission-notes]').value;
      const output = card.querySelector('[data-mission-output]')?.value || '';
      const checks = [...card.querySelectorAll('input[type=checkbox]')].map(input => input.checked);
      const target = card.querySelector('[data-mission-feedback]');
      if (!draft && (!checks.every(Boolean) || !notes.trim())) {
        target.textContent = 'Write your evidence and confirm the three practice checks first.';
        return;
      }
      if (!draft && mission.cases.length && !compare(mission, output, card.querySelector('[data-mission-comparison]'))) {
        target.textContent = 'Correct the sample output before recording this mission. You can save a draft while you investigate.';
        return;
      }
      getState().missions[mission.id] = {checks, notes, output, completedAt: draft ? null : new Date().toISOString()};
      save();
      render();
      target.textContent = draft ? 'Work in progress saved. Return after your next IntelliJ run.' : 'Mission recorded. You wrote, tested and explained your work. Try the remix after a break.';
      target.className = 'feedback good';
    });
  }
  document.getElementById('missions-filter').addEventListener('change', event => {
    document.querySelectorAll('[data-mission-unit]').forEach(group => { group.hidden = event.target.value !== 'all' && group.dataset.missionUnit !== event.target.value; });
  });
  restore();
  return {restore, render};
};
