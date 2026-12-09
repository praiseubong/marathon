/* A fixed test-selection model; never executes submitted code. */
'use strict';
window.setupBoundaryLab = data => {
  const $ = suffix => document.getElementById(`${data.id}-${suffix}`);
  const form = $('test-form');
  function clearResults(message) {
    $('test-results').hidden = true;
    $('test-rows').replaceChildren();
    $('test-feedback').className = 'feedback';
    $('test-feedback').textContent = message;
  }
  form.addEventListener('change', () => clearResults('Selection changed. Run the selected tests to obtain new results.'));
  form.addEventListener('submit', event => {
    event.preventDefault();
    const version = $('test-version').value;
    const chosen = new Set([...form.querySelectorAll('input:checked')].map(input => Number(input.value)));
    const cases = data.labCases.filter(test => chosen.has(test.value));
    if (!cases.length || !['original', 'repaired'].includes(version)) {
      clearResults('Choose a version and at least one page count before running.');
      $('test-feedback').classList.add('bad');
      return;
    }
    const rows = $('test-rows'); rows.replaceChildren();
    let failures = 0;
    for (const test of cases) {
      const pages = test.value;
      let actual;
      if (pages < 0) actual = 'Enter zero or more pages';
      else if (pages >= 20) actual = 'Stretch target met';
      else if (version === 'original' ? pages > 10 : pages >= 10) actual = 'Target met';
      else actual = 'Keep reading';
      const matches = actual === test.expected;
      if (!matches) failures += 1;
      const row = document.createElement('tr');
      row.dataset.case = String(pages);
      row.dataset.result = matches ? 'match' : 'different';
      for (const value of [String(pages), test.expected, actual, matches ? 'MATCH' : 'DIFFERS']) {
        const cell = document.createElement('td'); cell.textContent = value; row.append(cell);
      }
      rows.append(row);
    }
    $('test-snapshot').textContent = `${version === 'original' ? 'Original' : 'Repaired'} version; tested page counts: ${cases.map(test => test.value).join(', ')}.`;
    $('test-feedback').className = `feedback ${failures ? 'bad' : 'good'}`;
    $('test-feedback').textContent = failures
      ? `${failures} mismatch in ${cases.length} selected cases. Compare expected and actual, then trace the first wrong condition.`
      : `All ${cases.length} selected cases match. That shows the code works for these cases; also check the exact boundaries and explain the code before deciding it is right.`;
    $('test-results').hidden = false;
  });
};
