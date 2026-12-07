import path from 'node:path';
import {mkdirSync, writeFileSync, existsSync, readFileSync} from 'node:fs';

export async function checkChoices({command,evaluate,click,fill,go,check,screenshot,qa,wait}) {
  const state="JSON.parse(localStorage.getItem('java-marathon-progress-v1'))";
  await go('git/git-review');
  await check(`!!document.querySelector('[data-view="git"] a[href="#choices"]')`,'Local Git links forward to Unit 19.');
  await go('choices');
  await check(`document.title==='Readable updates and menu choices | Java Marathon' && !document.querySelector('#choices-names').hidden`,'Updates and choices opens at its first step.');
  await screenshot('choices-desktop.png');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  const data=await evaluate('window.CHOICES_DATA');
  for (const step of data.steps) {
    await go('choices/'+step.id);
    await check(`document.querySelectorAll('[data-choices-step]:not([hidden])').length===1 && !document.querySelector('#${step.id}').hidden && document.documentElement.scrollWidth===innerWidth`,'Each mobile choices step is singular and fits: '+step.id);
    if(step.question) {
      const form=`[data-choices-check="${step.id}"]`;
      await click(form+' button');
      await check(`document.querySelector('#${step.id}-feedback').textContent.includes('Choose an answer')`,'An unanswered choices check gives guidance: '+step.id);
      for(let i=0;i<step.question.options.length;i++) {
        await click(`${form} input[value="${i}"]`);await click(form+' button');
        await check(`document.querySelector('#${step.id}-feedback').textContent===${JSON.stringify(step.question.feedback[i])} && document.querySelector('#${step.id}-feedback').classList.contains('${i===step.question.answer?'good':'bad'}')`,'Choices feedback explains each option: '+step.id+'/'+i);
      }
    }
  }
  await go('choices/choices-increments');
  const f=suffix=>`document.querySelector('#choices-update-${suffix}')`;
  await check(`${f('next')}.disabled && ${f('count')}.textContent==='Not started'`,'The update trace waits for a valid starting count.');
  for(let start=0;start<=10;start++) {
    await fill('#choices-update-start',String(start));await click('#choices-update-form button');
    await check(`${f('count')}.textContent==='${start}' && ${f('before')}.textContent==='Not declared' && ${f('output')}.textContent===''`,'Update setup uses the supplied start: '+start);
    await click('#choices-update-next');
    await check(`${f('count')}.textContent==='${start+1}' && ${f('before')}.textContent==='${start}'`,'Postfix supplies the old value and stores its increment: '+start);
    await click('#choices-update-next');
    await check(`${f('count')}.textContent==='${start+2}' && ${f('after')}.textContent==='${start+2}'`,'Prefix supplies the updated value: '+start);
    await click('#choices-update-next');
    await check(`${f('count')}.textContent==='${start}' && ${f('output')}.textContent===''`,'Compound subtraction stores a new value without output: '+start);
    for(let i=0;i<3;i++)await click('#choices-update-next');
    await check(`${f('output')}.textContent===${JSON.stringify(`${start}\n${start+2}\n${start}`)} && ${f('next')}.disabled`,'The update model finishes with the real Java outputs: '+start);
  }
  await fill('#choices-update-start','3');await click('#choices-update-form button');await click('#choices-update-next');
  await fill('#choices-update-start','8');await click('#choices-update-next');
  await check(`${f('count')}.textContent==='5' && ${f('before')}.textContent==='3' && ${f('after')}.textContent==='5'`,'Editing the next start preserves the active run.');
  for(const bad of ['','-1','11','1.5']) {
    await fill('#choices-update-start',bad);await click('#choices-update-form button');
    await check(`${f('next')}.disabled && ${f('count')}.textContent==='Not started' && ${f('feedback')}.textContent.includes('whole number')`,'Invalid update input clears the active trace safely: '+bad);
  }
  await fill('#choices-update-start','3');await click('#choices-update-form button');
  await click('#choices-update-next');await click('#choices-update-next');
  await evaluate(`${f('lab')}.scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('choices-model-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await evaluate(`${f('lab')}.scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('choices-model-desktop.png');
  await go('choices/choices-build');
  await check(`!document.querySelector('#choices-reference').open`,'The independent choices reference begins closed.');
  for(let i=0;i<3;i++)await click('#choices-hint');
  await check(`document.querySelector('#choices-hint').disabled && ${state}.choices.assistance`,'Choices hints stop after three and record assistance.');
  await click('#choices-reference summary');
  await check(`document.querySelector('#choices-reference').textContent.includes('yield standardPrice - 2;')`,'The choices reference includes the explained yield arm.');
  await go('choices/choices-review');await click('#choices-complete');
  await check(`${state}.choices.completedAt===null`,'Choices completion requires all evidence checks.');
  await evaluate(`document.querySelectorAll('#choices-complete-form input').forEach(e=>e.checked=true)`);await click('#choices-complete');
  const at=await evaluate(state+'.choices.completedAt');await click('#choices-complete');
  await check(`!!${JSON.stringify(at)} && ${state}.choices.completedAt===${JSON.stringify(at)}`,'Repeated choices completion keeps its original review dates.');
  await fill('#choices-review-answer','4, 4');await click('#choices-review-form button');
  await check(`document.querySelector('#choices-review-feedback').classList.contains('good') && [...document.querySelectorAll('#choices-review-dates .status-pill')].every(e=>e.textContent==='Upcoming')`,'Early choices retrieval records a correct attempt without completing future reviews.');
  await fill('#choices-review-answer','3,4');await click('#choices-review-form button');
  await check(`document.querySelector('#choices-review-feedback').classList.contains('bad') && ${state}.choices.reviewHistory.length===2`,'Wrong postfix prediction receives feedback and a separate record.');
  await evaluate('location.reload()');await wait(200);
  await check(`${state}.choices.completedAt===${JSON.stringify(at)} && document.querySelector('#choices-progress-summary').textContent.includes('Completed (self-reported)')`,'Choices progress survives reload.');
  await go('revision');
  const downloads=path.join(qa,'choices-backup-'+Date.now());mkdirSync(downloads,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:downloads});await click('#export-progress');
  const exported=path.join(downloads,'java-marathon-progress.json');
  for(let i=0;i<100&&!existsSync(exported);i++)await wait(100);
  const valid=JSON.parse(readFileSync(exported,'utf8'));
  await check(`${JSON.stringify(valid.choices.completedAt)}===${JSON.stringify(at)} && ${JSON.stringify(JSON.stringify(valid.methods))}===JSON.stringify(${state}.methods)`,'The shared export includes choices and preserves earlier evidence.');
  const document=await command('DOM.getDocument');const input=await command('DOM.querySelector',{nodeId:document.root.nodeId,selector:'#import-progress'});
  for(const changes of [{checks:[true]}, {reviewHistory:[{at:'bad',correct:true}]}, {completedAt:'bad'}]) {
    const file=path.join(qa,'bad-choices-progress.json');writeFileSync(file,JSON.stringify({...valid,choices:{...valid.choices,...changes}}));
    await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[file]});await wait(180);
    await check(`document.querySelector('#import-preview').hidden && document.querySelector('#import-feedback').textContent.includes('updates and choices progress is invalid') && ${state}.choices.completedAt===${JSON.stringify(at)}`,'Malformed choices backups leave existing progress intact.');
  }
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[exported]});await wait(180);
  await check(`document.querySelector('#import-description').textContent.includes('Updates and choices: completed') && document.querySelector('#import-description').textContent.includes('all '+window.COURSE_DATA.units.filter(unit => unit.route && !['setup','output'].includes(unit.id)).length+' units')`,'Shared preview describes all seventeen progress records.');await click('#confirm-import');
  await check(`${state}.choices.completedAt===${JSON.stringify(at)} && ${state}.choices.reviewHistory.length===2`,'The choices backup restores completion and reviews.');
  const legacy={...valid};delete legacy.choices;const older=path.join(qa,'sixteen-record-legacy.json');writeFileSync(older,JSON.stringify(legacy));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[older]});await wait(180);await click('#confirm-import');
  await check(`${state}.choices.completedAt===null && JSON.stringify(${state}.git)===${JSON.stringify(JSON.stringify(valid.git))} && JSON.stringify(${state}.methods)===${JSON.stringify(JSON.stringify(valid.methods))}`,'Older backup preserves earlier records and starts choices incomplete.');
  await click('#open-search');await fill('#lesson-search','Readable updates');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);
  await check(`!!document.querySelector('#search-results a[href="#choices"]')`,'Search finds the delivered choices lesson.');await click('#close-search');
}
