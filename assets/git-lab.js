/* One tracked file: working tree, index and committed snapshot. */
'use strict';
window.setupGitLab = data => {
  const $ = suffix => document.getElementById(`${data.id}-snapshot-${suffix}`);
  const baseline = 'Hello, Java!';
  let working = baseline, staged = baseline, head = baseline, history = [baseline];
  const diff = (before, after) => before === after ? '(no changes)' : `- ${before}\n+ ${after}`;
  function render(message) {
    $('working').textContent = working;
    $('staged').textContent = staged;
    $('head').textContent = head;
    const x = staged === head ? ' ' : 'M', y = working === staged ? ' ' : 'M';
    $('status').textContent = x + y === '  ' ? '(clean)' : `${x}${y} HelloVersions.java`;
    $('working-diff').textContent = diff(staged, working);
    $('staged-diff').textContent = diff(head, staged);
    $('commit').disabled = staged === head;
    $('feedback').textContent = message;
    $('history').replaceChildren(...history.map((text, index) => {
      const li = document.createElement('li');
      li.textContent = `${index === 0 ? 'Baseline' : 'Commit ' + index}: ${text}`;
      return li;
    }));
  }
  $('form').addEventListener('submit', event => {
    event.preventDefault();
    working = $('greeting').value;
    render('Saved the working file. The staging area and history retain their earlier contents.');
  });
  $('stage').addEventListener('click', () => {
    staged = working;
    render('Selected the current saved contents. Inspect the staged diff before committing.');
  });
  $('commit').addEventListener('click', () => {
    if (staged === head) return;
    head = staged;
    history.push(head);
    render(working === head ? 'Committed the selection. The working file matches this version.' :
      'Committed the selection. A later working edit remains; inspect it, test it and stage it when ready.');
  });
  $('reset').addEventListener('click', () => {
    working = staged = head = baseline;
    history = [baseline];
    $('greeting').value = baseline;
    render('Reset the simulation to one saved baseline. No real files or history were changed.');
  });
  render('One baseline is committed. Save a new greeting, then inspect what changes.');
};
