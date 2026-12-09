// Assessment flow, honest assistance records and backup compatibility.
import {existsSync,mkdirSync,writeFileSync,readFileSync} from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';

export async function checkCheckpoint({command,evaluate,click,fill,go,check,screenshot,qa,wait,checks,base}) {
  const prior=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);delete prior.checkpoint;
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(prior))});location.reload()`);await wait(300);
  await go('boundaries/boundaries-review');await click('a[href="#checkpoint"]');
  await check(`location.hash==='#checkpoint' && document.title==='Your first independent checkpoint | Java Marathon' && document.querySelectorAll('[data-checkpoint-step]:not([hidden])').length===1`, 'Unit 09 links to the checkpoint and opens one task stage.');
  await check(`document.querySelector('#checkpoint-progress-summary').textContent.includes('Not completed') && document.querySelector('#boundaries-progress-summary').textContent.includes('Completed (self-reported)')`, 'A seven-unit record preserves earlier work and starts the checkpoint incomplete.');
  await check(`!document.querySelector('#checkpoint-reference').open && !document.querySelector('#checkpoint-hint-text').textContent && document.querySelector('#checkpoint-prepare').textContent.includes('Exporting browser progress does not copy them')`, 'Checkpoint answers start closed and the learner is told to save written evidence separately.');
  await click('#checkpoint-support');await evaluate('location.reload()');await wait(300);
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).checkpoint.assistance && document.querySelector('#checkpoint-support-feedback').textContent.includes('Support or reference use recorded')`, 'Teacher, notes or AI support can be recorded explicitly and survives reload.');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  for(const step of await evaluate('window.CHECKPOINT_DATA.steps')) {
    await go(`checkpoint/${step.id}`);
    await check(`document.documentElement.scrollWidth<=window.innerWidth+1 && document.querySelectorAll('[data-checkpoint-step]:not([hidden])').length===1`, `Checkpoint stage fits mobile and has one active stage: ${step.id}`);
  }
  await go('checkpoint/checkpoint-read');
  await check(`document.querySelector('#checkpoint-read code').textContent.includes('int supplies = 14;') && !document.querySelector('#checkpoint-reference').open`, 'The unfamiliar reading program is available before reference answers.');
  await go('checkpoint/checkpoint-build');
  await check(`document.querySelector('#checkpoint-build').textContent.includes('Only calculate after both counts are valid') && document.querySelector('#checkpoint-build a[download]').getAttribute('href')==='downloads/java-practice.zip'`, 'The independent task has a complete validation contract and downloadable files.');
  await go('checkpoint/checkpoint-recover');
  await check(`document.querySelector('#checkpoint-recover').textContent.includes('Do not average') && document.querySelector('#checkpoint-recover').textContent.includes('Retained')`, 'The rubric separates dimensions and delayed evidence instead of assigning an automatic pass.');
  await evaluate(`document.querySelector('#checkpoint-recover').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('checkpoint-rubric-mobile.png');
  await go('checkpoint');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('checkpoint-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await go('checkpoint/checkpoint-recover');await evaluate(`document.querySelector('#checkpoint-recover').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('checkpoint-rubric-desktop.png');
  await go('checkpoint');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('checkpoint-desktop.png');
  // Start again from a genuine older backup to test reference assistance on its own.
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(prior))});location.reload()`);await wait(300);
  await go('checkpoint/checkpoint-compare');await click('#checkpoint-reference summary');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).checkpoint.assistance && document.querySelector('#checkpoint-reference').textContent.includes('Task A, initial 14') && document.querySelector('#checkpoint-reference').textContent.includes('public class PracticePlanner') && document.querySelector('#checkpoint-reference').textContent.includes('public class AccessDecision')`, 'Opening the reference records support and reveals answers for all three tasks together.');
  for(let i=0;i<3;i++) {
    await click('#checkpoint-hint');
    await check(`document.querySelector('#checkpoint-hint-text').textContent.startsWith('Hint ${i+1}:')`, `Checkpoint hint ${i+1} appears in sequence.`);
  }
  await check(`document.querySelector('#checkpoint-hint').disabled`, 'Checkpoint hints stop after the supplied three.');
  await go('checkpoint/checkpoint-review');
  await check(`document.querySelector('#checkpoint-complete-form').textContent.includes('does not mean you can now do everything alone') && document.querySelector('#checkpoint-complete').textContent==='Record checkpoint completion & schedule review'`, 'Checkpoint completion is explicitly distinct from independent readiness.');
  await click('#checkpoint-complete');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).checkpoint.completedAt===null`, 'Checkpoint completion requires all three evidence-record checklist items.');
  await evaluate(`document.querySelectorAll('#checkpoint-complete-form input').forEach(e=>e.checked=true)`);await click('#checkpoint-complete');
  const completed=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).checkpoint.completedAt`);await click('#checkpoint-complete');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).checkpoint.completedAt===${JSON.stringify(completed)} && !!${JSON.stringify(completed)}`, 'Checkpoint completion persists without resetting the original review date.');
  await fill('#checkpoint-review-answer','1, 16');await click('#checkpoint-review-form button');
  await check(`document.querySelector('#checkpoint-review-feedback').classList.contains('good') && document.querySelector('#checkpoint-review-feedback').textContent.includes('does not assess the whole checkpoint') && [...document.querySelectorAll('#checkpoint-review-dates .status-pill')].every(e=>e.textContent==='Upcoming')`, 'A correct early trace is recorded without certifying the assessment or completing future reviews.');
  await evaluate('location.reload()');await wait(300);
  await check(`document.querySelector('#checkpoint-progress-summary').textContent.includes('Completed (self-reported)') && document.querySelector('#checkpoint-progress-summary').textContent.includes('Support / references recorded')`, 'Checkpoint completion and support are restored after reload.');
  const eight=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);eight.checkpoint.completedAt=base.toISOString();eight.checkpoint.reviewHistory=[];
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(eight))});location.reload()`);await wait(300);
  await fill('#checkpoint-review-answer','0,16');await click('#checkpoint-review-form button');
  await check(`document.querySelector('#checkpoint-review-dates .status-pill').textContent==='Needs another try'`, 'An incorrect overdue checkpoint trace records a retry need.');
  await fill('#checkpoint-review-answer','1,16');await click('#checkpoint-review-form button');
  await check(`document.querySelector('#checkpoint-review-dates .status-pill').textContent==='Attempt recorded' && document.querySelectorAll('#checkpoint-review-dates .status-pill')[1].textContent==='Upcoming'`, 'A corrected checkpoint trace updates only its due review slot.');
  const after=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);delete after.checkpoint;
  assert.deepEqual(after,prior);checks.push('Checkpoint support, completion and review leave all seven earlier records unchanged.');
  await go('revision');const directory=path.join(qa,`eight-units-${Date.now()}`);mkdirSync(directory,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:directory});await click('#export-progress');
  const exported=path.join(directory,'java-marathon-progress.json');for(let i=0;i<100&&!existsSync(exported);i++)await wait(100);
  assert(existsSync(exported));const backup=JSON.parse(readFileSync(exported,'utf8'));assert(backup.checkpoint.completedAt&&backup.boundaries.completedAt);checks.push('The backup includes the checkpoint and seven earlier records.');
  const doc=await command('DOM.getDocument');const input=await command('DOM.querySelector',{nodeId:doc.root.nodeId,selector:'#import-progress'});
  const beforeBad=await evaluate(`localStorage.getItem('java-marathon-progress-v1')`);
  const bad=path.join(qa,'bad-checkpoint-progress.json');writeFileSync(bad,JSON.stringify({...backup,checkpoint:{...backup.checkpoint,checks:[true]}}));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[bad]});await wait(120);
  await check(`document.querySelector('#import-feedback').textContent.includes('checkpoint progress is invalid') && document.querySelector('#import-preview').hidden && localStorage.getItem('java-marathon-progress-v1')===${JSON.stringify(beforeBad)}`, 'An invalid checkpoint checklist cannot overwrite saved progress.');
  const legacy=path.join(qa,'seven-unit-legacy.json');writeFileSync(legacy,JSON.stringify(prior));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[legacy]});await wait(120);await click('#confirm-import');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).checkpoint.completedAt===null && !JSON.parse(localStorage.getItem('java-marathon-progress-v1')).checkpoint.assistance && [...document.querySelectorAll('#checkpoint-complete-form input')].every(e=>!e.checked) && document.querySelector('#checkpoint-support-feedback').textContent==='No support recorded yet.'`, 'Importing an older backup clears the absent checkpoint checklist and support record.');
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[exported]});await wait(120);
  await check(`document.querySelector('#import-description').textContent.includes('all '+window.COURSE_DATA.units.filter(unit => unit.route && !['setup','output'].includes(unit.id)).length+' units') && document.querySelector('#import-description').textContent.includes('Checkpoint: completed')`, 'Backup preview includes the checkpoint before confirmation.');
  await click('#confirm-import');assert.deepEqual(await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`),backup);checks.push('The eight-unit backup restores all records and checkpoint reviews exactly.');
  await click('#open-search');await fill('#lesson-search','independent checkpoint');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);await click('#search-results a');
  await check(`location.hash==='#checkpoint' && !document.querySelector('#search-dialog').open`, 'Search opens the delivered independent checkpoint.');
}
