// Unit 08 browser checks; called by the full course suite.
import {existsSync, mkdirSync, writeFileSync, readFileSync} from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';

export async function checkDecisions({command,evaluate,click,fill,go,check,screenshot,qa,wait,checks,base}) {
  const beforeDecisions=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);delete beforeDecisions.decisions;
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(beforeDecisions))});location.reload()`);await wait(300);
  await go('booleans/booleans-review');await click('a[href="#decisions"]');
  await check(`location.hash==='#decisions' && document.title==='Decisions with if/else | Java Marathon' && document.querySelectorAll('[data-decisions-step]:not([hidden])').length===1`,'Comparisons links to decisions, which opens on one small step.');
  await check(`document.querySelector('#decisions-progress-summary').textContent.includes('Not completed') && document.querySelector('#booleans-progress-summary').textContent.includes('Completed (self-reported)')`,'A five-lesson backup preserves earlier work and starts decisions incomplete.');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  const steps=await evaluate('window.DECISIONS_DATA.steps');
  for(const step of steps) {
    await go(`decisions/${step.id}`);
    await check(`document.documentElement.scrollWidth <= window.innerWidth + 1`,`Decisions step fits the mobile viewport: ${step.id}`);
    if(!step.question)continue;
    await click(`[data-decisions-check="${step.id}"] button`);
    assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent.includes('Choose an answer first')`),`Unanswered decisions checkpoint: ${step.id}`);
    for(let choice=0;choice<step.question.options.length;choice++) {
      await click(`input[name="${step.id}"][value="${choice}"]`);await click(`[data-decisions-check="${step.id}"] button`);
      assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent===${JSON.stringify(step.question.feedback[choice])} && document.querySelector('#${step.id}-feedback').classList.contains('${choice===step.question.answer?'good':'bad'}')`),`Decisions feedback mismatch: ${step.id}/${choice}`);
    }
    checks.push(`Every choice and the unanswered state works for ${step.id}.`);
  }
  await go('decisions/decisions-trace');
  await check(`document.querySelector('#decisions-branch-next').disabled && document.querySelector('#decisions-branch-results').hidden`,'The branch trace starts before any run or output.');
  for (const count of [0,9,10,20,30]) {
    const condition=count>=10, chosen=condition?'if':'else', skipped=condition?'else':'if', message=condition?'Target met':'Keep reading';
    await fill('#decisions-branch-count',String(count));await click('#decisions-branch-form button');
    await check(`document.querySelector('#decisions-branch-snapshot').textContent==='This run stores pagesRead = ${count}' && document.querySelector('#decisions-branch-output').textContent==='' && document.querySelector('#decisions-branch-condition').textContent==='Not reached'` ,`Trace ${count} starts with a fresh stored count and empty output.`);
    await click('#decisions-branch-next');
    await check(`document.querySelector('#decisions-branch-condition').textContent==='Evaluated: ${condition}' && document.querySelector('#decisions-branch-${chosen}').textContent==='Selected; not executed yet' && document.querySelector('#decisions-branch-${skipped}').textContent==='Skipped' && document.querySelector('#decisions-branch-output').textContent===''`,`Trace ${count} selects the correct body without prematurely printing.`);
    await click('#decisions-branch-next');
    await check(`document.querySelector('#decisions-branch-output').textContent===${JSON.stringify(message+'\n')} && document.querySelector('#decisions-branch-${chosen}').textContent==='Executed' && document.querySelector('#decisions-branch-after').textContent==='Not reached'`,`Trace ${count} executes only the selected message.`);
    await click('#decisions-branch-next');await click('#decisions-branch-next');
    await check(`document.querySelector('#decisions-branch-output').textContent===${JSON.stringify(message+'\nCheck finished\n')} && document.querySelector('#decisions-branch-after').textContent==='Executed' && document.querySelector('#decisions-branch-next').disabled && document.querySelector('#decisions-branch-${skipped}').textContent==='Skipped'`,`Trace ${count} continues once after the choice and finishes.`);
  }
  await fill('#decisions-branch-count','9');await evaluate(`document.querySelector('#decisions-branch-count').focus()`);
  await command('Input.dispatchKeyEvent',{type:'keyDown',key:'Enter',code:'Enter',windowsVirtualKeyCode:13,text:'\r',unmodifiedText:'\r'});
  await command('Input.dispatchKeyEvent',{type:'keyUp',key:'Enter',code:'Enter',windowsVirtualKeyCode:13});await wait(120);
  await check(`document.querySelector('#decisions-branch-snapshot').textContent==='This run stores pagesRead = 9' && !document.querySelector('#decisions-branch-next').disabled && document.querySelector('#decisions-branch-output').textContent===''`,'Keyboard Enter restarts the branch trace.');
  await fill('#decisions-branch-count','10');await click('#decisions-branch-next');await click('#decisions-branch-next');
  await check(`document.querySelector('#decisions-branch-snapshot').textContent==='This run stores pagesRead = 9' && document.querySelector('#decisions-branch-output').textContent===${JSON.stringify('Keep reading\n')}`,'Editing the count does not change the stored value of an active run.');
  await click('#decisions-branch-form button');
  await check(`document.querySelector('#decisions-branch-snapshot').textContent==='This run stores pagesRead = 10' && document.querySelector('#decisions-branch-output').textContent==='' && document.querySelector('#decisions-branch-else').textContent==='Not reached'`,'Restart takes the edited count and clears old output and branch statuses.');
  for (const value of ['', '-1', '31', '9.5']) {
    await fill('#decisions-branch-count',value);await click('#decisions-branch-form button');
    assert(await evaluate(`document.querySelector('#decisions-branch-results').hidden && document.querySelector('#decisions-branch-next').disabled && document.querySelector('#decisions-branch-output').textContent==='' && document.querySelector('#decisions-branch-feedback').classList.contains('bad')`),`Bad branch-model input accepted: ${value}`);
  }
  checks.push('Invalid branch-model inputs hide stale state, clear output and disable stepping.');
  await fill('#decisions-branch-count','10');await click('#decisions-branch-form button');
  await click('#decisions-branch-next');await click('#decisions-branch-next');await click('#decisions-branch-next');
  await check(`document.querySelector('#decisions-branch-output').textContent===${JSON.stringify('Target met\nCheck finished\n')} && !document.querySelector('#decisions-branch-results').hidden`,'The trace recovers after invalid input and agrees with the Java program.');
  await evaluate(`document.querySelector('#decisions-branch-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('decisions-model-mobile.png');
  await go('decisions');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('decisions-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await go('decisions/decisions-trace');await evaluate(`document.querySelector('#decisions-branch-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('decisions-model-desktop.png');
  await go('decisions');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('decisions-desktop.png');
  await go('decisions/decisions-build');await click('#decisions-hint');await click('#decisions-hint');await click('#decisions-hint');
  await check(`document.querySelector('#decisions-hint').disabled && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).decisions.assistance`,'Decisions hints stop after three and record assistance for this lesson.');
  await go('decisions/decisions-review');await click('#decisions-complete');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).decisions.completedAt===null`,'Decisions requires its own completed checklist.');
  await evaluate(`document.querySelectorAll('#decisions-complete-form input').forEach(input=>input.checked=true)`);await click('#decisions-complete');
  const decisionCompletion=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).decisions.completedAt`);await click('#decisions-complete');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).decisions.completedAt===${JSON.stringify(decisionCompletion)} && JSON.stringify(JSON.parse(localStorage.getItem('java-marathon-progress-v1')).input)===${JSON.stringify(JSON.stringify(beforeDecisions.input))} && JSON.stringify(JSON.parse(localStorage.getItem('java-marathon-progress-v1')).booleans)===${JSON.stringify(JSON.stringify(beforeDecisions.booleans))}`,'Decisions completion is stable and preserves earlier lesson progress.');
  await fill('#decisions-review-answer','Booked, 0');await click('#decisions-review-form button');
  await check(`document.querySelector('#decisions-review-feedback').classList.contains('good') && document.querySelectorAll('#decisions-review-dates .status-pill').length===3 && [...document.querySelectorAll('#decisions-review-dates .status-pill')].every(e=>e.textContent==='Upcoming')`,'An early decision review accepts the answer without completing future review dates.');
  await evaluate('location.reload()');await wait(300);
  await check(`document.querySelector('#decisions-progress-summary').textContent.includes('Completed (self-reported)') && document.querySelector('#decisions-progress-summary').textContent.includes('Hints / reference used')`,'Decisions completion and assistance survive reload.');
  const sixProgress=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);sixProgress.decisions.completedAt=base.toISOString();sixProgress.decisions.reviewHistory=[];
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(sixProgress))});location.reload()`);await wait(300);
  await fill('#decisions-review-answer','Full,0');await click('#decisions-review-form button');
  await check(`document.querySelector('#decisions-review-dates .status-pill').textContent==='Needs another try'`,'An incorrect overdue decision review records a retry need.');
  await fill('#decisions-review-answer','Booked,0');await click('#decisions-review-form button');
  await check(`document.querySelector('#decisions-review-dates .status-pill').textContent==='Attempt recorded' && document.querySelectorAll('#decisions-review-dates .status-pill')[1].textContent==='Upcoming' && JSON.stringify(JSON.parse(localStorage.getItem('java-marathon-progress-v1')).input)===${JSON.stringify(JSON.stringify(beforeDecisions.input))}`,'A corrected decision review repairs its own slot without changing input progress.');
  await go('revision');
  const sixDirectory=path.join(qa,`six-lessons-${Date.now()}`);mkdirSync(sixDirectory,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:sixDirectory});await click('#export-progress');
  const sixPath=path.join(sixDirectory,'java-marathon-progress.json');for(let i=0;i<100&&!existsSync(sixPath);i++)await wait(100);
  assert(existsSync(sixPath) && JSON.parse(readFileSync(sixPath,'utf8')).decisions.completedAt && JSON.parse(readFileSync(sixPath,'utf8')).input.completedAt,'Six lessons exported.');checks.push('The progress backup includes all six lesson records.');
  const decisionRoot=await command('DOM.getDocument');const decisionImport=await command('DOM.querySelector',{nodeId:decisionRoot.root.nodeId,selector:'#import-progress'});
  const savedBeforeBadDecision=await evaluate(`localStorage.getItem('java-marathon-progress-v1')`);
  const badDecisionPath=path.join(qa,'bad-decisions-progress.json');writeFileSync(badDecisionPath,JSON.stringify({...sixProgress,decisions:{...sixProgress.decisions,assistance:'yes'}}));
  await command('DOM.setFileInputFiles',{nodeId:decisionImport.nodeId,files:[badDecisionPath]});await wait(120);
  await check(`document.querySelector('#import-feedback').textContent.includes('decisions progress is invalid') && document.querySelector('#import-preview').hidden && localStorage.getItem('java-marathon-progress-v1')===${JSON.stringify(savedBeforeBadDecision)}`,'Malformed decisions progress cannot overwrite saved work.');
  const fiveLegacyPath=path.join(qa,'five-lesson-legacy.json');writeFileSync(fiveLegacyPath,JSON.stringify(beforeDecisions));
  await command('DOM.setFileInputFiles',{nodeId:decisionImport.nodeId,files:[fiveLegacyPath]});await wait(120);await click('#confirm-import');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).decisions.completedAt===null && [...document.querySelectorAll('#decisions-complete-form input')].every(input=>!input.checked) && JSON.stringify(JSON.parse(localStorage.getItem('java-marathon-progress-v1')).input)===${JSON.stringify(JSON.stringify(beforeDecisions.input))}`,'An older five-lesson backup preserves input and clears the missing decisions record.');
  await command('DOM.setFileInputFiles',{nodeId:decisionImport.nodeId,files:[sixPath]});await wait(120);await click('#confirm-import');
  await check(`document.querySelector('#decisions-progress-summary').textContent.includes('Completed (self-reported)') && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).decisions.reviewHistory.length===2`,'A six-lesson backup restores decisions completion and review attempts.');
  await click('#open-search');await fill('#lesson-search','decisions');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);await click('#search-results a');
  await check(`location.hash==='#decisions' && !document.querySelector('#search-dialog').open`,'Search opens the delivered decisions lesson.');


}
