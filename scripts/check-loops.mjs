import {existsSync,mkdirSync,writeFileSync,readFileSync} from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';

export async function checkLoops({command,evaluate,click,fill,go,check,screenshot,qa,wait,checks,base}) {
  const prior=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);delete prior.loops;
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(prior))});location.reload()`);await wait(300);
  await go('checkpoint/checkpoint-review');await click('a[href="#loops"]');
  await check(`location.hash==='#loops' && document.title==='Repetition with while | Java Marathon' && document.querySelectorAll('[data-loops-step]:not([hidden])').length===1`, 'The checkpoint links to while loops, opening one small step.');
  await check(`document.querySelector('#loops-progress-summary').textContent.includes('Not completed') && document.querySelector('#checkpoint-progress-summary').textContent.includes('Completed (self-reported)')`, 'An older eight-record backup starts while loops incomplete and preserves the checkpoint.');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  for(const step of await evaluate('window.LOOPS_DATA.steps')) {
    await go(`loops/${step.id}`);
    await check(`document.documentElement.scrollWidth<=window.innerWidth+1`, `While step fits the mobile viewport: ${step.id}`);
    if(!step.question)continue;
    await click(`[data-loops-check="${step.id}"] button`);
    assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent.includes('Choose an answer first')`));
    for(let choice=0;choice<step.question.options.length;choice++) {
      await click(`input[name="${step.id}"][value="${choice}"]`);await click(`[data-loops-check="${step.id}"] button`);
      assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent===${JSON.stringify(step.question.feedback[choice])} && document.querySelector('#${step.id}-feedback').classList.contains('${choice===step.question.answer?'good':'bad'}')`),`${step.id}/${choice}`);
    }
    checks.push(`All choices and the unanswered state work for ${step.id}.`);
  }
  await go('loops/loops-trace');
  await check(`document.querySelector('#loops-loop-results').hidden && document.querySelector('#loops-loop-next').disabled`, 'The while model starts before a run, with no invented trace results.');
  for(const limit of [0,1,2,3,4]) {
    await fill('#loops-loop-count',String(limit));await click('#loops-loop-form button');
    await check(`document.querySelector('#loops-loop-round').textContent==='1' && document.querySelector('#loops-loop-tests').textContent==='0' && document.querySelector('#loops-loop-visits').textContent==='0' && document.querySelector('#loops-loop-output').textContent===''`, `While limit ${limit} resets the counter, observations and output.`);
    let output='';
    for(let round=1;round<=limit;round++) {
      await click('#loops-loop-next');
      assert(await evaluate(`document.querySelector('#loops-loop-condition').textContent==='${round} <= ${limit} is true' && document.querySelector('#loops-loop-tests').textContent==='${round}' && document.querySelector('#loops-loop-visits').textContent==='${round}' && document.querySelector('#loops-loop-output').textContent===${JSON.stringify(output)}`));
      await click('#loops-loop-next');output+=round+'\n';
      assert(await evaluate(`document.querySelector('#loops-loop-round').textContent==='${round}' && document.querySelector('#loops-loop-output').textContent===${JSON.stringify(output)}`));
      await click('#loops-loop-next');
      assert(await evaluate(`document.querySelector('#loops-loop-round').textContent==='${round+1}' && document.querySelector('#loops-loop-tests').textContent==='${round}' && document.querySelector('#loops-loop-output').textContent===${JSON.stringify(output)}`));
    }
    await click('#loops-loop-next');
    await check(`document.querySelector('#loops-loop-condition').textContent==='${limit+1} <= ${limit} is false' && document.querySelector('#loops-loop-tests').textContent==='${limit+1}' && document.querySelector('#loops-loop-visits').textContent==='${limit}' && document.querySelector('#loops-loop-output').textContent===${JSON.stringify(output)} && !document.querySelector('#loops-loop-next').disabled`, `While limit ${limit} has its final false test before the continuation.`);
    await click('#loops-loop-next');await click('#loops-loop-next');
    await check(`document.querySelector('#loops-loop-output').textContent===${JSON.stringify(output+'Finished\n')} && document.querySelector('#loops-loop-next').disabled`, `While limit ${limit} prints Finished once and matches the tested Java output.`);
  }
  await fill('#loops-loop-count','2');await click('#loops-loop-form button');await fill('#loops-loop-count','4');await click('#loops-loop-next');
  await check(`document.querySelector('#loops-loop-snapshot').textContent==='This run stores limit = 2.' && document.querySelector('#loops-loop-condition').textContent==='1 <= 2 is true'`, 'Editing the next limit does not change an active while trace.');
  await click('#loops-loop-form button');
  await check(`document.querySelector('#loops-loop-snapshot').textContent==='This run stores limit = 4.' && document.querySelector('#loops-loop-tests').textContent==='0' && document.querySelector('#loops-loop-output').textContent===''`, 'Restart uses the edited limit and clears prior trace state.');
  for(const value of ['','-1','5','1.5']) {
    await fill('#loops-loop-count',value);await click('#loops-loop-form button');
    assert(await evaluate(`document.querySelector('#loops-loop-results').hidden && document.querySelector('#loops-loop-next').disabled && document.querySelector('#loops-loop-output').textContent==='' && document.querySelector('#loops-loop-feedback').classList.contains('bad')`),value);
  }
  checks.push('Invalid while-model inputs hide stale results, clear output and disable stepping.');
  await fill('#loops-loop-count','1');await evaluate(`document.querySelector('#loops-loop-count').focus()`);
  await command('Input.dispatchKeyEvent',{type:'keyDown',key:'Enter',code:'Enter',windowsVirtualKeyCode:13,text:'\r',unmodifiedText:'\r'});await command('Input.dispatchKeyEvent',{type:'keyUp',key:'Enter',code:'Enter',windowsVirtualKeyCode:13});await wait(100);
  await check(`!document.querySelector('#loops-loop-results').hidden && document.querySelector('#loops-loop-snapshot').textContent==='This run stores limit = 1.' && !document.querySelector('#loops-loop-next').disabled`, 'Keyboard submission restarts the while model after invalid input.');
  await click('#loops-loop-next');await click('#loops-loop-next');await click('#loops-loop-next');await click('#loops-loop-next');
  await evaluate(`document.querySelector('#loops-loop-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('loops-model-mobile.png');
  await go('loops');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('loops-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await go('loops/loops-trace');await evaluate(`document.querySelector('#loops-loop-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('loops-model-desktop.png');
  await go('loops');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('loops-desktop.png');
  await go('loops/loops-build');await click('#loops-hint');await click('#loops-hint');await click('#loops-hint');
  await check(`document.querySelector('#loops-hint').disabled && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).loops.assistance`, 'While hints stop after three and record help for this lesson.');
  await go('loops/loops-review');await click('#loops-complete');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).loops.completedAt===null`, 'While completion requires its own three evidence checks.');
  await evaluate(`document.querySelectorAll('#loops-complete-form input').forEach(e=>e.checked=true)`);await click('#loops-complete');
  const completed=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).loops.completedAt`);await click('#loops-complete');
  await check(`!!${JSON.stringify(completed)} && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).loops.completedAt===${JSON.stringify(completed)}`, 'While completion is saved without resetting its review schedule.');
  await fill('#loops-review-answer','0, 3');await click('#loops-review-form button');
  await check(`document.querySelector('#loops-review-feedback').classList.contains('good') && [...document.querySelectorAll('#loops-review-dates .status-pill')].every(e=>e.textContent==='Upcoming')`, 'An early countdown review accepts the trace without completing future reviews.');
  await evaluate('location.reload()');await wait(300);
  await check(`document.querySelector('#loops-progress-summary').textContent.includes('Completed (self-reported)') && document.querySelector('#loops-progress-summary').textContent.includes('Hints / reference used')`, 'While completion and assistance survive reload.');
  const nine=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);nine.loops.completedAt=base.toISOString();nine.loops.reviewHistory=[];
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(nine))});location.reload()`);await wait(300);
  await fill('#loops-review-answer','1,3');await click('#loops-review-form button');
  await check(`document.querySelector('#loops-review-dates .status-pill').textContent==='Needs another try'`, 'An incorrect overdue while review records a retry need.');
  await fill('#loops-review-answer','0,3');await click('#loops-review-form button');
  await check(`document.querySelector('#loops-review-dates .status-pill').textContent==='Attempt recorded' && document.querySelectorAll('#loops-review-dates .status-pill')[1].textContent==='Upcoming'`, 'A corrected while review updates its due slot only.');
  const after=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);delete after.loops;
  assert.deepEqual(after,prior);checks.push('While practice and reviews preserve all eight earlier progress records.');
  await go('revision');const directory=path.join(qa,`nine-units-${Date.now()}`);mkdirSync(directory,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:directory});await click('#export-progress');
  const exported=path.join(directory,'java-marathon-progress.json');for(let i=0;i<100&&!existsSync(exported);i++)await wait(100);
  assert(existsSync(exported));const backup=JSON.parse(readFileSync(exported,'utf8'));assert(backup.loops.completedAt&&backup.checkpoint.completedAt);checks.push('The backup includes while progress and all earlier records.');
  const doc=await command('DOM.getDocument');const input=await command('DOM.querySelector',{nodeId:doc.root.nodeId,selector:'#import-progress'});
  const saved=await evaluate(`localStorage.getItem('java-marathon-progress-v1')`);
  const bad=path.join(qa,'bad-loops-progress.json');writeFileSync(bad,JSON.stringify({...backup,loops:{...backup.loops,assistance:'yes'}}));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[bad]});await wait(120);
  await check(`document.querySelector('#import-feedback').textContent.includes('loops progress is invalid') && document.querySelector('#import-preview').hidden && localStorage.getItem('java-marathon-progress-v1')===${JSON.stringify(saved)}`, 'Malformed while progress cannot overwrite saved work.');
  const legacy=path.join(qa,'eight-unit-legacy.json');writeFileSync(legacy,JSON.stringify(prior));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[legacy]});await wait(120);await click('#confirm-import');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).loops.completedAt===null && [...document.querySelectorAll('#loops-complete-form input')].every(e=>!e.checked) && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).checkpoint.completedAt!==null`, 'An older eight-record backup preserves the checkpoint and clears absent while progress.');
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[exported]});await wait(120);
  await check(`document.querySelector('#import-description').textContent.includes('all '+window.COURSE_DATA.units.filter(unit => unit.route && !['setup','output'].includes(unit.id)).length+' units') && document.querySelector('#import-description').textContent.includes('While loops: completed')`, 'Import preview accurately includes while progress before confirmation.');
  await click('#confirm-import');assert.deepEqual(await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`),backup);checks.push('The nine-record backup restores completion and review history exactly.');
  await click('#open-search');await fill('#lesson-search','Repetition with while');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);await click('#search-results a');
  await check(`location.hash==='#loops' && !document.querySelector('#search-dialog').open`, 'Search opens the delivered while lesson.');
}
