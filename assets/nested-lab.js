'use strict';
window.setupNestedLab = data => {
  const $ = name => document.getElementById(`${data.id}-nest-${name}`);
  let run = null;
  function render() {
    for (const key of ['row','seat','labels','outerTests','innerSetups','innerTests','condition','action','output']) $(key).textContent = String(run[key]);
    $('next').disabled = run.phase === 'done';
  }
  $('form').addEventListener('submit', event => {
    event.preventDefault();
    const rawRows = $('rows').value.trim(), rawSeats = $('seats').value.trim();
    const rows = Number(rawRows), seats = Number(rawSeats);
    if (!/^\d+$/.test(rawRows) || !/^\d+$/.test(rawSeats) || rows > 3 || seats > 3) {
      $('feedback').className = 'feedback bad';
      $('feedback').textContent = 'Use whole numbers from 0 through 3 for both dimensions. The active trace has not changed.';
      return;
    }
    run = {rows, seats, row:'Not created yet', seat:'Not created yet', labels:0, outerTests:0, innerSetups:0, innerTests:0, condition:'Not evaluated yet', output:'', phase:'outerSetup', action:'Stored the dimensions and labels = 0. Next: set up row = 1.'};
    $('feedback').className = 'feedback';
    $('feedback').textContent = '';
    $('results').hidden = false;
    $('snapshot').textContent = `This run: rows = ${rows}; seatsPerRow = ${seats}.`;
    render();
  });
  $('next').addEventListener('click', () => {
    if (!run || run.phase === 'done') return;
    $('feedback').className = 'feedback';
    $('feedback').textContent = '';
    switch (run.phase) {
      case 'outerSetup':
        run.row = 1;
        run.phase = 'outerTest';
        run.action = 'Created row = 1 in the outer header. Next: test row <= rows.';
        break;
      case 'outerTest': {
        run.outerTests += 1;
        const enters = run.row <= run.rows;
        run.condition = `row <= rows is ${enters} (${run.row} <= ${run.rows})`;
        run.phase = enters ? 'innerSetup' : 'summary';
        run.action = enters ? 'Outer condition true. Next: create a fresh seat = 1 for this row.' : 'Outer condition false. Its counter leaves scope. Next: print the final total.';
        if (!enters) run.row = 'Out of scope';
        break;
      }
      case 'innerSetup':
        run.seat = 1;
        run.innerSetups += 1;
        run.phase = 'innerTest';
        run.action = `Created a fresh seat = 1 for row ${run.row}. Next: test seat <= seatsPerRow.`;
        break;
      case 'innerTest': {
        run.innerTests += 1;
        const enters = run.seat <= run.seats;
        run.condition = `seat <= seatsPerRow is ${enters} (${run.seat} <= ${run.seats})`;
        run.phase = enters ? 'print' : 'outerUpdate';
        run.action = enters ? 'Inner condition true. Next: print this row and seat label.' : 'Inner condition false. Its counter leaves scope. Next: update the outer row.';
        if (!enters) run.seat = 'Out of scope';
        break;
      }
      case 'print':
        run.output += `Row ${run.row} seat ${run.seat}\n`;
        run.phase = 'count';
        run.action = 'Printed the label. Next: increase labels by 1.';
        break;
      case 'count':
        run.labels += 1;
        run.phase = 'innerUpdate';
        run.action = `Stored labels = ${run.labels}. Next: update the inner seat.`;
        break;
      case 'innerUpdate':
        run.seat += 1;
        run.phase = 'innerTest';
        run.action = `Stored seat = ${run.seat}; row stays ${run.row}. Next: test the inner condition again.`;
        break;
      case 'outerUpdate':
        run.row += 1;
        run.phase = 'outerTest';
        run.action = `Stored row = ${run.row}. Next: test the outer condition before creating another seat.`;
        break;
      case 'summary':
        run.output += `Labels: ${run.labels}\n`;
        run.phase = 'done';
        run.action = 'Printed the total once after both loops. This run has ended.';
        break;
    }
    render();
  });
};
