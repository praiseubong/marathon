import path from 'node:path';
import {mkdirSync,writeFileSync,existsSync,readFileSync} from 'node:fs';

export async function checkPrimitiveOutput({command,evaluate,click,fill,go,check,screenshot,qa,wait}) {
  const state="JSON.parse(localStorage.getItem('java-marathon-progress-v1'))";
  await go('choices/choices-review');
  await check(`!!document.querySelector('[data-view="choices"] a[href="#primitive-output"]')`,'Unit 19 links forward to Unit 20.');
  await go('primitive-output');
  await check(`document.title==='Primitive details and output reference | Java Marathon' && !document.querySelector('#primitive-types').hidden`,'Unit 20 opens at the first step.');
  await screenshot('primitive-desktop.png');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  const data=await evaluate('window.PRIMITIVE_DATA');
  for(const step of data.steps) {
    await go('primitive-output/'+step.id);
    await check(`document.querySelectorAll('[data-primitive-output-step]:not([hidden])').length===1 && !document.querySelector('#${step.id}').hidden && document.documentElement.scrollWidth===innerWidth`,'Each mobile primitive step is singular and fits: '+step.id);
    if(step.question) {
      const form=`[data-primitive-output-check="${step.id}"]`;
      await click(form+' button');
      await check(`document.querySelector('#${step.id}-feedback').textContent.includes('Choose an answer')`,'Unanswered primitive check provides guidance: '+step.id);
      for(let i=0;i<step.question.options.length;i++) {
        await click(`${form} input[value="${i}"]`);await click(form+' button');
        await check(`document.querySelector('#${step.id}-feedback').textContent===${JSON.stringify(step.question.feedback[i])} && document.querySelector('#${step.id}-feedback').classList.contains('${i===step.question.answer?'good':'bad'}')`,'Each primitive answer gets explained feedback: '+step.id+'/'+i);
      }
    }
  }
  await go('primitive-output/primitive-bits');
  const f=key=>`document.querySelector('#primitive-output-bits-${key}')`;
  await check(`${f('results')}.hidden`,'Bits wait for an explicit evaluation.');
  const failures=await evaluate(`(() => {
    const $=key=>document.querySelector('#primitive-output-bits-'+key), bin=n=>n.toString(2).padStart(4,'0'), failures=[];
    for(let v=0;v<16;v++)for(let m=0;m<16;m++){
      $('value').value=String(v);$('mask').value=String(m);$('form').dispatchEvent(new Event('submit',{bubbles:true,cancelable:true}));
      const expected=[['and',v&m],['or',v|m],['xor',v^m]];
      if($('results').hidden || expected.some(([key,n])=>$ (key+'-decimal').textContent!==String(n)||$(key+'-binary').textContent!==bin(n)) || !$('complement').textContent.startsWith('~'+v+' = '+(~v)+'.') || !$('full').textContent.endsWith((~v>>>0).toString(2).padStart(32,'0')))failures.push([v,m]);
    }return failures;
  })()`);
  await check(`${JSON.stringify(failures)}.length===0`,'All 256 value/mask pairs match the independently checked Java bit domain, including full signed complement.');
  await fill('#primitive-output-bits-value','12');await fill('#primitive-output-bits-mask','10');await click('#primitive-output-bits-form button');
  await fill('#primitive-output-bits-value','3');
  await check(`${f('and-decimal')}.textContent==='8' && ${f('snapshot')}.textContent.includes('value 12')`,'Editing a bit input preserves the last evaluated snapshot.');
  for(const [key,bad] of [['value',''],['value','-1'],['mask','16'],['mask','1.5']]) {
    await fill('#primitive-output-bits-value','12');await fill('#primitive-output-bits-mask','10');await fill('#primitive-output-bits-'+key,bad);await click('#primitive-output-bits-form button');
    await check(`${f('results')}.hidden && ${f('feedback')}.textContent.includes('two whole numbers')`,'Invalid bit input hides stale results: '+key+'/'+bad);
  }
  await fill('#primitive-output-bits-value','12');await fill('#primitive-output-bits-mask','10');await click('#primitive-output-bits-form button');
  await evaluate(`${f('lab')}.scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('primitive-model-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await evaluate(`${f('lab')}.scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('primitive-model-desktop.png');
  await go('primitive-output/primitive-build');
  await check(`!document.querySelector('#primitive-output-reference').open`,'Independent stock reference starts closed.');
  for(let i=0;i<3;i++)await click('#primitive-output-hint');
  await check(`document.querySelector('#primitive-output-hint').disabled && ${state}.primitiveOutput.assistance`,'Primitive hints stop after three and record assistance.');
  await click('#primitive-output-reference summary');
  await check(`document.querySelector('#primitive-output-reference').textContent.includes('(long) lots * unitsPerLot') && document.querySelector('#primitive-output-reference').textContent.includes('hasFlag(flags, 2)')`,'Stock reference exposes the early widening and real helper calls.');
  await go('primitive-output/primitive-review');await click('#primitive-output-complete');
  await check(`${state}.primitiveOutput.completedAt===null`,'Primitive completion requires all three evidence checks.');
  await evaluate(`document.querySelectorAll('#primitive-output-complete-form input').forEach(e=>e.checked=true)`);await click('#primitive-output-complete');
  const at=await evaluate(state+'.primitiveOutput.completedAt');await click('#primitive-output-complete');
  await check(`!!${JSON.stringify(at)} && ${state}.primitiveOutput.completedAt===${JSON.stringify(at)}`,'Repeated primitive completion preserves the original review schedule.');
  await fill('#primitive-output-review-answer','4000000000, 2.5');await click('#primitive-output-review-form button');
  await check(`document.querySelector('#primitive-output-review-feedback').classList.contains('good') && [...document.querySelectorAll('#primitive-output-review-dates .status-pill')].every(e=>e.textContent==='Upcoming')`,'Correct early primitive retrieval leaves future reviews upcoming.');
  await fill('#primitive-output-review-answer','-294967296,2');await click('#primitive-output-review-form button');
  await check(`document.querySelector('#primitive-output-review-feedback').classList.contains('bad') && ${state}.primitiveOutput.reviewHistory.length===2`,'Wrong type trace records a separate retrieval attempt.');
  await evaluate('location.reload()');await wait(200);
  await check(`${state}.primitiveOutput.completedAt===${JSON.stringify(at)} && document.querySelector('#primitive-output-progress-summary').textContent.includes('Completed (self-reported)')`,'Primitive progress persists across reload.');
  await go('revision');
  const downloads=path.join(qa,'primitive-backup-'+Date.now());mkdirSync(downloads,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:downloads});await click('#export-progress');
  const exported=path.join(downloads,'java-marathon-progress.json');
  for(let i=0;i<100&&!existsSync(exported);i++)await wait(100);
  const valid=JSON.parse(readFileSync(exported,'utf8'));
  await check(`${JSON.stringify(valid.primitiveOutput.completedAt)}===${JSON.stringify(at)} && ${JSON.stringify(JSON.stringify(valid.git))}===JSON.stringify(${state}.git)`,'Shared export carries primitive evidence and preserves earlier Git records.');
  const doc=await command('DOM.getDocument');const input=await command('DOM.querySelector',{nodeId:doc.root.nodeId,selector:'#import-progress'});
  for(const changes of [{checks:[true]},{assistance:'yes'},{reviewHistory:[{at:'bad',correct:true}]},{completedAt:'bad'}]) {
    const file=path.join(qa,'bad-primitive-progress.json');writeFileSync(file,JSON.stringify({...valid,primitiveOutput:{...valid.primitiveOutput,...changes}}));
    await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[file]});await wait(180);
    await check(`document.querySelector('#import-preview').hidden && document.querySelector('#import-feedback').textContent.includes('primitives and output progress is invalid') && ${state}.primitiveOutput.completedAt===${JSON.stringify(at)}`,'Malformed primitive backup preserves current evidence.');
  }
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[exported]});await wait(180);
  await check(`document.querySelector('#import-description').textContent.includes('Primitives and output: completed') && document.querySelector('#import-description').textContent.includes('all '+window.COURSE_DATA.units.filter(u=>u.route&&!['setup','output'].includes(u.id)).length+' units')`,'Import preview describes all eighteen progress records.');await click('#confirm-import');
  await check(`${state}.primitiveOutput.completedAt===${JSON.stringify(at)} && ${state}.primitiveOutput.reviewHistory.length===2`,'Current primitive backup restores completion and reviews.');
  const legacy={...valid};delete legacy.primitiveOutput;const older=path.join(qa,'seventeen-record-legacy.json');writeFileSync(older,JSON.stringify(legacy));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[older]});await wait(180);await click('#confirm-import');
  await check(`${state}.primitiveOutput.completedAt===null && JSON.stringify(${state}.git)===${JSON.stringify(JSON.stringify(valid.git))} && JSON.stringify(${state}.choices)===${JSON.stringify(JSON.stringify(valid.choices))}`,'Legacy backup retains earlier evidence and starts Unit 20 incomplete.');
  await click('#open-search');await fill('#lesson-search','Primitive details');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);
  await check(`!!document.querySelector('#search-results a[href="#primitive-output"]')`,'Search finds the primitive lesson.');await click('#close-search');
}
