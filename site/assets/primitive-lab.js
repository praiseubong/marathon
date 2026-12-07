'use strict';
window.setupPrimitiveLab = data => {
  const $ = suffix => document.getElementById(`${data.id}-bits-${suffix}`);
  const binary = value => value.toString(2).padStart(4, '0');
  $('form').addEventListener('submit', event => {
    event.preventDefault();
    const raw = ['value', 'mask'].map(key => $(key).value.trim());
    const [value, mask] = raw.map(Number);
    if (raw.some(text => !text) || [value, mask].some(n => !Number.isInteger(n) || n < 0 || n > 15)) {
      $('results').hidden = true;
      $('feedback').textContent = 'Enter two whole numbers from 0 to 15, then evaluate again.';
      return;
    }
    for (const [key, result] of [['and', value & mask], ['or', value | mask], ['xor', value ^ mask]]) {
      $(key + '-decimal').textContent = String(result);
      $(key + '-binary').textContent = binary(result);
    }
    $('snapshot').textContent = `Last evaluated: value ${value} = ${binary(value)}; mask ${mask} = ${binary(mask)}.`;
    $('complement').textContent = `~${value} = ${~value}. Java int complement flips all 32 bits, including the sign bit. The four-bit display above does not limit the operation.`;
    $('full').textContent = `value: ${value.toString(2).padStart(32, '0')}\n~value: ${(~value >>> 0).toString(2).padStart(32, '0')}`;
    $('results').hidden = false;
    $('feedback').textContent = 'Compare each bit column with your prediction, then explain the signed complement.';
  });
};
