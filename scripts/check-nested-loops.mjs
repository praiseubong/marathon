import {existsSync,mkdirSync,writeFileSync,readFileSync} from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';

export async function checkNestedLoops({command,evaluate,click,fill,go,check,screenshot,qa,wait,checks,base}) {
  const prior=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);delete prior.nestedLoops;
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(prior))});location.reload()`);
  await go('input-loops/until-review');await click('[data-view="input-loops"] a[href="#nested-loops"]');
  await check(`location.hash==='#nested-loops' && document.title==='Nested loops and loop control | Java Marathon' && document.querySelectorAll('[data-nested-loops-step]:not([hidden])').length===1`, 'Unit 13 links forward to nested loops, opening one step.');
  await check(`document.querySelector('#nested-loops-progress-summary').textContent.includes('Not completed') && document.querySelector('#input-loops-progress-summary').textContent.includes('Completed (self-reported)')`, 'An older eleven-record backup preserves input-loop progress and starts nested loops incomplete.');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  for(const step of await evaluate('window.NESTED_LOOPS_DATA.steps')) {
    await go(`nested-loops/${step.id}`);
    await check(`document.documentElement.scrollWidth<=window.innerWidth+1`, `Nested-loop step fits the mobile viewport: ${step.id}`);
    if(!step.question)continue;
    await click(`[data-nested-loops-check="${step.id}"] button`);
    assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent.includes('Choose an answer first')`));
    for(let choice=0;choice<step.question.options.length;choice++) {
      await click(`input[name="${step.id}"][value="${choice}"]`);await click(`[data-nested-loops-check="${step.id}"] button`);
      assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent===${JSON.stringify(step.question.feedback[choice])} && document.querySelector('#${step.id}-feedback').classList.contains('${choice===step.question.answer?'good':'bad'}')`),`${step.id}/${choice}`);
    }
    checks.push(`All choices and the unanswered state work for ${step.id}.`);
  }
  await go('nested-loops/nested-trace');
  const field=name=>`document.querySelector('#nested-loops-nest-${name}')`;
  const next=()=>click('#nested-loops-nest-next');
  const start=async(rows,seats)=>{await fill('#nested-loops-nest-rows',String(rows));await fill('#nested-loops-nest-seats',String(seats));await click('#nested-loops-nest-form button');};
  await check(`${field('results')}.hidden && ${field('next')}.disabled`, 'The nested model begins without a fabricated trace.');
  for(let rows=0;rows<=3;rows++)for(let seats=0;seats<=3;seats++) {
    await start(rows,seats);
    assert(await evaluate(`${field('row')}.textContent==='Not created yet' && ${field('seat')}.textContent==='Not created yet' && ${field('labels')}.textContent==='0' && ${field('output')}.textContent==='' && ${field('outerTests')}.textContent==='0' && ${field('innerSetups')}.textContent==='0'`));
    await next();
    assert(await evaluate(`${field('row')}.textContent==='1' && ${field('outerTests')}.textContent==='0'`));
    let output='',labels=0,innerTests=0;
    for(let row=1;row<=rows;row++) {
      await next();
      assert(await evaluate(`${field('condition')}.textContent==='row <= rows is true (${row} <= ${rows})' && ${field('outerTests')}.textContent==='${row}' && ${field('innerSetups')}.textContent==='${row-1}'`));
      await next();
      assert(await evaluate(`${field('seat')}.textContent==='1' && ${field('row')}.textContent==='${row}' && ${field('innerSetups')}.textContent==='${row}' && ${field('labels')}.textContent==='${labels}'`));
      for(let seat=1;seat<=seats;seat++) {
        await next();innerTests++;
        assert(await evaluate(`${field('condition')}.textContent==='seat <= seatsPerRow is true (${seat} <= ${seats})' && ${field('innerTests')}.textContent==='${innerTests}' && ${field('row')}.textContent==='${row}' && ${field('seat')}.textContent==='${seat}'`));
        await next();output+=`Row ${row} seat ${seat}\n`;
        assert(await evaluate(`${field('output')}.textContent===${JSON.stringify(output)} && ${field('labels')}.textContent==='${labels}'`));
        await next();labels++;
        assert(await evaluate(`${field('labels')}.textContent==='${labels}' && ${field('seat')}.textContent==='${seat}'`));
        await next();
        assert(await evaluate(`${field('seat')}.textContent==='${seat+1}' && ${field('row')}.textContent==='${row}'`));
      }
      await next();innerTests++;
      assert(await evaluate(`${field('condition')}.textContent==='seat <= seatsPerRow is false (${seats+1} <= ${seats})' && ${field('seat')}.textContent==='Out of scope' && ${field('row')}.textContent==='${row}' && ${field('innerTests')}.textContent==='${innerTests}'`));
      await next();
      assert(await evaluate(`${field('row')}.textContent==='${row+1}' && ${field('seat')}.textContent==='Out of scope' && ${field('innerSetups')}.textContent==='${row}'`));
    }
    await next();
    await check(`${field('row')}.textContent==='Out of scope' && ${field('outerTests')}.textContent==='${rows+1}' && ${field('innerSetups')}.textContent==='${rows}' && ${field('innerTests')}.textContent==='${rows*(seats+1)}' && ${field('labels')}.textContent==='${rows*seats}' && ${field('output')}.textContent===${JSON.stringify(output)}`, `The ${rows} by ${seats} trace separates setup, test and body counts before the summary.`);
    await next();output+=`Labels: ${labels}\n`;await next();
    await check(`${field('output')}.textContent===${JSON.stringify(output)} && ${field('next')}.disabled && ${field('feedback')}.textContent===''`, `The ${rows} by ${seats} trace prints one final total and matches tested Java output.`);
  }
  await start(2,3);await next();await fill('#nested-loops-nest-rows','0');await fill('#nested-loops-nest-seats','0');await next();
  await check(`${field('snapshot')}.textContent==='This run: rows = 2; seatsPerRow = 3.' && ${field('condition')}.textContent==='row <= rows is true (1 <= 2)'`, 'Editing dimensions does not change the active nested trace.');
  for(const [rows,seats] of [['',2],[-1,2],[4,2],[1.5,2],[2,''],[2,-1],[2,4],[2,1.5]]) {
    await start(rows,seats);
    assert(await evaluate(`${field('feedback')}.classList.contains('bad') && ${field('snapshot')}.textContent==='This run: rows = 2; seatsPerRow = 3.' && ${field('outerTests')}.textContent==='1'`));
  }
  checks.push('Invalid dimensions preserve the active trace and provide recovery feedback.');
  await fill('#nested-loops-nest-rows','2');await fill('#nested-loops-nest-seats','2');await evaluate(`document.querySelector('#nested-loops-nest-seats').focus()`);
  await command('Input.dispatchKeyEvent',{type:'keyDown',key:'Enter',code:'Enter',windowsVirtualKeyCode:13,text:'\r',unmodifiedText:'\r'});await command('Input.dispatchKeyEvent',{type:'keyUp',key:'Enter',code:'Enter',windowsVirtualKeyCode:13});
  await check(`${field('row')}.textContent==='Not created yet' && ${field('labels')}.textContent==='0' && ${field('innerSetups')}.textContent==='0' && ${field('snapshot')}.textContent==='This run: rows = 2; seatsPerRow = 2.' && !${field('next')}.disabled`, 'Keyboard restart clears the old nested trace and applies the new dimensions.');
  await evaluate(`for(let i=0;i<100&&!document.querySelector('#nested-loops-nest-next').disabled;i++)document.querySelector('#nested-loops-nest-next').click()`);
  await evaluate(`document.querySelector('#nested-loops-nest-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('nested-loops-model-mobile.png');
  await evaluate(`document.querySelector('#nested-loops-nest-output').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('nested-loops-state-mobile.png');
  await go('nested-loops');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('nested-loops-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await go('nested-loops/nested-trace');await evaluate(`document.querySelector('#nested-loops-nest-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('nested-loops-model-desktop.png');
  await go('nested-loops');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('nested-loops-desktop.png');
  await go('nested-loops/nested-build');await click('#nested-loops-hint');await click('#nested-loops-hint');await click('#nested-loops-hint');
  await check(`document.querySelector('#nested-loops-hint').disabled && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).nestedLoops.assistance`, 'Nested-loop hints stop after three and record assistance for this lesson.');
  await go('nested-loops/nested-review');await click('#nested-loops-complete');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).nestedLoops.completedAt===null`, 'Nested-loop completion requires its own three evidence checks.');
  await evaluate(`document.querySelectorAll('#nested-loops-complete-form input').forEach(e=>e.checked=true)`);await click('#nested-loops-complete');
  const completed=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).nestedLoops.completedAt`);await click('#nested-loops-complete');
  await check(`!!${JSON.stringify(completed)} && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).nestedLoops.completedAt===${JSON.stringify(completed)}`, 'Nested-loop completion persists without resetting its review schedule.');
  await fill('#nested-loops-review-answer','4, 2');await click('#nested-loops-review-form button');
  await check(`document.querySelector('#nested-loops-review-feedback').classList.contains('good') && [...document.querySelectorAll('#nested-loops-review-dates .status-pill')].every(e=>e.textContent==='Upcoming')`, 'An early nested-loop review accepts the trace without completing future reviews.');
  await evaluate('location.reload()');await wait(300);
  await check(`document.querySelector('#nested-loops-progress-summary').textContent.includes('Completed (self-reported)') && document.querySelector('#nested-loops-progress-summary').textContent.includes('Hints / reference used')`, 'Nested-loop completion and assistance survive reload.');
  const ten=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);ten.nestedLoops.completedAt=base.toISOString();ten.nestedLoops.reviewHistory=[];
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(ten))});location.reload()`);await wait(300);
  await fill('#nested-loops-review-answer','1,3');await click('#nested-loops-review-form button');
  await check(`document.querySelector('#nested-loops-review-dates .status-pill').textContent==='Needs another try'`, 'An incorrect overdue nested-loop review records a retry need.');
  await fill('#nested-loops-review-answer','4,2');await click('#nested-loops-review-form button');
  await check(`document.querySelector('#nested-loops-review-dates .status-pill').textContent==='Attempt recorded' && document.querySelectorAll('#nested-loops-review-dates .status-pill')[1].textContent==='Upcoming'`, 'A corrected nested-loop review updates only its due slot.');
  const after=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);delete after.nestedLoops;
  assert.deepEqual(after,prior);checks.push('Nested-loop practice and reviews preserve all eleven earlier progress records.');
  await go('revision');const directory=path.join(qa,`twelve-units-${Date.now()}`);mkdirSync(directory,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:directory});await click('#export-progress');
  const exported=path.join(directory,'java-marathon-progress.json');for(let i=0;i<100&&!existsSync(exported);i++)await wait(100);
  assert(existsSync(exported));const backup=JSON.parse(readFileSync(exported,'utf8'));assert(backup.nestedLoops.completedAt&&backup.inputLoops.completedAt);checks.push('The backup includes nested-loop progress and all earlier records.');
  const doc=await command('DOM.getDocument');const input=await command('DOM.querySelector',{nodeId:doc.root.nodeId,selector:'#import-progress'});
  const saved=await evaluate(`localStorage.getItem('java-marathon-progress-v1')`);
  const bad=path.join(qa,'bad-nested-loops-progress.json');writeFileSync(bad,JSON.stringify({...backup,nestedLoops:{...backup.nestedLoops,assistance:'yes'}}));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[bad]});await wait(120);
  await check(`document.querySelector('#import-feedback').textContent.includes('nested loops progress is invalid') && document.querySelector('#import-preview').hidden && localStorage.getItem('java-marathon-progress-v1')===${JSON.stringify(saved)}`, 'Malformed nested-loop progress cannot overwrite saved work.');
  const legacy=path.join(qa,'eleven-unit-legacy.json');writeFileSync(legacy,JSON.stringify(prior));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[legacy]});await wait(120);await click('#confirm-import');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).nestedLoops.completedAt===null && [...document.querySelectorAll('#nested-loops-complete-form input')].every(e=>!e.checked) && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).inputLoops.completedAt!==null`, 'An older eleven-record backup preserves input-loop progress and clears absent nested-loop progress.');
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[exported]});await wait(120);
  await check(`document.querySelector('#import-description').textContent.includes('all '+window.COURSE_DATA.units.filter(unit => unit.route && !['setup','output'].includes(unit.id)).length+' units') && document.querySelector('#import-description').textContent.includes('Nested loops: completed')`, 'Import preview includes nested-loop progress before confirmation.');
  await click('#confirm-import');assert.deepEqual(await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`),backup);checks.push('The twelve-record backup restores completion and review history exactly.');
  await click('#open-search');await fill('#lesson-search','Nested loops and loop control');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);await click('#search-results a');
  await check(`location.hash==='#nested-loops' && !document.querySelector('#search-dialog').open`, 'Search opens the delivered nested-loop lesson.');
}
