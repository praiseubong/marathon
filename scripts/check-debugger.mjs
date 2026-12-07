import {existsSync,mkdirSync,writeFileSync,readFileSync} from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';

export async function checkDebugger({command,evaluate,click,fill,go,check,screenshot,qa,wait,checks,base}) {
  const prior=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);delete prior.debugger;
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(prior))});location.reload()`);
  await go('nested-loops/nested-review');await click('[data-view="nested-loops"] a[href="#debugger"]');
  await check(`location.hash==='#debugger' && document.title==='Debugging loops with breakpoints | Java Marathon' && document.querySelectorAll('[data-debugger-step]:not([hidden])').length===1`, 'Unit 14 links forward to the debugger lesson, opening one step.');
  await check(`document.querySelector('#debugger-progress-summary').textContent.includes('Not completed') && document.querySelector('#nested-loops-progress-summary').textContent.includes('Completed (self-reported)')`, 'An older twelve-record backup preserves nested loops and starts the debugger lesson incomplete.');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  for(const step of await evaluate('window.DEBUGGER_DATA.steps')) {
    await go(`debugger/${step.id}`);
    await check(`document.documentElement.scrollWidth<=window.innerWidth+1`, `Debugger step fits the mobile viewport: ${step.id}`);
    if(step.sourceNumbered) {
      await check(`document.querySelectorAll('#${step.id} > .code-box .code-line').length>0 && document.querySelector('#${step.id} > .code-box .code-line').lastElementChild.textContent.startsWith(${JSON.stringify(step.id==='debug-build'?'//':'public class')})`, `Source numbers are separate from Java text in ${step.id}.`);
    }
    if(!step.question)continue;
    await click(`[data-debugger-check="${step.id}"] button`);
    assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent.includes('Choose an answer first')`));
    for(let choice=0;choice<step.question.options.length;choice++) {
      await click(`input[name="${step.id}"][value="${choice}"]`);await click(`[data-debugger-check="${step.id}"] button`);
      assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent===${JSON.stringify(step.question.feedback[choice])} && document.querySelector('#${step.id}-feedback').classList.contains('${choice===step.question.answer?'good':'bad'}')`),`${step.id}/${choice}`);
    }
    checks.push(`All choices and the unanswered state work for ${step.id}.`);
  }
  await go('debugger/debug-model');
  const field=name=>`document.querySelector('#debugger-pause-${name}')`;
  const next=()=>click('#debugger-pause-next');
  const cont=()=>click('#debugger-pause-continue');
  const start=async(mode)=>{await fill('#debugger-pause-version',mode);await click('#debugger-pause-form button');};
  await check(`${field('results')}.hidden && ${field('next')}.disabled && ${field('continue')}.disabled && ${field('inspect')}.disabled`, 'The debugger model has no invented pause before starting.');
  const models=await evaluate('window.DEBUGGER_DATA.debuggerModel');
  for(const [mode,model] of Object.entries(models)) {
    await start(mode);
    for(let index=0;index<model.frames.length;index++) {
      if(index)await next();
      const frame=model.frames[index];
      const values=['days','minutesPerDay','day','total'].map(key=>`${field(key)}.textContent===${JSON.stringify(frame[key]===null?'Out of scope':String(frame[key]))}`).join(' && ');
      await check(`${values} && ${field('location')}.textContent==='Paused before source line ${frame.line}.' && ${field('output')}.textContent===${JSON.stringify(frame.output)} && document.querySelectorAll('#debugger-pause-lab .active-line').length===1 && document.querySelector('#debugger-pause-lab .active-line').dataset.pauseLine==='${frame.line}' && !document.querySelector('[data-pause-source="${mode}"]').hidden && ${field('expression')}.textContent===''`, `The ${mode} pause ${index+1} matches real jdb locals, line, scope and output.`);
      await click('#debugger-pause-inspect');
      assert(await evaluate(`${field('expression')}.textContent===${JSON.stringify(`At this pause: total + minutesPerDay = ${frame.total+frame.minutesPerDay}. Stored total remains ${frame.total}.`)} && ${values}`));
    }
    await next();await next();await cont();await click('#debugger-pause-inspect');
    await check(`${field('location')}.textContent==='Program ended: no active main frame.' && ${field('total')}.textContent==='No active frame' && ${field('next')}.disabled && ${field('continue')}.disabled && ${field('inspect')}.disabled && ${field('output')}.textContent===${JSON.stringify(model.frames.at(-1).output)} && document.querySelectorAll('#debugger-pause-lab .active-line').length===0 && ${field('expression')}.textContent===''`, `The ${mode} run ends once, clears frame and inspection state, and ignores extra commands.`);
  }
  checks.push('Expression inspection at every recorded pause preserves the stored locals.');
  for(const [mode,line,totals] of [['bug',7,[0,10,10]],['fixed',8,[0,10,20]]]) {
    await start(mode);
    for(let day=1;day<=3;day++) {
      if(day>1)await cont();
      assert(await evaluate(`${field('day')}.textContent==='${day}' && ${field('total')}.textContent==='${totals[day-1]}' && ${field('location')}.textContent==='Paused before source line ${line}.' && ${field('output')}.textContent===''`));
    }
    await cont();
    await check(`${field('next')}.disabled && ${field('output')}.textContent===${JSON.stringify(`Total minutes: ${mode==='bug'?10:30}\n`)}`, `Continue visits each ${mode} breakpoint, then runs through the summary to exit.`);
  }
  await start('bug');await next();await cont();await click('#debugger-pause-inspect');
  await check(`${field('day')}.textContent==='2' && ${field('total')}.textContent==='10' && ${field('expression')}.textContent.includes('= 20.')`, 'A mixed Next/Continue run reaches the second-day evidence before the reset.');
  await next();
  await check(`${field('total')}.textContent==='0' && ${field('location')}.textContent==='Paused before source line 8.' && ${field('expression')}.textContent===''`, 'Stepping over the reset exposes the wrong transition and clears the old inspection.');
  await fill('#debugger-pause-version','fixed');
  await check(`${field('snapshot')}.textContent==='This run: DailyTotalBug; breakpoint at line 7.' && !document.querySelector('[data-pause-source="bug"]').hidden`, 'Editing the version selector does not change the active debugger run.');
  await fill('#debugger-pause-version','unknown');await click('#debugger-pause-form button');
  await check(`${field('feedback')}.classList.contains('bad') && ${field('total')}.textContent==='0' && ${field('location')}.textContent==='Paused before source line 8.'`, 'An invalid model selection preserves the current run.');
  await fill('#debugger-pause-version','fixed');await evaluate(`document.querySelector('#debugger-pause-form button').focus()`);
  await command('Input.dispatchKeyEvent',{type:'keyDown',key:'Enter',code:'Enter',windowsVirtualKeyCode:13,text:'\r',unmodifiedText:'\r'});await command('Input.dispatchKeyEvent',{type:'keyUp',key:'Enter',code:'Enter',windowsVirtualKeyCode:13});
  await check(`${field('snapshot')}.textContent==='This run: DailyTotalFixed; breakpoint at line 8.' && ${field('day')}.textContent==='1' && ${field('total')}.textContent==='0' && ${field('output')}.textContent==='' && ${field('feedback')}.textContent===''`, 'Keyboard restart applies the repaired version and clears the prior run.');
  await cont();await click('#debugger-pause-inspect');
  await evaluate(`document.querySelector('#debugger-pause-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('debugger-model-mobile.png');
  await evaluate(`document.querySelector('#debugger-pause-location').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('debugger-state-mobile.png');
  await go('debugger');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('debugger-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await go('debugger/debug-model');await evaluate(`document.querySelector('#debugger-pause-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('debugger-model-desktop.png');
  await go('debugger');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('debugger-desktop.png');
  await go('debugger/debug-build');await click('#debugger-hint');await click('#debugger-hint');await click('#debugger-hint');
  await check(`document.querySelector('#debugger-hint').disabled && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).debugger.assistance`, 'Debugger hints stop after three and record assistance for this lesson.');
  await go('debugger/debug-review');await click('#debugger-complete');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).debugger.completedAt===null`, 'Debugger completion requires its own three evidence checks.');
  await evaluate(`document.querySelectorAll('#debugger-complete-form input').forEach(e=>e.checked=true)`);await click('#debugger-complete');
  const completed=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).debugger.completedAt`);await click('#debugger-complete');
  await check(`!!${JSON.stringify(completed)} && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).debugger.completedAt===${JSON.stringify(completed)}`, 'Debugger completion persists without resetting its review schedule.');
  await fill('#debugger-review-answer','8, 12');await click('#debugger-review-form button');
  await check(`document.querySelector('#debugger-review-feedback').classList.contains('good') && [...document.querySelectorAll('#debugger-review-dates .status-pill')].every(e=>e.textContent==='Upcoming')`, 'An early debugger review accepts the trace without completing future reviews.');
  await evaluate('location.reload()');await wait(300);
  await check(`document.querySelector('#debugger-progress-summary').textContent.includes('Completed (self-reported)') && document.querySelector('#debugger-progress-summary').textContent.includes('Hints / reference used')`, 'Debugger completion and assistance survive reload.');
  const ten=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);ten.debugger.completedAt=base.toISOString();ten.debugger.reviewHistory=[];
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(ten))});location.reload()`);await wait(300);
  await fill('#debugger-review-answer','1,3');await click('#debugger-review-form button');
  await check(`document.querySelector('#debugger-review-dates .status-pill').textContent==='Needs another try'`, 'An incorrect overdue debugger review records a retry need.');
  await fill('#debugger-review-answer','8,12');await click('#debugger-review-form button');
  await check(`document.querySelector('#debugger-review-dates .status-pill').textContent==='Attempt recorded' && document.querySelectorAll('#debugger-review-dates .status-pill')[1].textContent==='Upcoming'`, 'A corrected debugger review updates only its due slot.');
  const after=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);delete after.debugger;
  assert.deepEqual(after,prior);checks.push('Debugger practice and reviews preserve all twelve earlier progress records.');
  await go('revision');const directory=path.join(qa,`thirteen-units-${Date.now()}`);mkdirSync(directory,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:directory});await click('#export-progress');
  const exported=path.join(directory,'java-marathon-progress.json');for(let i=0;i<100&&!existsSync(exported);i++)await wait(100);
  assert(existsSync(exported));const backup=JSON.parse(readFileSync(exported,'utf8'));assert(backup.debugger.completedAt&&backup.nestedLoops.completedAt);checks.push('The backup includes debugger progress and all earlier records.');
  const doc=await command('DOM.getDocument');const input=await command('DOM.querySelector',{nodeId:doc.root.nodeId,selector:'#import-progress'});
  const saved=await evaluate(`localStorage.getItem('java-marathon-progress-v1')`);
  const bad=path.join(qa,'bad-debugger-progress.json');writeFileSync(bad,JSON.stringify({...backup,debugger:{...backup.debugger,assistance:'yes'}}));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[bad]});await wait(120);
  await check(`document.querySelector('#import-feedback').textContent.includes('debugger progress is invalid') && document.querySelector('#import-preview').hidden && localStorage.getItem('java-marathon-progress-v1')===${JSON.stringify(saved)}`, 'Malformed debugger progress cannot overwrite saved work.');
  const legacy=path.join(qa,'twelve-unit-legacy.json');writeFileSync(legacy,JSON.stringify(prior));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[legacy]});await wait(120);await click('#confirm-import');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).debugger.completedAt===null && [...document.querySelectorAll('#debugger-complete-form input')].every(e=>!e.checked) && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).nestedLoops.completedAt!==null`, 'An older twelve-record backup preserves nested-loop progress and clears absent debugger progress.');
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[exported]});await wait(120);
  await check(`document.querySelector('#import-description').textContent.includes('all '+window.COURSE_DATA.units.filter(unit => unit.route && !['setup','output'].includes(unit.id)).length+' units') && document.querySelector('#import-description').textContent.includes('Debugger: completed')`, 'Import preview includes debugger progress before confirmation.');
  await click('#confirm-import');assert.deepEqual(await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`),backup);checks.push('The thirteen-record backup restores completion and review history exactly.');
  await click('#open-search');await fill('#lesson-search','Debugging loops with breakpoints');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);await click('#search-results a');
  await check(`location.hash==='#debugger' && !document.querySelector('#search-dialog').open`, 'Search opens the delivered debugger lesson.');
}
