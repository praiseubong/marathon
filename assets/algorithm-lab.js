'use strict';
window.setupAlgorithmLab = data => {
  const $ = key => document.getElementById(`${data.id}-work-${key}`);
  $('form').addEventListener('submit', event => {
    event.preventDefault();
    const raw = $('limit').value.trim(), n = Number(raw);
    if (!raw || !Number.isInteger(n) || n < 0 || n > 10) {
      $('results').hidden = true;
      $('feedback').textContent = 'Enter a whole number from 0 to 10, then compare again.';
      return;
    }
    for (const [suffix, limit] of [['base', n], ['double', 2*n]]) {
      $('sequential-body-'+suffix).textContent = String(2*limit);
      $('sequential-tests-'+suffix).textContent = String(2*(limit+1));
      $('nested-body-'+suffix).textContent = String(limit*limit);
      $('nested-tests-'+suffix).textContent = String((limit+1)*(limit+1));
    }
    $('base-title').textContent = `n = ${n}`;
    $('double-title').textContent = `Twice n = ${2*n}`;
    $('snapshot').textContent = `Last evaluated n: ${n}. Each shape uses its stated fixed bounds.`;
    $('explanation').textContent = n === 0
      ? 'Zero gives no body visits. The two sequential loops each fail their first test; the nested outer loop fails once, so its inner loop never starts.'
      : 'Doubling n doubles sequential body visits and quadruples fixed square body visits. Final false tests add work, so condition totals do not scale by exactly the same factor. Derive changing inner bounds and early exits separately.';
    $('results').hidden = false;
    $('feedback').textContent = 'Compare with your prediction. Explain the final false tests and every inner restart.';
  });
};
