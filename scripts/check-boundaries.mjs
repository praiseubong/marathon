// Unit 09 runs inside the full course browser suite.
import {existsSync, mkdirSync, writeFileSync, readFileSync} from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';

export async function checkBoundaries({command,evaluate,click,fill,go,check,screenshot,qa,wait,checks,base}) {
  const prior = await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);
  delete prior.boundaries;
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(prior))});location.reload()`);await wait(300);
  await go('decisions/decisions-review');await click('a[href="#boundaries"]');
  await check(`location.hash==='#boundaries' && document.title==='Boundaries & debugging | Java Marathon' && document.querySelectorAll('[data-boundaries-step]:not([hidden])').length===1`, 'Decisions links directly to the debugging lesson, opening one small step.');
  await check(`document.querySelector('#boundaries-progress-summary').textContent.includes('Not completed') && document.querySelector('#decisions-progress-summary').textContent.includes('Completed (self-reported)')`, 'An earlier six-lesson record preserves decisions and starts debugging incomplete.');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  const steps = await evaluate('window.BOUNDARIES_DATA.steps');
  for (const step of steps) {
    await go(`boundaries/${step.id}`);
    await check(`document.documentElement.scrollWidth<=window.innerWidth+1`, `Debugging step fits the mobile viewport: ${step.id}`);
    if (!step.question) continue;
    await click(`[data-boundaries-check="${step.id}"] button`);
    assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent.includes('Choose an answer first')`));
    for(let choice=0;choice<step.question.options.length;choice++) {
      await click(`input[name="${step.id}"][value="${choice}"]`);await click(`[data-boundaries-check="${step.id}"] button`);
      assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent===${JSON.stringify(step.question.feedback[choice])} && document.querySelector('#${step.id}-feedback').classList.contains('${choice===step.question.answer?'good':'bad'}')`), `${step.id}/${choice}`);
    }
    checks.push(`Every answer choice and the unanswered state work for ${step.id}.`);
  }
  await go('boundaries/boundaries-regression');
  await check(`document.querySelector('#boundaries-test-results').hidden && document.querySelectorAll('#boundaries-test-form input:checked').length===4`, 'The debugging model starts with four representative cases and no fabricated run.');
  await click('#boundaries-test-form button');
  await check(`document.querySelectorAll('#boundaries-test-rows tr').length===4 && document.querySelectorAll('#boundaries-test-rows tr[data-result="match"]').length===4 && document.querySelector('#boundaries-test-feedback').textContent.includes('check the exact boundaries')`, 'The faulty program passes all four representative cases without a claim of universal correctness.');
  await click('#boundaries-test-form input[value="10"]');
  await check(`document.querySelector('#boundaries-test-results').hidden && document.querySelector('#boundaries-test-rows').children.length===0`, 'Changing the selected tests clears and hides stale results.');
  await click('#boundaries-test-form button');
  await check(`document.querySelectorAll('#boundaries-test-rows tr[data-result="different"]').length===1 && document.querySelector('#boundaries-test-rows tr[data-case="10"]').textContent==='10Target metKeep readingDIFFERS' && document.querySelector('#boundaries-test-feedback').textContent.includes('1 mismatch in 5')`, 'Adding exactly 10 exposes the boundary fault.');
  await fill('#boundaries-test-version','repaired');await evaluate(`document.querySelector('#boundaries-test-version').dispatchEvent(new Event('change',{bubbles:true}))`);
  await check(`document.querySelector('#boundaries-test-results').hidden`, 'Changing the version clears the previous run.');
  await click('#boundaries-test-form button');
  await check(`document.querySelectorAll('#boundaries-test-rows tr[data-result="match"]').length===5 && document.querySelector('#boundaries-test-snapshot').textContent==='Repaired version; tested page counts: -1, 5, 10, 15, 25.'`, 'The repaired version passes the same five labelled cases.');
  const expectedCases=[[-1,'Enter zero or more pages'],[0,'Keep reading'],[5,'Keep reading'],[9,'Keep reading'],[10,'Target met'],[11,'Target met'],[15,'Target met'],[19,'Target met'],[20,'Stretch target met'],[21,'Stretch target met'],[25,'Stretch target met']];
  await evaluate(`document.querySelectorAll('#boundaries-test-form input').forEach(e=>e.checked=true)`);
  for(const version of ['original','repaired']) {
    await fill('#boundaries-test-version',version);await click('#boundaries-test-form button');
    const expectedRows=expectedCases.map(([count,expected])=>{const actual=version==='original'&&count===10?'Keep reading':expected;return [String(count),expected,actual,actual===expected?'MATCH':'DIFFERS'];});
    const actualRows=await evaluate(`[...document.querySelectorAll('#boundaries-test-rows tr')].map(row=>[...row.cells].map(cell=>cell.textContent))`);
    assert.deepEqual(actualRows,expectedRows);checks.push(`All eleven ${version} model rows agree with independently specified expectations and the tested Java version.`);
  }
  await evaluate(`document.querySelectorAll('#boundaries-test-form input').forEach(e=>e.checked=false)`);await click('#boundaries-test-form button');
  await check(`document.querySelector('#boundaries-test-results').hidden && document.querySelector('#boundaries-test-rows').children.length===0 && document.querySelector('#boundaries-test-feedback').classList.contains('bad')`, 'No selected cases produces guidance and clears stale results.');
  await click('#boundaries-test-form input[value="10"]');await evaluate(`document.querySelector('#boundaries-test-form button').focus()`);
  await command('Input.dispatchKeyEvent',{type:'keyDown',key:'Enter',code:'Enter',windowsVirtualKeyCode:13,text:'\r',unmodifiedText:'\r'});
  await command('Input.dispatchKeyEvent',{type:'keyUp',key:'Enter',code:'Enter',windowsVirtualKeyCode:13});await wait(120);
  await check(`!document.querySelector('#boundaries-test-results').hidden && document.querySelector('#boundaries-test-rows tr').textContent==='10Target metTarget metMATCH'`, 'Keyboard submission works and the model recovers from an empty selection.');
  await fill('#boundaries-test-version','original');await click('#boundaries-test-form button');
  await evaluate(`document.querySelector('#boundaries-test-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('boundaries-model-mobile.png');
  await check(`document.documentElement.scrollWidth<=window.innerWidth+1`, 'The populated debugging table stays within the mobile page.');
  await go('boundaries');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('boundaries-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await go('boundaries/boundaries-regression');await evaluate(`document.querySelector('#boundaries-test-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('boundaries-model-desktop.png');
  await go('boundaries');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('boundaries-desktop.png');
  await go('boundaries/boundaries-build');
  await click('#boundaries-hint');await click('#boundaries-hint');await click('#boundaries-hint');
  await check(`document.querySelector('#boundaries-hint').disabled && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).boundaries.assistance`, 'Debugging has three staged hints and records assistance independently.');
  await go('boundaries/boundaries-review');await click('#boundaries-complete');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).boundaries.completedAt===null`, 'Debugging completion requires its own evidence checklist.');
  await evaluate(`document.querySelectorAll('#boundaries-complete-form input').forEach(e=>e.checked=true)`);await click('#boundaries-complete');
  const completed=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).boundaries.completedAt`);await click('#boundaries-complete');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).boundaries.completedAt===${JSON.stringify(completed)}`, 'Repeating completion preserves the original debugging review schedule.');
  await fill('#boundaries-review-answer','false, true');await click('#boundaries-review-form button');
  await check(`document.querySelector('#boundaries-review-feedback').classList.contains('good') && [...document.querySelectorAll('#boundaries-review-dates .status-pill')].every(e=>e.textContent==='Upcoming')`, 'An early correct debugging review does not pre-complete future review dates.');
  await evaluate('location.reload()');await wait(300);
  await check(`document.querySelector('#boundaries-progress-summary').textContent.includes('Completed (self-reported)') && document.querySelector('#boundaries-progress-summary').textContent.includes('Hints / reference used')`, 'Debugging completion and assistance survive reload.');
  const seven=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);seven.boundaries.completedAt=base.toISOString();seven.boundaries.reviewHistory=[];
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(seven))});location.reload()`);await wait(300);
  await fill('#boundaries-review-answer','true,true');await click('#boundaries-review-form button');
  await check(`document.querySelector('#boundaries-review-dates .status-pill').textContent==='Needs another try'`, 'An incorrect overdue debugging review records a retry need.');
  await fill('#boundaries-review-answer','false,true');await click('#boundaries-review-form button');
  await check(`document.querySelector('#boundaries-review-dates .status-pill').textContent==='Attempt recorded' && document.querySelectorAll('#boundaries-review-dates .status-pill')[1].textContent==='Upcoming'`, 'A corrected debugging review updates only the due slot.');
  const after=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);delete after.boundaries;
  assert.deepEqual(after,prior);checks.push('Debugging practice, completion and reviews preserve all six earlier lesson records.');
  await go('revision');
  const directory=path.join(qa,`seven-lessons-${Date.now()}`);mkdirSync(directory,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:directory});await click('#export-progress');
  const exported=path.join(directory,'java-marathon-progress.json');for(let i=0;i<100&&!existsSync(exported);i++)await wait(100);
  assert(existsSync(exported));const backup=JSON.parse(readFileSync(exported,'utf8'));assert(backup.boundaries.completedAt && backup.decisions.completedAt);checks.push('The progress export includes debugging and all six earlier lessons.');
  const document=await command('DOM.getDocument');const input=await command('DOM.querySelector',{nodeId:document.root.nodeId,selector:'#import-progress'});
  const beforeBad=await evaluate(`localStorage.getItem('java-marathon-progress-v1')`);
  const badPath=path.join(qa,'bad-boundaries-progress.json');writeFileSync(badPath,JSON.stringify({...backup,boundaries:{...backup.boundaries,assistance:'yes'}}));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[badPath]});await wait(120);
  await check(`document.querySelector('#import-feedback').textContent.includes('boundaries progress is invalid') && document.querySelector('#import-preview').hidden && localStorage.getItem('java-marathon-progress-v1')===${JSON.stringify(beforeBad)}`, 'Malformed debugging progress cannot overwrite saved work.');
  const legacy=path.join(qa,'six-lesson-legacy.json');writeFileSync(legacy,JSON.stringify(prior));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[legacy]});await wait(120);await click('#confirm-import');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).boundaries.completedAt===null && [...document.querySelectorAll('#boundaries-complete-form input')].every(e=>!e.checked) && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).decisions.completedAt!==null`, 'An older six-lesson backup clears missing debugging completion and preserves decisions.');
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[exported]});await wait(120);
  await check(`document.querySelector('#import-description').textContent.includes('all '+window.COURSE_DATA.units.filter(unit => unit.route && !['setup','output'].includes(unit.id)).length+' units') && document.querySelector('#import-description').textContent.includes('Debugging: completed')`, 'Import preview accurately describes all delivered units before replacement.');
  await click('#confirm-import');
  assert.deepEqual(await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`),backup);checks.push('A seven-lesson backup restores all records, including debugging reviews.');
  await click('#open-search');await fill('#lesson-search','debugging');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);await click('#search-results a');
  await check(`location.hash==='#boundaries' && !document.querySelector('#search-dialog').open`, 'Search finds and opens the delivered debugging lesson.');
}
