import {writeFileSync} from 'node:fs';
import path from 'node:path';

export async function checkMethods({command,evaluate,click,fill,go,check,screenshot,qa,wait}) {
  const key='java-marathon-progress-v1';
  const stateExpr=`JSON.parse(localStorage.getItem('${key}'))`;
  const prior=await evaluate(stateExpr);delete prior.methods;
  await evaluate(`localStorage.setItem('${key}',${JSON.stringify(JSON.stringify(prior))});location.reload()`);
  await go('debugger/debug-review');await click('[data-view="debugger"] a[href="#methods"]');
  await check(`location.hash==='#methods' && document.title==='Simple methods and parameters | Java Marathon' && document.querySelectorAll('[data-methods-step]:not([hidden])').length===1`,'Unit 15 opens Unit 16 with one active step.');
  await check(`document.querySelector('#methods-progress-summary').textContent.includes('Not completed') && document.querySelector('#debugger-progress-summary').textContent.includes('Completed (self-reported)')`,'Older progress preserves debugger completion and starts methods incomplete.');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  for(const step of await evaluate('window.METHODS_DATA.steps')) {
    await go('methods/'+step.id);
    await check('document.documentElement.scrollWidth<=innerWidth+1','Methods mobile width: '+step.id);
    if(!step.question)continue;
    const form=`[data-methods-check="${step.id}"]`;
    await click(form+' button');
    await check(`document.querySelector('#${step.id}-feedback').textContent.includes('Choose an answer')`,'Methods empty answer: '+step.id);
    await click(`${form} input[value="${step.question.answer}"]`);await click(form+' button');
    await check(`document.querySelector('#${step.id}-feedback').classList.contains('good')`,'Methods correct answer: '+step.id);
    await click(`${form} input[value="${(step.question.answer+1)%step.question.options.length}"]`);await click(form+' button');
    await check(`!document.querySelector('#${step.id}-feedback').classList.contains('good')`,'Methods correction feedback: '+step.id);
  }
  await go('methods/methods-trace');
  for(const [caller,second] of [[4,7],[0,3],[10,0],[1,10]]) {
    await fill('#methods-call-main',String(caller));await fill('#methods-call-second',String(second));await click('#methods-call-form button');
    await check(`document.querySelector('#methods-call-parameter').textContent.startsWith('Out of scope') && document.querySelector('#methods-call-output').textContent===''`,'Call trace begins before a helper runs: '+caller+','+second);
    await click('#methods-call-next');
    await check(`document.querySelector('#methods-call-parameter').textContent==='${caller}'`,'First argument is copied: '+caller);
    await click('#methods-call-next');
    await check(`document.querySelector('#methods-call-parameter').textContent==='${caller+2}' && document.querySelector('#methods-call-caller').textContent==='${caller}'`,'Parameter assignment preserves caller: '+caller);
    await evaluate(`for(let i=0;i<8;i++)document.querySelector('#methods-call-next').click()`);
    await check(`document.querySelector('#methods-call-output').textContent===${JSON.stringify(`Method points: ${caller+2}\nMain points: ${caller}\nMethod points: ${second+2}\nFinished\n`)} && document.querySelector('#methods-call-next').disabled && document.querySelector('#methods-call-parameter').textContent.startsWith('Out of scope') && document.querySelector('#methods-call-feedback').textContent.startsWith('Trace finished')`,'Both calls finish with tested Java output and final scope: '+caller+','+second);
  }
  for(const value of ['','-1','11','1.5']) {
    await fill('#methods-call-main',value);await click('#methods-call-form button');
    await check(`document.querySelector('#methods-call-results').hidden && document.querySelector('#methods-call-next').disabled && document.querySelector('#methods-call-feedback').textContent.includes('whole numbers')`,'Invalid call input recovery: '+JSON.stringify(value));
  }
  await fill('#methods-call-main','4');await fill('#methods-call-second','7');await click('#methods-call-form button');
  await fill('#methods-call-main','0');await evaluate(`for(let i=0;i<10;i++)document.querySelector('#methods-call-next').click()`);
  await check(`document.querySelector('#methods-call-caller').textContent==='4'`,'Editing inputs leaves an active call trace unchanged.');
  await click('#methods-call-form button');await click('#methods-call-next');await click('#methods-call-next');
  await evaluate(`document.querySelector('#methods-call-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('methods-model-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await evaluate(`document.querySelector('#methods-call-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('methods-model-desktop.png');
  await go('methods');await evaluate(`scrollTo({top:0,behavior:'instant'})`);await screenshot('methods-desktop.png');
  await go('methods/methods-build');
  await check(`!document.querySelector('#methods-reference').open`,'Independent methods reference starts closed.');
  for(let i=0;i<3;i++)await click('#methods-hint');
  await check(`document.querySelector('#methods-hint').disabled && ${stateExpr}.methods.assistance`,'Methods hints record help and stop after three.');
  await click('#methods-reference summary');
  await check(`document.querySelector('#methods-reference').textContent.includes('static int totalCost')`,'Methods reference contains complete helper solution.');
  await go('methods/methods-review');await click('#methods-complete');
  await check(`${stateExpr}.methods.completedAt===null`,'Methods completion requires its evidence checklist.');
  await evaluate(`document.querySelectorAll('#methods-complete-form input').forEach(e=>e.checked=true)`);await click('#methods-complete');
  const completed=await evaluate(stateExpr+'.methods.completedAt');await click('#methods-complete');
  await check(`!!${JSON.stringify(completed)} && ${stateExpr}.methods.completedAt===${JSON.stringify(completed)}`,'Methods completion preserves its first review schedule.');
  await fill('#methods-review-answer','3, 6');await click('#methods-review-form button');
  await check(`document.querySelector('#methods-review-feedback').classList.contains('good') && [...document.querySelectorAll('#methods-review-dates .status-pill')].every(e=>e.textContent==='Upcoming')`,'Early methods review records an attempt without completing future reviews.');
  await evaluate('location.reload()');await wait(200);
  await check(`document.querySelector('#methods-progress-summary').textContent.includes('Completed (self-reported)') && ${stateExpr}.methods.assistance`,'Methods help and completion survive reload.');
  const valid=await evaluate(stateExpr);const invalid={...valid,methods:{...valid.methods,checks:[true]}};
  const file=path.join(qa,'bad-methods-progress.json');writeFileSync(file,JSON.stringify(invalid));
  await go('revision');const doc=await command('DOM.getDocument');const input=await command('DOM.querySelector',{nodeId:doc.root.nodeId,selector:'#import-progress'});
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[file]});await wait(180);
  await check(`document.querySelector('#import-preview').hidden && document.querySelector('#import-feedback').textContent.includes('methods progress is invalid') && ${stateExpr}.methods.completedAt===${JSON.stringify(completed)}`,'Invalid methods import preserves existing progress.');
  const backup=path.join(qa,'fourteen-unit-backup.json');writeFileSync(backup,JSON.stringify(valid));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[backup]});await wait(180);
  await check(`!document.querySelector('#import-preview').hidden && document.querySelector('#import-description').textContent.includes('Methods: completed')`,'Methods completion appears in backup preview.');
  await click('#confirm-import');
  await check(`${stateExpr}.methods.completedAt===${JSON.stringify(completed)}`,'Methods completion restores from shared backup.');
  const legacy={...valid};delete legacy.methods;writeFileSync(backup,JSON.stringify(legacy));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[backup]});await wait(180);await click('#confirm-import');
  await check(`${stateExpr}.methods.completedAt===null && ${stateExpr}.debugger.completedAt===${JSON.stringify(valid.debugger.completedAt)}`,'Older thirteen-record import keeps earlier work and clears absent methods.');
  await click('#open-search');await fill('#lesson-search','methods');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);
  await check(`!!document.querySelector('#search-results a[href="#methods"]')`,'Search finds the delivered methods lesson.');await click('#close-search');
}
