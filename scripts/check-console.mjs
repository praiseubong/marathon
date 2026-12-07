import {writeFileSync} from 'node:fs';
import path from 'node:path';

export async function checkConsole({command,evaluate,click,fill,go,check,screenshot,qa,wait}) {
  const key='java-marathon-progress-v1',state=`JSON.parse(localStorage.getItem('${key}'))`;
  const prior=await evaluate(state);delete prior.consoleIntegration;
  await evaluate(`localStorage.setItem('${key}',${JSON.stringify(JSON.stringify(prior))});location.reload()`);
  await go('methods/methods-review');await click('[data-view="methods"] a[href="#console-integration"]');
  await check(`location.hash==='#console-integration' && document.title==='Build a console program with methods | Java Marathon' && document.querySelectorAll('[data-console-integration-step]:not([hidden])').length===1`,'Unit 16 links forward to the integrated console lesson.');
  await check(`document.querySelector('#console-integration-progress-summary').textContent.includes('Not completed')`,'An older fourteen-record backup starts the console project incomplete.');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  for(const step of await evaluate('window.CONSOLE_DATA.steps')) {
    await go('console-integration/'+step.id);
    await check('document.documentElement.scrollWidth<=innerWidth+1','Console step fits mobile width: '+step.id);
    if(!step.question)continue;
    const form=`[data-console-integration-check="${step.id}"]`;
    await click(form+' button');
    await check(`document.querySelector('#${step.id}-feedback').textContent.includes('Choose an answer')`,'Console empty-answer guidance: '+step.id);
    await click(`${form} input[value="${step.question.answer}"]`);await click(form+' button');
    await check(`document.querySelector('#${step.id}-feedback').classList.contains('good')`,'Console correct feedback: '+step.id);
    await click(`${form} input[value="${(step.question.answer+1)%step.question.options.length}"]`);await click(form+' button');
    await check(`document.querySelector('#${step.id}-feedback').classList.contains('bad')`,'Console misconception feedback: '+step.id);
  }
  await go('console-integration/console-trace');
  const f=name=>`document.querySelector('#console-integration-menu-${name}')`;
  const menu='1 - Add pages\n2 - Show summary\n0 - Finish\nChoice:\n';
  const modelCases=[
    {lines:[0],count:0,total:0,output:menu+'Entries: 0\nTotal pages: 0\nLog finished\n'},
    {lines:[1,7,2,0],count:1,total:7,output:menu+'Pages:\nEntry saved\n'+menu+'Entries: 1\nTotal pages: 7\n'+menu+'Entries: 1\nTotal pages: 7\nLog finished\n'},
    {lines:[1,7,2,1,0,1,51,0],count:2,total:7,output:menu+'Pages:\nEntry saved\n'+menu+'Entries: 1\nTotal pages: 7\n'+menu+'Pages:\nEntry saved\n'+menu+'Pages:\nPages must be 0 to 50\n'+menu+'Entries: 2\nTotal pages: 7\nLog finished\n'},
    {lines:[9,-1,2,0],count:0,total:0,output:menu+'Choose 0, 1 or 2\n'+menu+'Choose 0, 1 or 2\n'+menu+'Entries: 0\nTotal pages: 0\n'+menu+'Entries: 0\nTotal pages: 0\nLog finished\n'}
  ];
  for(let i=0;i<modelCases.length;i++) {
    const test=modelCases[i];await click('#console-integration-menu-start');
    for(const line of test.lines) {
      const before=await evaluate(`[${f('entries')}.textContent,${f('total')}.textContent,${f('output')}.textContent]`);
      await fill('#console-integration-menu-line',String(line));await click('#console-integration-menu-submit');
      await check(`JSON.stringify([${f('entries')}.textContent,${f('total')}.textContent,${f('output')}.textContent])===${JSON.stringify(JSON.stringify(before))} && !${f('next')}.disabled && ${f('line')}.disabled`,'Submitting stores input before its action changes state: '+i+'/'+line);
      await click('#console-integration-menu-next');
    }
    await check(`${f('entries')}.textContent==='${test.count}' && ${f('total')}.textContent==='${test.total}' && ${f('output')}.textContent===${JSON.stringify(test.output)} && ${f('next')}.disabled && ${f('line')}.disabled && ${f('state')}.textContent.startsWith('Finished')`,'Console model matches the tested Java transcript and final state: '+i);
  }
  await click('#console-integration-menu-start');
  for(const value of ['','word','1.5','101','1 2']) {
    await fill('#console-integration-menu-line',value);await click('#console-integration-menu-submit');
    await check(`${f('output')}.textContent===${JSON.stringify(menu)} && ${f('next')}.disabled && !${f('line')}.disabled && ${f('feedback')}.textContent.includes('whole number')`,'Model invalid input preserves pending state: '+JSON.stringify(value));
  }
  await fill('#console-integration-menu-line','1');await click('#console-integration-menu-submit');await fill('#console-integration-menu-line','0');await click('#console-integration-menu-next');
  await check(`${f('state')}.textContent.includes('current entry') && ${f('output')}.textContent.endsWith(${JSON.stringify('Pages:\n')})`,'Editing a submitted line leaves the stored menu action unchanged.');
  await fill('#console-integration-menu-line','50');await click('#console-integration-menu-submit');await click('#console-integration-menu-next');
  await check(`${f('entries')}.textContent==='1' && ${f('total')}.textContent==='50'`,'The model accepts the upper page boundary.');
  await evaluate(`document.querySelector('#console-integration-menu-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('console-model-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await evaluate(`document.querySelector('#console-integration-menu-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('console-model-desktop.png');
  await click('#console-integration-menu-start');
  await check(`${f('entries')}.textContent==='0' && ${f('total')}.textContent==='0' && ${f('output')}.textContent===${JSON.stringify(menu)}`,'Restart clears the model log and waits for a fresh choice.');
  await go('console-integration/console-build');
  await check(`!document.querySelector('#console-integration-reference').open`,'Independent sales reference starts closed.');
  for(let i=0;i<3;i++)await click('#console-integration-hint');
  await check(`document.querySelector('#console-integration-hint').disabled && ${state}.consoleIntegration.assistance`,'Console hints stop after three and record support.');
  await click('#console-integration-reference summary');
  await check(`document.querySelector('#console-integration-reference').textContent.includes('static int saleCredits')`,'Complete console reference includes the calculation helper.');
  await go('console-integration/console-review');await click('#console-integration-complete');
  await check(`${state}.consoleIntegration.completedAt===null`,'Console completion requires all three evidence checks.');
  await evaluate(`document.querySelectorAll('#console-integration-complete-form input').forEach(e=>e.checked=true)`);await click('#console-integration-complete');
  const at=await evaluate(state+'.consoleIntegration.completedAt');await click('#console-integration-complete');
  await check(`!!${JSON.stringify(at)} && ${state}.consoleIntegration.completedAt===${JSON.stringify(at)}`,'Console completion retains its first review schedule.');
  await fill('#console-integration-review-answer','14, 35');await click('#console-integration-review-form button');
  await check(`document.querySelector('#console-integration-review-feedback').classList.contains('good') && [...document.querySelectorAll('#console-integration-review-dates .status-pill')].every(e=>e.textContent==='Upcoming')`,'Early console review records retrieval without completing future reviews.');
  await evaluate('location.reload()');await wait(200);
  await check(`document.querySelector('#console-integration-progress-summary').textContent.includes('Completed (self-reported)') && ${state}.consoleIntegration.assistance`,'Console completion and support survive reload.');
  const valid=await evaluate(state);const bad={...valid,consoleIntegration:{...valid.consoleIntegration,reviewHistory:[{at:'not a date',correct:true}]}};
  await go('revision');const document=await command('DOM.getDocument');const input=await command('DOM.querySelector',{nodeId:document.root.nodeId,selector:'#import-progress'});
  const file=path.join(qa,'bad-console-progress.json');writeFileSync(file,JSON.stringify(bad));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[file]});await wait(180);
  await check(`document.querySelector('#import-preview').hidden && document.querySelector('#import-feedback').textContent.includes('console project progress is invalid') && ${state}.consoleIntegration.completedAt===${JSON.stringify(at)}`,'Invalid console backup leaves current progress intact.');
  const backup=path.join(qa,'fifteen-record-backup.json');writeFileSync(backup,JSON.stringify(valid));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[backup]});await wait(180);
  await check(`document.querySelector('#import-description').textContent.includes('Console project: completed')`,'Shared backup preview includes console completion.');
  await click('#confirm-import');
  await check(`${state}.consoleIntegration.completedAt===${JSON.stringify(at)}`,'Console completion restores from the shared backup.');
  delete valid.consoleIntegration;writeFileSync(backup,JSON.stringify(valid));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[backup]});await wait(180);await click('#confirm-import');
  await check(`${state}.consoleIntegration.completedAt===null && ${state}.methods.completedAt===${JSON.stringify(valid.methods.completedAt)}`,'Older fourteen-record backup preserves methods and starts console incomplete.');
  await click('#open-search');await fill('#lesson-search','console');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);
  await check(`!!document.querySelector('#search-results a[href="#console-integration"]')`,'Search finds the integrated console lesson.');await click('#close-search');
}
