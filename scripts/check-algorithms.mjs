import path from 'node:path';
import {mkdirSync,writeFileSync,existsSync,readFileSync} from 'node:fs';

export async function checkAlgorithms({command,evaluate,click,fill,go,check,screenshot,qa,wait}) {
  const state="JSON.parse(localStorage.getItem('java-marathon-progress-v1'))";
  await go('primitive-output/primitive-review');
  await check(`!!document.querySelector('[data-view="primitive-output"] a[href="#algorithm-practice"]')`,'Unit 20 links forward to Unit 21.');
  await go('algorithm-practice');
  await check(`document.title==='Algorithm design and bounded practice | Java Marathon' && !document.querySelector('#algorithm-plan').hidden`,'Unit 21 opens at the first step.');
  await screenshot('algorithm-desktop.png');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  const data=await evaluate('window.ALGORITHMS_DATA');
  for(const step of data.steps) {
    await go('algorithm-practice/'+step.id);
    await check(`document.querySelectorAll('[data-algorithm-practice-step]:not([hidden])').length===1 && !document.querySelector('#${step.id}').hidden && document.documentElement.scrollWidth===innerWidth`,'Each mobile algorithm step is singular and fits: '+step.id);
    if(step.question) {
      const form=`[data-algorithm-practice-check="${step.id}"]`;
      await click(form+' button');
      await check(`document.querySelector('#${step.id}-feedback').textContent.includes('Choose an answer')`,'Unanswered algorithm check provides guidance: '+step.id);
      for(let i=0;i<step.question.options.length;i++) {
        await click(`${form} input[value="${i}"]`);await click(form+' button');
        await check(`document.querySelector('#${step.id}-feedback').textContent===${JSON.stringify(step.question.feedback[i])} && document.querySelector('#${step.id}-feedback').classList.contains('${i===step.question.answer?'good':'bad'}')`,'Each algorithm answer gets explained feedback: '+step.id+'/'+i);
      }
    }
  }
  await go('algorithm-practice/algorithm-nested');
  const f=key=>`document.querySelector('#algorithm-practice-work-${key}')`;
  await check(`${f('results')}.hidden`,'Work counts wait for an explicit comparison.');
  for(let n=0;n<=10;n++) {
    await fill('#algorithm-practice-work-limit',String(n));await click('#algorithm-practice-work-form button');
    for(const [suffix,limit] of [['base',n],['double',2*n]]) {
      await check(`${f('sequential-body-'+suffix)}.textContent==='${2*limit}' && ${f('sequential-tests-'+suffix)}.textContent==='${2*(limit+1)}' && ${f('nested-body-'+suffix)}.textContent==='${limit*limit}' && ${f('nested-tests-'+suffix)}.textContent==='${(limit+1)*(limit+1)}'`,'Work counts match independently checked loop contracts: '+n+'/'+suffix);
    }
    await check(`${f('explanation')}.textContent.includes(${JSON.stringify(n===0?'inner loop never starts':'quadruples')})`,'Work explanation handles zero versus positive limits: '+n);
  }
  await fill('#algorithm-practice-work-limit','3');await click('#algorithm-practice-work-form button');
  await fill('#algorithm-practice-work-limit','6');
  await check(`${f('sequential-body-base')}.textContent==='6' && ${f('snapshot')}.textContent.includes('n: 3')`,'Editing n preserves the last evaluated work snapshot.');
  for(const bad of ['','-1','11','1.5']) {
    await fill('#algorithm-practice-work-limit',bad);await click('#algorithm-practice-work-form button');
    await check(`${f('results')}.hidden && ${f('feedback')}.textContent.includes('whole number')`,'Invalid work input hides stale counts: '+bad);
  }
  await fill('#algorithm-practice-work-limit','3');await click('#algorithm-practice-work-form button');
  await evaluate(`${f('lab')}.scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('algorithm-model-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await evaluate(`${f('lab')}.scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('algorithm-model-desktop.png');
  await go('algorithm-practice/algorithm-build');
  await check(`!document.querySelector('#algorithm-practice-reference').open`,'Independent algorithm reference starts closed.');
  for(let i=0;i<3;i++)await click('#algorithm-practice-hint');
  await check(`document.querySelector('#algorithm-practice-hint').disabled && ${state}.algorithmPractice.assistance`,'Algorithm hints stop after three and record assistance.');
  await click('#algorithm-practice-reference summary');
  await check(`document.querySelector('#algorithm-practice-reference').textContent.includes('break search;') && document.querySelector('#algorithm-practice-reference').textContent.includes('int bodyVisits')`,'Algorithm reference exposes the labelled exit and counted helper.');
  await go('algorithm-practice/algorithm-review');await click('#algorithm-practice-complete');
  await check(`${state}.algorithmPractice.completedAt===null`,'Algorithm completion requires all three evidence checks.');
  await evaluate(`document.querySelectorAll('#algorithm-practice-complete-form input').forEach(e=>e.checked=true)`);await click('#algorithm-practice-complete');
  const at=await evaluate(state+'.algorithmPractice.completedAt');await click('#algorithm-practice-complete');
  await check(`!!${JSON.stringify(at)} && ${state}.algorithmPractice.completedAt===${JSON.stringify(at)}`,'Repeated algorithm completion preserves the original review schedule.');
  await fill('#algorithm-practice-review-answer','10, 6');await click('#algorithm-practice-review-form button');
  await check(`document.querySelector('#algorithm-practice-review-feedback').classList.contains('good') && [...document.querySelectorAll('#algorithm-practice-review-dates .status-pill')].every(e=>e.textContent==='Upcoming')`,'Correct early algorithm retrieval leaves future reviews upcoming.');
  await fill('#algorithm-practice-review-answer','16,6');await click('#algorithm-practice-review-form button');
  await check(`document.querySelector('#algorithm-practice-review-feedback').classList.contains('bad') && ${state}.algorithmPractice.reviewHistory.length===2`,'Wrong type trace records a separate retrieval attempt.');
  await evaluate('location.reload()');await wait(200);
  await check(`${state}.algorithmPractice.completedAt===${JSON.stringify(at)} && document.querySelector('#algorithm-practice-progress-summary').textContent.includes('Completed (self-reported)')`,'Algorithm progress persists across reload.');
  await go('revision');
  const downloads=path.join(qa,'algorithm-backup-'+Date.now());mkdirSync(downloads,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:downloads});await click('#export-progress');
  const exported=path.join(downloads,'java-marathon-progress.json');
  for(let i=0;i<100&&!existsSync(exported);i++)await wait(100);
  const valid=JSON.parse(readFileSync(exported,'utf8'));
  await check(`${JSON.stringify(valid.algorithmPractice.completedAt)}===${JSON.stringify(at)} && ${JSON.stringify(JSON.stringify(valid.git))}===JSON.stringify(${state}.git)`,'Shared export carries algorithm evidence and preserves earlier Git records.');
  const doc=await command('DOM.getDocument');const input=await command('DOM.querySelector',{nodeId:doc.root.nodeId,selector:'#import-progress'});
  for(const changes of [{checks:[true]},{assistance:'yes'},{reviewHistory:[{at:'bad',correct:true}]},{completedAt:'bad'}]) {
    const file=path.join(qa,'bad-algorithm-progress.json');writeFileSync(file,JSON.stringify({...valid,algorithmPractice:{...valid.algorithmPractice,...changes}}));
    await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[file]});await wait(180);
    await check(`document.querySelector('#import-preview').hidden && document.querySelector('#import-feedback').textContent.includes('algorithm practice progress is invalid') && ${state}.algorithmPractice.completedAt===${JSON.stringify(at)}`,'Malformed algorithm backup preserves current evidence.');
  }
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[exported]});await wait(180);
  await check(`document.querySelector('#import-description').textContent.includes('Algorithm practice: completed') && document.querySelector('#import-description').textContent.includes('all '+window.COURSE_DATA.units.filter(u=>u.route&&!['setup','output'].includes(u.id)).length+' units')`,'Import preview describes all nineteen progress records.');await click('#confirm-import');
  await check(`${state}.algorithmPractice.completedAt===${JSON.stringify(at)} && ${state}.algorithmPractice.reviewHistory.length===2`,'Current algorithm backup restores completion and reviews.');
  const legacy={...valid};delete legacy.algorithmPractice;const older=path.join(qa,'eighteen-record-legacy.json');writeFileSync(older,JSON.stringify(legacy));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[older]});await wait(180);await click('#confirm-import');
  await check(`${state}.algorithmPractice.completedAt===null && JSON.stringify(${state}.git)===${JSON.stringify(JSON.stringify(valid.git))} && JSON.stringify(${state}.choices)===${JSON.stringify(JSON.stringify(valid.choices))} && JSON.stringify(${state}.primitiveOutput)===${JSON.stringify(JSON.stringify(valid.primitiveOutput))}`,'Legacy backup retains earlier evidence, including Unit 20, and starts Unit 21 incomplete.');
  await click('#open-search');await fill('#lesson-search','Algorithm design');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);
  await check(`!!document.querySelector('#search-results a[href="#algorithm-practice"]')`,'Search finds the algorithm lesson.');await click('#close-search');
}
