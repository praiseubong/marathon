import {existsSync,mkdirSync,writeFileSync,readFileSync} from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';

export async function checkFor({command,evaluate,click,fill,go,check,screenshot,qa,wait,checks,base}) {
  const prior=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);delete prior.forLoops;
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(prior))});location.reload()`);await wait(300);
  await go('loops/loops-review');await click('a[href="#for-loops"]');
  await check(`location.hash==='#for-loops' && document.title==='Counted loops with for | Java Marathon' && document.querySelectorAll('[data-for-loops-step]:not([hidden])').length===1`, 'While links to the for lesson, opening one small step.');
  await check(`document.querySelector('#for-loops-progress-summary').textContent.includes('Not completed') && document.querySelector('#loops-progress-summary').textContent.includes('Completed (self-reported)')`, 'An older nine-record backup starts for incomplete and preserves while progress.');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  for(const step of await evaluate('window.FOR_DATA.steps')) {
    await go(`for-loops/${step.id}`);
    await check(`document.documentElement.scrollWidth<=window.innerWidth+1`, `For step fits the mobile viewport: ${step.id}`);
    if(!step.question)continue;
    await click(`[data-for-loops-check="${step.id}"] button`);
    assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent.includes('Choose an answer first')`));
    for(let choice=0;choice<step.question.options.length;choice++) {
      await click(`input[name="${step.id}"][value="${choice}"]`);await click(`[data-for-loops-check="${step.id}"] button`);
      assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent===${JSON.stringify(step.question.feedback[choice])} && document.querySelector('#${step.id}-feedback').classList.contains('${choice===step.question.answer?'good':'bad'}')`),`${step.id}/${choice}`);
    }
    checks.push(`All choices and the unanswered state work for ${step.id}.`);
  }
  await go('for-loops/for-trace');
  await check(`document.querySelector('#for-loops-for-results').hidden && document.querySelector('#for-loops-for-next').disabled`, 'The for model starts without fabricated trace results.');
  for(const limit of [0,1,2,3,4]) {
    await fill('#for-loops-for-count',String(limit));await click('#for-loops-for-form button');
    await check(`document.querySelector('#for-loops-for-round').textContent==='Not initialised' && document.querySelector('#for-loops-for-tests').textContent==='0' && document.querySelector('#for-loops-for-updates').textContent==='0' && document.querySelector('#for-loops-for-output').textContent===''`, `For limit ${limit} begins before header setup.`);
    await click('#for-loops-for-next');
    await check(`document.querySelector('#for-loops-for-round').textContent==='1' && document.querySelector('#for-loops-for-tests').textContent==='0' && document.querySelector('#for-loops-for-visits').textContent==='0' && document.querySelector('#for-loops-for-updates').textContent==='0'`, `For limit ${limit} executes setup separately from the first test.`);
    let output='';
    for(let round=1;round<=limit;round++) {
      await click('#for-loops-for-next');
      assert(await evaluate(`document.querySelector('#for-loops-for-condition').textContent==='${round} <= ${limit} is true' && document.querySelector('#for-loops-for-tests').textContent==='${round}' && document.querySelector('#for-loops-for-visits').textContent==='${round}' && document.querySelector('#for-loops-for-updates').textContent==='${round-1}' && document.querySelector('#for-loops-for-output').textContent===${JSON.stringify(output)}`));
      await click('#for-loops-for-next');output+=round+'\n';
      assert(await evaluate(`document.querySelector('#for-loops-for-round').textContent==='${round}' && document.querySelector('#for-loops-for-updates').textContent==='${round-1}' && document.querySelector('#for-loops-for-output').textContent===${JSON.stringify(output)}`));
      await click('#for-loops-for-next');
      assert(await evaluate(`document.querySelector('#for-loops-for-round').textContent==='${round+1}' && document.querySelector('#for-loops-for-tests').textContent==='${round}' && document.querySelector('#for-loops-for-updates').textContent==='${round}' && document.querySelector('#for-loops-for-output').textContent===${JSON.stringify(output)}`));
    }
    await click('#for-loops-for-next');
    await check(`document.querySelector('#for-loops-for-condition').textContent==='${limit+1} <= ${limit} is false' && document.querySelector('#for-loops-for-tests').textContent==='${limit+1}' && document.querySelector('#for-loops-for-visits').textContent==='${limit}' && document.querySelector('#for-loops-for-updates').textContent==='${limit}' && document.querySelector('#for-loops-for-round').textContent==='Out of scope' && document.querySelector('#for-loops-for-output').textContent===${JSON.stringify(output)}`, `For limit ${limit} skips body and update at the false test and ends counter scope.`);
    await click('#for-loops-for-next');await click('#for-loops-for-next');
    await check(`document.querySelector('#for-loops-for-output').textContent===${JSON.stringify(output+'Finished\n')} && document.querySelector('#for-loops-for-next').disabled`, `For limit ${limit} prints Finished once and matches the tested Java output.`);
  }
  await fill('#for-loops-for-count','2');await click('#for-loops-for-form button');await fill('#for-loops-for-count','4');await click('#for-loops-for-next');await click('#for-loops-for-next');
  await check(`document.querySelector('#for-loops-for-snapshot').textContent==='This run stores limit = 2.' && document.querySelector('#for-loops-for-condition').textContent==='1 <= 2 is true'`, 'Editing the next limit preserves an active for trace.');
  await click('#for-loops-for-form button');
  await check(`document.querySelector('#for-loops-for-snapshot').textContent==='This run stores limit = 4.' && document.querySelector('#for-loops-for-round').textContent==='Not initialised' && document.querySelector('#for-loops-for-tests').textContent==='0' && document.querySelector('#for-loops-for-output').textContent===''`, 'For restart uses the edited limit and resets all execution state.');
  for(const value of ['','-1','5','1.5']) {
    await fill('#for-loops-for-count',value);await click('#for-loops-for-form button');
    assert(await evaluate(`document.querySelector('#for-loops-for-results').hidden && document.querySelector('#for-loops-for-next').disabled && document.querySelector('#for-loops-for-output').textContent==='' && document.querySelector('#for-loops-for-feedback').classList.contains('bad')`),value);
  }
  checks.push('Invalid for-model inputs hide stale results, clear output and disable stepping.');
  await fill('#for-loops-for-count','1');await evaluate(`document.querySelector('#for-loops-for-count').focus()`);
  await command('Input.dispatchKeyEvent',{type:'keyDown',key:'Enter',code:'Enter',windowsVirtualKeyCode:13,text:'\r',unmodifiedText:'\r'});await command('Input.dispatchKeyEvent',{type:'keyUp',key:'Enter',code:'Enter',windowsVirtualKeyCode:13});await wait(100);
  await check(`!document.querySelector('#for-loops-for-results').hidden && document.querySelector('#for-loops-for-round').textContent==='Not initialised' && !document.querySelector('#for-loops-for-next').disabled`, 'Keyboard submission restarts for after invalid input.');
  for(let action=0;action<5;action++)await click('#for-loops-for-next');
  await evaluate(`document.querySelector('#for-loops-for-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('for-model-mobile.png');
  await evaluate(`document.querySelector('#for-loops-for-results').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('for-state-mobile.png');
  await go('for-loops');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('for-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await go('for-loops/for-trace');await evaluate(`document.querySelector('#for-loops-for-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('for-model-desktop.png');
  await go('for-loops');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('for-desktop.png');
  await go('for-loops/for-build');await click('#for-loops-hint');await click('#for-loops-hint');await click('#for-loops-hint');
  await check(`document.querySelector('#for-loops-hint').disabled && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).forLoops.assistance`, 'For hints stop after three and record assistance for this lesson.');
  await go('for-loops/for-review');await click('#for-loops-complete');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).forLoops.completedAt===null`, 'For completion requires its own three evidence checks.');
  await evaluate(`document.querySelectorAll('#for-loops-complete-form input').forEach(e=>e.checked=true)`);await click('#for-loops-complete');
  const completed=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).forLoops.completedAt`);await click('#for-loops-complete');
  await check(`!!${JSON.stringify(completed)} && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).forLoops.completedAt===${JSON.stringify(completed)}`, 'For completion persists without resetting its review schedule.');
  await fill('#for-loops-review-answer','3, 9');await click('#for-loops-review-form button');
  await check(`document.querySelector('#for-loops-review-feedback').classList.contains('good') && [...document.querySelectorAll('#for-loops-review-dates .status-pill')].every(e=>e.textContent==='Upcoming')`, 'An early for review accepts the trace without completing future reviews.');
  await evaluate('location.reload()');await wait(300);
  await check(`document.querySelector('#for-loops-progress-summary').textContent.includes('Completed (self-reported)') && document.querySelector('#for-loops-progress-summary').textContent.includes('Hints / reference used')`, 'For completion and assistance survive reload.');
  const ten=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);ten.forLoops.completedAt=base.toISOString();ten.forLoops.reviewHistory=[];
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(ten))});location.reload()`);await wait(300);
  await fill('#for-loops-review-answer','3,6');await click('#for-loops-review-form button');
  await check(`document.querySelector('#for-loops-review-dates .status-pill').textContent==='Needs another try'`, 'An incorrect overdue for review records a retry need.');
  await fill('#for-loops-review-answer','3,9');await click('#for-loops-review-form button');
  await check(`document.querySelector('#for-loops-review-dates .status-pill').textContent==='Attempt recorded' && document.querySelectorAll('#for-loops-review-dates .status-pill')[1].textContent==='Upcoming'`, 'A corrected for review updates only its due slot.');
  const after=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);delete after.forLoops;
  assert.deepEqual(after,prior);checks.push('For practice and reviews preserve all nine earlier progress records.');
  await go('revision');const directory=path.join(qa,`ten-units-${Date.now()}`);mkdirSync(directory,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:directory});await click('#export-progress');
  const exported=path.join(directory,'java-marathon-progress.json');for(let i=0;i<100&&!existsSync(exported);i++)await wait(100);
  assert(existsSync(exported));const backup=JSON.parse(readFileSync(exported,'utf8'));assert(backup.forLoops.completedAt&&backup.loops.completedAt);checks.push('The backup includes for progress and all earlier records.');
  const doc=await command('DOM.getDocument');const input=await command('DOM.querySelector',{nodeId:doc.root.nodeId,selector:'#import-progress'});
  const saved=await evaluate(`localStorage.getItem('java-marathon-progress-v1')`);
  const bad=path.join(qa,'bad-for-progress.json');writeFileSync(bad,JSON.stringify({...backup,forLoops:{...backup.forLoops,assistance:'yes'}}));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[bad]});await wait(120);
  await check(`document.querySelector('#import-feedback').textContent.includes('for loops progress is invalid') && document.querySelector('#import-preview').hidden && localStorage.getItem('java-marathon-progress-v1')===${JSON.stringify(saved)}`, 'Malformed for progress cannot overwrite saved work.');
  const legacy=path.join(qa,'nine-unit-legacy.json');writeFileSync(legacy,JSON.stringify(prior));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[legacy]});await wait(120);await click('#confirm-import');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).forLoops.completedAt===null && [...document.querySelectorAll('#for-loops-complete-form input')].every(e=>!e.checked) && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).loops.completedAt!==null`, 'An older nine-record backup preserves while and clears absent for progress.');
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[exported]});await wait(120);
  await check(`document.querySelector('#import-description').textContent.includes('all '+window.COURSE_DATA.units.filter(unit => unit.route && !['setup','output'].includes(unit.id)).length+' units') && document.querySelector('#import-description').textContent.includes('For loops: completed')`, 'Import preview includes for progress before confirmation.');
  await click('#confirm-import');assert.deepEqual(await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`),backup);checks.push('The ten-record backup restores completion and review history exactly.');
  await click('#open-search');await fill('#lesson-search','Counted loops with for');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);await click('#search-results a');
  await check(`location.hash==='#for-loops' && !document.querySelector('#search-dialog').open`, 'Search opens the delivered for lesson.');
}
