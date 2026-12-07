import {existsSync,mkdirSync,writeFileSync,readFileSync} from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';

export async function checkInputLoops({command,evaluate,click,fill,go,check,screenshot,qa,wait,checks,base}) {
  const prior=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);delete prior.inputLoops;
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(prior))});location.reload()`);
  await go('for-loops/for-review');await click('[data-view="for-loops"] a[href="#input-loops"]');
  await check(`location.hash==='#input-loops' && document.title==='Input loops and stopping rules | Java Marathon' && document.querySelectorAll('[data-input-loops-step]:not([hidden])').length===1`, 'Unit 12 links forward to the input-loop lesson, opening one step.');
  await check(`document.querySelector('#input-loops-progress-summary').textContent.includes('Not completed') && document.querySelector('#for-loops-progress-summary').textContent.includes('Completed (self-reported)')`, 'An older ten-record backup preserves for progress and starts input loops incomplete.');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  for(const step of await evaluate('window.INPUT_LOOPS_DATA.steps')) {
    await go(`input-loops/${step.id}`);
    await check(`document.documentElement.scrollWidth<=window.innerWidth+1`, `Input-loop step fits the mobile viewport: ${step.id}`);
    if(!step.question)continue;
    await click(`[data-input-loops-check="${step.id}"] button`);
    assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent.includes('Choose an answer first')`));
    for(let choice=0;choice<step.question.options.length;choice++) {
      await click(`input[name="${step.id}"][value="${choice}"]`);await click(`[data-input-loops-check="${step.id}"] button`);
      assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent===${JSON.stringify(step.question.feedback[choice])} && document.querySelector('#${step.id}-feedback').classList.contains('${choice===step.question.answer?'good':'bad'}')`),`${step.id}/${choice}`);
    }
    checks.push(`All choices and the unanswered state work for ${step.id}.`);
  }
  await go('input-loops/until-trace');
  const field=name=>`document.querySelector('#input-loops-stream-${name}')`;
  const clickNext=()=>click('#input-loops-stream-next');
  const send=async value=>{await fill('#input-loops-stream-line',String(value));await click('#input-loops-stream-submit');};
  await check(`${field('results')}.hidden && ${field('next')}.disabled`, 'The input-stream model has no fabricated run before starting.');
  for(const sequence of [[],[0],[7],[4,0,7],[100]]) {
    await click('#input-loops-stream-start');
    await check(`${field('pages')}.textContent==='Not read yet' && ${field('entries')}.textContent==='0' && ${field('total')}.textContent==='0' && ${field('output')}.textContent==='' && ${field('line')}.disabled`, `Starting the ${JSON.stringify(sequence)} trace resets values before prompting.`);
    await clickNext();let prompts=1, total=0, entries=0;
    for(const value of sequence) {
      const beforeOutput='Pages (-1 to finish):\n'.repeat(prompts);
      await send(value);
      assert(await evaluate(`${field('pages')}.textContent==='${value}' && ${field('lines')}.textContent==='${entries+1}' && ${field('entries')}.textContent==='${entries}' && ${field('tests')}.textContent==='${entries}' && ${field('total')}.textContent==='${total}' && ${field('line')}.disabled`));
      await clickNext();
      assert(await evaluate(`${field('condition')}.textContent==='pages != -1 is true (pages = ${value})' && ${field('total')}.textContent==='${total}' && ${field('entries')}.textContent==='${entries}' && ${field('feedback')}.textContent===''`));
      total+=value;await clickNext();
      assert(await evaluate(`${field('total')}.textContent==='${total}' && ${field('entries')}.textContent==='${entries}' && ${field('output')}.textContent===${JSON.stringify(beforeOutput)}`));
      entries++;await clickNext();
      assert(await evaluate(`${field('entries')}.textContent==='${entries}' && ${field('lines')}.textContent==='${entries}' && ${field('tests')}.textContent==='${entries}'`));
      await clickNext();prompts++;
      assert(await evaluate(`${field('next')}.disabled && !${field('line')}.disabled && ${field('output')}.textContent===${JSON.stringify('Pages (-1 to finish):\n'.repeat(prompts))}`));
    }
    await send(-1);await clickNext();
    await check(`${field('condition')}.textContent==='pages != -1 is false (pages = -1)' && ${field('lines')}.textContent==='${entries+1}' && ${field('tests')}.textContent==='${entries+1}' && ${field('entries')}.textContent==='${entries}' && ${field('total')}.textContent==='${total}' && ${field('line')}.disabled`, `The sentinel is read but excluded from the ${JSON.stringify(sequence)} data count and total.`);
    await clickNext();await clickNext();
    const expected='Pages (-1 to finish):\n'.repeat(prompts)+`Entries:\n${entries}\nTotal pages:\n${total}\nLog finished\n`;
    await check(`${field('output')}.textContent===${JSON.stringify(expected)} && ${field('next')}.disabled && ${field('submit')}.disabled && ${field('feedback')}.textContent===''`, `The ${JSON.stringify(sequence)} trace prints one summary, clears earlier input guidance and matches real Java output.`);
    await evaluate(`document.querySelector('#input-loops-stream-form').dispatchEvent(new Event('submit',{cancelable:true}))`);
    assert(await evaluate(`${field('output')}.textContent===${JSON.stringify(expected)} && ${field('lines')}.textContent==='${entries+1}'`));
  }
  checks.push('Completed stream traces ignore extra stepping and submitted lines after the sentinel.');
  await click('#input-loops-stream-start');await clickNext();await fill('#input-loops-stream-line','4');await clickNext();
  await check(`${field('pages')}.textContent==='Not read yet' && ${field('lines')}.textContent==='0' && ${field('output')}.textContent===${JSON.stringify('Pages (-1 to finish):\n')}`, 'Typing without submission leaves the Java read waiting and prints no duplicate prompt.');
  for(const value of ['','two','1.0','1e2','-2','101','<b>4</b>']) {
    await send(value);
    assert(await evaluate(`${field('feedback')}.classList.contains('bad') && ${field('lines')}.textContent==='0' && ${field('pages')}.textContent==='Not read yet' && ${field('next')}.disabled && !${field('line')}.disabled`),value);
  }
  checks.push('The model rejects malformed and out-of-contract input without pretending the Java example validates it.');
  await fill('#input-loops-stream-line','  +4  ');await evaluate(`document.querySelector('#input-loops-stream-line').focus()`);
  await command('Input.dispatchKeyEvent',{type:'keyDown',key:'Enter',code:'Enter',windowsVirtualKeyCode:13,text:'\r',unmodifiedText:'\r'});await command('Input.dispatchKeyEvent',{type:'keyUp',key:'Enter',code:'Enter',windowsVirtualKeyCode:13});
  await check(`${field('pages')}.textContent==='4' && ${field('lines')}.textContent==='1' && ${field('total')}.textContent==='0' && !${field('next')}.disabled`, 'Keyboard submission reads a trimmed signed integer without processing it early.');
  for(let n=0;n<4;n++)await clickNext();await send(-1);await clickNext();await clickNext();
  await evaluate(`document.querySelector('#input-loops-stream-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('input-loops-model-mobile.png');
  await evaluate(`document.querySelector('#input-loops-stream-form').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('input-loops-state-mobile.png');
  await click('#input-loops-stream-start');
  await check(`${field('read')}.textContent==='None' && ${field('line')}.value==='' && ${field('pages')}.textContent==='Not read yet' && ${field('tests')}.textContent==='0' && ${field('entries')}.textContent==='0' && ${field('output')}.textContent===''`, 'Restart clears the completed stream, input history and counters.');
  await go('input-loops');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('input-loops-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await go('input-loops/until-trace');await clickNext();await send(0);for(let n=0;n<4;n++)await clickNext();await send(-1);await clickNext();await clickNext();
  await evaluate(`document.querySelector('#input-loops-stream-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('input-loops-model-desktop.png');
  await go('input-loops');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('input-loops-desktop.png');
  await go('input-loops/until-build');await click('#input-loops-hint');await click('#input-loops-hint');await click('#input-loops-hint');
  await check(`document.querySelector('#input-loops-hint').disabled && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).inputLoops.assistance`, 'Input-loop hints stop after three and record assistance for this lesson.');
  await go('input-loops/until-review');await click('#input-loops-complete');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).inputLoops.completedAt===null`, 'Input-loop completion requires its own three evidence checks.');
  await evaluate(`document.querySelectorAll('#input-loops-complete-form input').forEach(e=>e.checked=true)`);await click('#input-loops-complete');
  const completed=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).inputLoops.completedAt`);await click('#input-loops-complete');
  await check(`!!${JSON.stringify(completed)} && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).inputLoops.completedAt===${JSON.stringify(completed)}`, 'Input-loop completion persists without resetting its review schedule.');
  await fill('#input-loops-review-answer','-1, 3');await click('#input-loops-review-form button');
  await check(`document.querySelector('#input-loops-review-feedback').classList.contains('good') && [...document.querySelectorAll('#input-loops-review-dates .status-pill')].every(e=>e.textContent==='Upcoming')`, 'An early input-loop review accepts the trace without completing future reviews.');
  await evaluate('location.reload()');await wait(300);
  await check(`document.querySelector('#input-loops-progress-summary').textContent.includes('Completed (self-reported)') && document.querySelector('#input-loops-progress-summary').textContent.includes('Hints / reference used')`, 'Input-loop completion and assistance survive reload.');
  const ten=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);ten.inputLoops.completedAt=base.toISOString();ten.inputLoops.reviewHistory=[];
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(ten))});location.reload()`);await wait(300);
  await fill('#input-loops-review-answer','1,3');await click('#input-loops-review-form button');
  await check(`document.querySelector('#input-loops-review-dates .status-pill').textContent==='Needs another try'`, 'An incorrect overdue input-loop review records a retry need.');
  await fill('#input-loops-review-answer','-1,3');await click('#input-loops-review-form button');
  await check(`document.querySelector('#input-loops-review-dates .status-pill').textContent==='Attempt recorded' && document.querySelectorAll('#input-loops-review-dates .status-pill')[1].textContent==='Upcoming'`, 'A corrected input-loop review updates only its due slot.');
  const after=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);delete after.inputLoops;
  assert.deepEqual(after,prior);checks.push('Input-loop practice and reviews preserve all ten earlier progress records.');
  await go('revision');const directory=path.join(qa,`eleven-units-${Date.now()}`);mkdirSync(directory,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:directory});await click('#export-progress');
  const exported=path.join(directory,'java-marathon-progress.json');for(let i=0;i<100&&!existsSync(exported);i++)await wait(100);
  assert(existsSync(exported));const backup=JSON.parse(readFileSync(exported,'utf8'));assert(backup.inputLoops.completedAt&&backup.forLoops.completedAt);checks.push('The backup includes input-loop progress and all earlier records.');
  const doc=await command('DOM.getDocument');const input=await command('DOM.querySelector',{nodeId:doc.root.nodeId,selector:'#import-progress'});
  const saved=await evaluate(`localStorage.getItem('java-marathon-progress-v1')`);
  const bad=path.join(qa,'bad-input-loops-progress.json');writeFileSync(bad,JSON.stringify({...backup,inputLoops:{...backup.inputLoops,assistance:'yes'}}));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[bad]});await wait(120);
  await check(`document.querySelector('#import-feedback').textContent.includes('input loops progress is invalid') && document.querySelector('#import-preview').hidden && localStorage.getItem('java-marathon-progress-v1')===${JSON.stringify(saved)}`, 'Malformed input-loop progress cannot overwrite saved work.');
  const legacy=path.join(qa,'ten-unit-legacy.json');writeFileSync(legacy,JSON.stringify(prior));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[legacy]});await wait(120);await click('#confirm-import');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).inputLoops.completedAt===null && [...document.querySelectorAll('#input-loops-complete-form input')].every(e=>!e.checked) && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).forLoops.completedAt!==null`, 'An older ten-record backup preserves for progress and clears absent input-loop progress.');
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[exported]});await wait(120);
  await check(`document.querySelector('#import-description').textContent.includes('all '+window.COURSE_DATA.units.filter(unit => unit.route && !['setup','output'].includes(unit.id)).length+' units') && document.querySelector('#import-description').textContent.includes('Input loops: completed')`, 'Import preview includes input-loop progress before confirmation.');
  await click('#confirm-import');assert.deepEqual(await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`),backup);checks.push('The eleven-record backup restores completion and review history exactly.');
  await click('#open-search');await fill('#lesson-search','Input loops and stopping rules');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);await click('#search-results a');
  await check(`location.hash==='#input-loops' && !document.querySelector('#search-dialog').open`, 'Search opens the delivered input-loop lesson.');
}
