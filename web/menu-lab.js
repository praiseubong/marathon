'use strict';
window.setupMenuLab = data => {
  const $ = name => document.getElementById(`${data.id}-menu-${name}`);
  const menu='1 - Add pages\n2 - Show summary\n0 - Finish\nChoice:\n';
  let phase='idle', entries=0, total=0, pending=0;
  const output=text => { $('output').textContent+=text; };
  function summary() { output(`Entries: ${entries}\nTotal pages: ${total}\n`); }
  function controls() {
    const waiting=phase==='choice'||phase==='pages';
    $('line').disabled=!waiting; $('submit').disabled=!waiting;
    $('next').disabled=phase!=='process-choice'&&phase!=='process-pages';
    $('entries').textContent=String(entries);$('total').textContent=String(total);
    $('label').textContent=phase==='pages' ? 'Pages input line' : 'Choice input line';
    $('state').textContent=phase==='finished' ? 'Finished: no more input is read.' : phase==='choice' ? 'Waiting for a menu choice.' : phase==='pages' ? 'Waiting for the current entry\'s pages.' : phase==='idle' ? 'Not started.' : 'Input stored; process this action next.';
  }
  function nextChoice() { output(menu);phase='choice';$('line').value=''; }
  $('start').addEventListener('click',()=>{
    entries=0;total=0;pending=0;$('output').textContent='';$('feedback').textContent='A new log starts with both totals at zero.';
    nextChoice();controls();$('line').focus();
  });
  $('form').addEventListener('submit',event=>{
    event.preventDefault();
    if(phase!=='choice'&&phase!=='pages')return;
    const raw=$('line').value.trim(),value=Number(raw);
    if(!/^[+-]?\d+$/.test(raw)||!Number.isInteger(value)||value < -100||value > 100) {
      $('feedback').textContent='For this model, submit one whole number from -100 to 100. No state or output has changed.';
      return;
    }
    pending=value;phase='process-'+phase;
    $('feedback').textContent='The input is stored. Predict the action before processing it.';controls();
  });
  $('next').addEventListener('click',()=>{
    if(phase==='process-choice') {
      if(pending===0) {summary();output('Log finished\n');phase='finished';$('feedback').textContent='Final summary printed. The log is finished; restart for a new run.';}
      else if(pending===1) {output('Pages:\n');phase='pages';$('line').value='';$('feedback').textContent='Only the add action reads pages. Both totals remain unchanged until a valid entry is processed.';}
      else {if(pending===2)summary();else output('Choose 0, 1 or 2\n');nextChoice();$('feedback').textContent='This action changed neither total. Read a fresh choice.';}
    } else if(phase==='process-pages') {
      if(pending>=0&&pending<=50) {entries+=1;total+=pending;output('Entry saved\n');$('feedback').textContent='Accepted data changed the entry count and added its contribution. Read a fresh choice.';}
      else {output('Pages must be 0 to 50\n');$('feedback').textContent='Rejected pages changed neither total. Read a fresh choice.';}
      nextChoice();
    } else return;
    controls();
  });
};
