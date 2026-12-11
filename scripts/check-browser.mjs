// Browser QA through Chromium's native DevTools protocol; no npm packages needed.
import {spawn} from 'node:child_process';
import {existsSync, mkdirSync, writeFileSync, readFileSync} from 'node:fs';
import path from 'node:path';
import {fileURLToPath, pathToFileURL} from 'node:url';
import assert from 'node:assert/strict';
import {checkDecisions} from './check-decisions.mjs';
import {checkBoundaries} from './check-boundaries.mjs';
import {checkCheckpoint} from './check-checkpoint.mjs';
import {checkLoops} from './check-loops.mjs';
import {checkFor} from './check-for.mjs';
import {checkInputLoops} from './check-input-loops.mjs';
import {checkNestedLoops} from './check-nested-loops.mjs';
import {checkDebugger} from './check-debugger.mjs';
import {checkMethods} from './check-methods.mjs';
import {checkConsole} from './check-console.mjs';
import {checkGit} from './check-git.mjs';
import {checkChoices} from './check-choices.mjs';
import {checkPrimitiveOutput} from './check-primitive-output.mjs';
import {checkAlgorithms} from './check-algorithms.mjs';
import {checkSharing} from './check-sharing.mjs';
import {checkGate} from './check-gate.mjs';
import {checkPilot} from './check-pilot.mjs';
import {checkFoundations} from './check-foundations.mjs';
import {checkMissions} from './check-missions.mjs';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const qa = path.join(root, 'tmp', 'qa');
mkdirSync(qa, {recursive: true});
if (!process.argv.slice(2).some(arg=>arg.startsWith('--'))) {
  const offlineGate=path.join(qa,'offline/assets/gate-lab.js');
  assert(existsSync(offlineGate) && readFileSync(offlineGate,'utf8')===readFileSync(path.join(root,'site/assets/gate-lab.js'),'utf8') && readFileSync(path.join(qa,'offline/index.html'),'utf8').includes('window.GATE_DATA'),
    'Run scripts/verify.py first to verify and extract the current offline pack before full browser QA.');
}
const paths = [process.env.CHROME_PATH, path.join(process.env.LOCALAPPDATA || '', 'ms-playwright/chromium-1248/chrome-win64/chrome.exe'), path.join(process.env.LOCALAPPDATA || '', 'ms-playwright/chromium-1243/chrome-win64/chrome.exe'), 'C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'];
const chrome = paths.find(p => p && existsSync(p));
assert(chrome, 'Set CHROME_PATH to a local Chromium executable.');
const port = 9237;
const browser = spawn(chrome, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${path.join(qa,'chromium-profile-'+process.pid)}`, '--no-first-run', '--no-default-browser-check', '--disable-background-networking', '--disable-extensions', '--disable-gpu', '--allow-file-access-from-files', 'about:blank'], {windowsHide: true, stdio: ['ignore','ignore','pipe']});
let stderr=''; browser.stderr.on('data', data => stderr+=data);
let socket, id=0; const pending=new Map(), errors=[], checks=[];
const wait = ms => new Promise(resolve => setTimeout(resolve,ms));
function rawCommand(method,params={}) { return new Promise((resolve,reject) => { const number=++id; const timeout=setTimeout(()=>{pending.delete(number);reject(Error(`Timeout: ${method}`));},15000);pending.set(number,{resolve,reject,timeout});socket.send(JSON.stringify({id:number,method,params})); }); }
// After a backup file is handed to the import box, wait until the page has read it (it clears the box when done).
async function command(method,params={}) {
  const result=await rawCommand(method,params);
  if(method==='DOM.setFileInputFiles')for(let i=0;i<50;i++){if(await evaluate(`document.querySelector('#import-progress')?.value===''`))break;await wait(100);}
  return result;
}
async function afterPageLoad(action) {
  let timer, listener;
  const loaded=new Promise((resolve,reject)=>{
    timer=setTimeout(()=>reject(Error('Timeout waiting for the new document to load.')),15000);
    listener=event=>{const message=JSON.parse(event.data);if(message.method==='Page.loadEventFired')resolve();};
    socket.addEventListener('message',listener);
  });
  try { const [result]=await Promise.all([action(),loaded]);return result; }
  finally {clearTimeout(timer);socket.removeEventListener('message',listener);}
}
async function evaluate(expression) {
  const run=()=>command('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});
  const result=expression.includes('location.reload()') ? await afterPageLoad(run) : await run();
  if(result.exceptionDetails)throw Error(result.exceptionDetails.text+' '+JSON.stringify(result.exceptionDetails.exception));
  return result.result.value;
}
async function click(selector) { assert(await evaluate(`!!document.querySelector(${JSON.stringify(selector)})`),`Missing ${selector}`);await evaluate(`document.querySelector(${JSON.stringify(selector)}).click()`);await wait(80); }
async function fill(selector,value) { await evaluate(`document.querySelector(${JSON.stringify(selector)}).value=${JSON.stringify(value)}`); }
async function go(hash) { await evaluate(`location.hash=${JSON.stringify(hash)}`);await wait(120); }
async function check(expression,message) { let passed=await evaluate(expression);for(let i=0;!passed&&i<30&&!expression.includes('location.reload()');i++){await wait(100);passed=await evaluate(expression);}if(!passed&&errors.length)console.log('Browser exceptions:',JSON.stringify(errors));assert(passed,message);checks.push(message);console.log('PASS:',message); }
async function screenshot(name) { const r=await command('Page.captureScreenshot',{format:'png',captureBeyondViewport:false});writeFileSync(path.join(qa,name),Buffer.from(r.data,'base64')); }
try {
  let targets;
  for(let i=0;i<80;i++){try{targets=await(await fetch(`http://127.0.0.1:${port}/json/list`)).json();if(targets.length)break;}catch{}await wait(100);}
  assert(targets?.length, 'Chromium did not start: '+stderr);
  socket=new WebSocket(targets.find(t=>t.type==='page').webSocketDebuggerUrl);
  await new Promise((resolve,reject)=>{socket.addEventListener('open',resolve,{once:true});socket.addEventListener('error',reject,{once:true});});
  socket.addEventListener('message', event=>{const m=JSON.parse(event.data);if(m.id){const p=pending.get(m.id);if(p){clearTimeout(p.timeout);pending.delete(m.id);m.error?p.reject(Error(m.error.message)):p.resolve(m.result);}}else if(m.method==='Runtime.exceptionThrown')errors.push(m.params.exceptionDetails);});
  await command('Page.enable');await command('Runtime.enable');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await afterPageLoad(()=>command('Page.navigate',{url:pathToFileURL(path.join(root,'site/index.html')).href}));
  await wait(600);
  await evaluate(`localStorage.removeItem('java-marathon-progress-v1');localStorage.setItem('java-marathon-open-all','1');location.reload()`);await wait(400);
  if (process.argv.includes('--arithmetic-screenshots')) {
    await go('arithmetic/arithmetic-remainder');
    await evaluate(`document.querySelector('#packing-form').closest('.score-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('arithmetic-model-desktop.png');
    await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
    await evaluate(`document.querySelector('#packing-form').closest('.score-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('arithmetic-model-mobile.png');
  } else if (process.argv.includes('--missions-only')) {
    await checkMissions({command,evaluate,click,fill,go,check,screenshot,qa,wait,afterPageLoad});
    assert.equal(errors.length,0,'No uncaught browser errors: '+JSON.stringify(errors));
    writeFileSync(path.join(qa,'browser-missions-results.json'),JSON.stringify({passed:checks.length,checks,errors},null,2));
    console.log(`\n${checks.length} mission and theme browser checks passed.`);
  } else if (process.argv.includes('--foundations-only')) {
    await checkFoundations({command,evaluate,click,fill,go,check,screenshot,qa,wait});
    assert.equal(errors.length,0,'No uncaught browser errors: '+JSON.stringify(errors));
    writeFileSync(path.join(qa,'browser-foundations-results.json'),JSON.stringify({passed:checks.length,checks,errors},null,2));
    console.log(`\n${checks.length} focused Units 01-02 and drill-room browser checks passed.`);
  } else if (process.argv.includes('--pilot-only')) {
    await checkPilot({command,evaluate,click,fill,go,check,screenshot,qa,wait});
    assert.equal(errors.length,0,'No uncaught browser errors: '+JSON.stringify(errors));
    writeFileSync(path.join(qa,'browser-pilot-results.json'),JSON.stringify({passed:checks.length,checks,errors},null,2));
    console.log(`\n${checks.length} focused readiness/pilot browser checks passed.`);
  } else if (process.argv.includes('--gate-only')) {
    await checkGate({command,evaluate,click,fill,go,check,screenshot,qa,wait});
    assert.equal(errors.length,0,'No uncaught browser errors: '+JSON.stringify(errors));
    writeFileSync(path.join(qa,'browser-gate-results.json'),JSON.stringify({passed:checks.length,checks,errors},null,2));
    console.log(`\n${checks.length} focused Unit 23 browser checks passed.`);
  } else if (process.argv.includes('--sharing-only')) {
    await checkSharing({command,evaluate,click,fill,go,check,screenshot,qa,wait});
    assert.equal(errors.length,0,'No uncaught browser errors: '+JSON.stringify(errors));
    writeFileSync(path.join(qa,'browser-sharing-results.json'),JSON.stringify({passed:checks.length,checks,errors},null,2));
    console.log(`\n${checks.length} focused Unit 22 browser checks passed.`);
  } else if (process.argv.includes('--algorithms-only')) {
    await checkAlgorithms({command,evaluate,click,fill,go,check,screenshot,qa,wait});
    await go('algorithm-practice/algorithm-exit');
    await check(`document.querySelector('#algorithm-exit').textContent.split('public class BreakTargets').length===2`,'The final switch/label source appears exactly once.');
    assert.equal(errors.length,0,'No uncaught browser errors: '+JSON.stringify(errors));
    writeFileSync(path.join(qa,'browser-algorithm-results.json'),JSON.stringify({passed:checks.length,checks,errors},null,2));
    console.log(`\n${checks.length} focused Unit 21 browser checks passed.`);
  } else if (process.argv.includes('--primitive-output-only')) {
    await checkPrimitiveOutput({command,evaluate,click,fill,go,check,screenshot,qa,wait});
    await go('primitive-output/primitive-input');
    await check(`document.querySelector('#primitive-input').textContent.split('public class TokenLineFixed').length===2`,'The final rendered input repair appears exactly once.');
    assert.equal(errors.length,0,'No uncaught browser errors: '+JSON.stringify(errors));
    writeFileSync(path.join(qa,'browser-primitive-results.json'),JSON.stringify({passed:checks.length,checks,errors},null,2));
    console.log(`\n${checks.length} focused Unit 20 browser checks passed.`);
  } else {
  await check(`document.title==='Overview | Java Marathon' && document.querySelectorAll('[data-view]:not([hidden])').length===1`,'Overview opens with exactly one active view.');
  await screenshot('desktop-home.png');
  await click('#open-search');await fill('#lesson-search','variables');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);
  await check(`document.querySelectorAll('#search-results a').length===1`,'Search finds the delivered variables lesson.');
  await click('#search-results a');
  await check(`location.hash==='#lesson' && !document.querySelector('#search-dialog').open`,'Search result navigates and closes its dialog.');
  await check(`document.querySelectorAll('[data-foundation-step]:not([hidden])').length===1 && !document.querySelector('#why').hidden && !document.querySelector('#multi-variable-lesson').open`,'The lesson starts with one small purpose-first step, with later material collapsed.');
  await click('input[name="foundation-why"][value="1"]');await click('[data-foundation-check="why"] button');
  await check(`document.querySelector('#foundation-feedback-why').classList.contains('bad')`,'An incorrect purpose answer receives specific feedback.');
  await click('input[name="foundation-why"][value="0"]');await click('[data-foundation-check="why"] button');
  await check(`document.querySelector('#foundation-feedback-why').classList.contains('good')`,'The first checkpoint recognises the need to remember points.');
  const foundationSteps=await evaluate('window.LESSON_DATA.foundation.steps.filter(s=>s.question)');
  for (const step of foundationSteps) {
    await go(`lesson/${step.id}`);
    await evaluate(`document.querySelectorAll('input[name="foundation-${step.id}"]').forEach(input=>input.checked=false)`);
    await click(`[data-foundation-check="${step.id}"] button`);
    assert(await evaluate(`document.querySelector('#foundation-feedback-${step.id}').textContent.includes('Choose an answer first')`),`Unanswered checkpoint: ${step.id}`);
    for (let choice=0;choice<step.question.options.length;choice++) {
      await click(`input[name="foundation-${step.id}"][value="${choice}"]`);
      await click(`[data-foundation-check="${step.id}"] button`);
      assert(await evaluate(`document.querySelector('#foundation-feedback-${step.id}').textContent===${JSON.stringify(step.question.feedback[choice])} && document.querySelector('#foundation-feedback-${step.id}').classList.contains('${choice===step.question.answer?'good':'bad'}')`),`Feedback mismatch: ${step.id}, answer ${choice}`);
    }
    checks.push(`Every answer and the unanswered state work for the ${step.id} checkpoint.`);
  }
  await go('lesson/why');
  await click('[data-foundation-link="create"]');
  await check(`!document.querySelector('#create').hidden && document.querySelector('#why').hidden && document.querySelector('#create .teaching-table').textContent.includes('int')`,'Moving to the next step shows the syntax breakdown without the previous step.');
  await go('lesson/read-value');await click('input[name="foundation-read-value"][value="0"]');await click('[data-foundation-check="read-value"] button');
  await check(`document.querySelector('#foundation-feedback-read-value').textContent.includes('quotation marks')`,'The reading checkpoint distinguishes a name from its printed value.');
  await go('lesson/increase');await click('#score-add');await click('#score-add');
  await check(`document.querySelector('#score-value').textContent==='2' && document.querySelector('#score-explanation').textContent.includes('1 + 1 = 2')`,'The score model explains reading, calculating and storing each new value.');
  await screenshot('beginner-score-desktop.png');
  await click('#score-reset');await check(`document.querySelector('#score-value').textContent==='0'`,'The score model can be restarted.');
  await evaluate(`for(let i=0;i<25;i++)document.querySelector('#score-add').click()`);
  await check(`document.querySelector('#score-value').textContent==='20' && document.querySelector('#score-add').disabled`,'The score model stops at its stated limit without increasing further.');
  await click('#score-reset');await check(`document.querySelector('#score-value').textContent==='0' && !document.querySelector('#score-add').disabled`,'Reset restores the score model after its limit.');
  await go('lesson/first-build');
  await check(`!document.querySelector('#first-build').hidden && document.querySelector('#first-build').textContent.includes('QuizPractice.java')`,'The final small step includes a real Java starter and changed requirement.');
  await go('lesson/example');
  await check(`document.querySelector('#multi-variable-lesson').open`,'A later-section link opens the multi-variable material.');
  await fill('#prediction','7');await click('#prediction-form button');
  await check(`document.querySelector('#prediction-feedback').classList.contains('bad')`,'Incorrect prediction gets explanatory feedback.');
  await fill('#prediction','5');await click('#prediction-form button');
  await check(`document.querySelector('#prediction-feedback').classList.contains('good')`,'Correct prediction is recognised.');
  for(let i=0;i<5;i++)await click('#trace-next');
  await check(`document.querySelector('[data-variable="availableBooks"]').textContent==='10' && document.querySelector('[data-variable="remainingBooks"]').textContent==='5' && document.querySelector('#trace-output').textContent==='5'`,'Trace ends with updated input and unchanged stored result.');
  await check(`document.querySelector('#trace-next').disabled`,'Trace stops at the last statement.');
  await click('#trace-back');await check(`document.querySelector('#trace-output').textContent==='—'`,'Back removes output before the print statement.');
  await click('#trace-reset');await check(`document.querySelector('[data-variable="remainingBooks"]').textContent==='—'`,'Reset clears all declared values.');
  await fill('#guided-answer','8');await click('#guided-form button');
  await check(`document.querySelector('#guided-feedback').textContent.includes('both variable names')`,'Guided task diagnoses a hard-coded answer.');
  await fill('#guided-answer','totalPages - pagesRead');await click('#guided-form button');
  await check(`document.querySelector('#guided-feedback').classList.contains('good')`,'Guided expression passes with normal whitespace.');
  await click('[data-hint="guided"]');await check(`document.querySelector('#guided-hint').textContent.startsWith('Hint 1:')`,'Progressive hints start with the first hint.');
  await go('practice');await click('#quiz-form button');
  await check(`document.querySelector('#quiz-result').textContent.includes('all three')`,'Incomplete quiz does not save a result.');
  await click('input[name="declaration"][value="0"]');await click('input[name="copy"][value="1"]');await click('input[name="initialise"][value="2"]');await click('#quiz-form button');
  await check(`document.querySelector('#quiz-result').textContent.includes('3 of 3')`,'Correct quiz answers receive individual explanations and a result.');
  await go('lesson/explain');
  await click('#complete-button');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).completedAt===null`,'An incomplete checklist cannot mark the lesson complete.');
  await evaluate(`document.querySelectorAll('#complete-form input').forEach(e=>e.checked=true)`);await click('#complete-button');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).completedAt!==null`,'Completion is saved after the self-report checklist.');
  const completedAt=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).completedAt`);
  await click('#complete-button');await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).completedAt===${JSON.stringify(completedAt)}`,'Repeating completion does not reset review dates.');
  await go('revision');await check(`document.querySelectorAll('.review-item').length===3`,'Three calendar-based reviews are scheduled.');
  await fill('#review-answer','6, 4');await click('#review-form button');
  await check(`[...document.querySelectorAll('.review-item .status-pill')].every(e=>e.textContent==='Upcoming')`,'An early review attempt does not complete a future review.');
  await evaluate('location.reload()');await wait(300);
  await check(`document.querySelector('#progress-summary').textContent.includes('1 of 1') && document.querySelector('#progress-summary').textContent.includes('3 / 3')`,'Completion and quiz progress survive reload.');
  const downloadDirectory=path.join(qa,`downloads-${Date.now()}`);
  mkdirSync(downloadDirectory,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:downloadDirectory});
  await click('#export-progress');
  const exportPath=path.join(downloadDirectory,'java-marathon-progress.json');
  for(let i=0;i<100 && !existsSync(exportPath);i++)await wait(100);
  assert(existsSync(exportPath),'Progress export downloads a file.');JSON.parse(readFileSync(exportPath,'utf8'));checks.push('Progress export downloads valid JSON.');
  const rootNode=await command('DOM.getDocument');
  const inputNode=await command('DOM.querySelector',{nodeId:rootNode.root.nodeId,selector:'#import-progress'});
  const invalidPath=path.join(qa,'invalid-progress.json');writeFileSync(invalidPath,'{"version":99}');
  await command('DOM.setFileInputFiles',{nodeId:inputNode.nodeId,files:[invalidPath]});await wait(120);
  await check(`document.querySelector('#import-feedback').classList.contains('bad') && document.querySelector('#import-preview').hidden`,'Invalid progress import is rejected without replacement.');
  await command('DOM.setFileInputFiles',{nodeId:inputNode.nodeId,files:[exportPath]});await wait(120);
  await check(`!document.querySelector('#import-preview').hidden`,'Valid backup requires an explicit replacement confirmation.');
  const beforeCancel=await evaluate(`localStorage.getItem('java-marathon-progress-v1')`);
  await click('#cancel-import');await click('#confirm-import');
  await check(`document.querySelector('#import-preview').hidden && localStorage.getItem('java-marathon-progress-v1')===${JSON.stringify(beforeCancel)}`,'Cancelling a backup import preserves progress and clears the pending replacement.');
  await command('DOM.setFileInputFiles',{nodeId:inputNode.nodeId,files:[exportPath]});await wait(120);
  await click('#confirm-import');await check(`document.querySelector('#import-feedback').textContent.includes('imported')`,'Confirmed import restores valid progress.');
  const exported=JSON.parse(readFileSync(exportPath,'utf8'));
  const invalidBackups=[
    ['malformed-json','{broken','not valid JSON'],
    ['oversized',' '.repeat(2000001),'too large'],
    ['bad-date',JSON.stringify({...exported,completedAt:'tomorrow'}),'completion date'],
    ['bad-checklist',JSON.stringify({...exported,checks:[true]}),'checklist'],
    ['bad-progress',JSON.stringify({...exported,guidedCorrect:'yes'}),'progress fields'],
    ['bad-quiz',JSON.stringify({...exported,quiz:4}),'quiz result'],
    ['bad-review',JSON.stringify({...exported,reviewHistory:[{at:'yesterday',correct:true}]}),'review history'],
    ['inconsistent-completion',JSON.stringify({...exported,checks:[true,false,true]}),'all three checklist']
  ];
  const beforeInvalid=await evaluate(`localStorage.getItem('java-marathon-progress-v1')`);
  for(const [name,contents,message] of invalidBackups) {
    const candidate=path.join(qa,`${name}.json`);writeFileSync(candidate,contents);
    await command('DOM.setFileInputFiles',{nodeId:inputNode.nodeId,files:[candidate]});
    // Wait for this file's message (up to 3 s) instead of a fixed delay, so a busy machine does not read the previous file's message.
    for(let tries=0;tries<30&&!(await evaluate(`document.querySelector('#import-feedback').textContent.includes(${JSON.stringify(message)})`));tries++)await wait(100);
    await check(`document.querySelector('#import-feedback').textContent.includes(${JSON.stringify(message)}) && document.querySelector('#import-preview').hidden && localStorage.getItem('java-marathon-progress-v1')===${JSON.stringify(beforeInvalid)}`,`The ${name} backup is rejected without changing saved progress.`);
  }
  // A corrected attempt must repair the same overdue review.
  const overdue=JSON.parse(readFileSync(exportPath,'utf8'));const base=new Date();base.setDate(base.getDate()-2);overdue.completedAt=base.toISOString();overdue.reviewHistory=[{at:new Date().toISOString(),correct:false},{at:new Date(Date.now()+1).toISOString(),correct:true}];
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(overdue))});location.reload()`);await wait(250);
  await check(`document.querySelector('.review-item .status-pill').textContent==='Attempt recorded' && document.querySelectorAll('.review-item .status-pill')[1].textContent==='Upcoming'`,'A successful retry repairs an overdue review without completing the next one.');
  await go('lesson/example');await screenshot('desktop-lesson.png');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  await go('home');await screenshot('mobile-home.png');
  for(const route of ['home','curriculum','lesson','arithmetic','types','input','setup','practice','revision','downloads','teacher']) {
    await go(route);await check(`document.documentElement.scrollWidth <= window.innerWidth + 1`,`No page-level horizontal overflow on mobile: ${route}`);
  }
  await go('lesson/example');await screenshot('mobile-lesson.png');
  await go('lesson/why');await screenshot('beginner-why-mobile.png');
  await check(`document.documentElement.scrollWidth <= window.innerWidth + 1`,'Purpose-first explanation and table fit the mobile viewport.');
  await go('lesson/increase');await screenshot('beginner-score-mobile.png');
  await check(`document.documentElement.scrollWidth <= window.innerWidth + 1`,'The score model and checkpoint fit the mobile viewport.');
  await click('.menu-button');await check(`document.querySelector('.menu-button').getAttribute('aria-expanded')==='true'`,'Mobile navigation opens accessibly.');await click('[data-nav="downloads"]');
  await check(`!document.querySelector('#sidebar').classList.contains('open')`,'Mobile navigation closes after choosing a destination.');
  // Exercise Unit 4 and preserve the older variables-only backup format.
  const legacy={...overdue};delete legacy.arithmetic;
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(legacy))});location.reload()`);await wait(300);
  await go('arithmetic');
  await check(`document.title==='Arithmetic & integer division | Java Marathon' && document.querySelectorAll('[data-arithmetic-step]:not([hidden])').length===1 && !document.querySelector('#arithmetic-purpose').hidden`,'Arithmetic opens on a single small step.');
  await check(`document.querySelector('#progress-summary').textContent.includes('1 of 1') && document.querySelector('#arithmetic-progress-summary').textContent.includes('Not completed')`,'An older variables-only backup preserves variables and starts arithmetic as incomplete.');
  const arithmeticSteps=await evaluate('window.ARITHMETIC_DATA.steps');
  for (const step of arithmeticSteps) {
    await go(`arithmetic/${step.id}`);
    await check(`document.documentElement.scrollWidth <= window.innerWidth + 1`,`Arithmetic step fits the mobile viewport: ${step.id}`);
    if(!step.question)continue;
    await click(`[data-arithmetic-check="${step.id}"] button`);
    assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent.includes('Choose an answer first')`),`Unanswered arithmetic checkpoint: ${step.id}`);
    for(let choice=0;choice<step.question.options.length;choice++) {
      await click(`input[name="${step.id}"][value="${choice}"]`);await click(`[data-arithmetic-check="${step.id}"] button`);
      assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent===${JSON.stringify(step.question.feedback[choice])} && document.querySelector('#${step.id}-feedback').classList.contains('${choice===step.question.answer?'good':'bad'}')`),`Arithmetic feedback mismatch: ${step.id}, ${choice}`);
    }
    checks.push(`All answer choices and the unanswered state work for ${step.id}.`);
  }
  await go('arithmetic/arithmetic-remainder');
  for(const [items,size,full,left] of [[17,5,3,2],[20,5,4,0],[3,5,0,3],[0,5,0,0],[60,1,60,0],[29,4,7,1]]) {
    await fill('#packing-items',String(items));await fill('#packing-size',String(size));await click('#packing-form button');
    await check(`document.querySelector('#packing-full').textContent==='${full}' && document.querySelector('#packing-left').textContent==='${left}' && !document.querySelector('#packing-results').hidden`,`Packing model: ${items} items in groups of ${size} gives ${full} full groups and ${left} left.`);
  }
  for(const [items,size] of [['17','0'],['-1','5'],['2.5','5'],['','5'],['61','5'],['17','11'],['17','1.5']]) {
    await fill('#packing-items',items);await fill('#packing-size',size);await click('#packing-form button');
    assert(await evaluate(`document.querySelector('#packing-results').hidden && document.querySelector('#packing-feedback').classList.contains('bad')`),`Packing input should be rejected: ${items}/${size}`);
  }
  checks.push('Packing model rejects zero divisors, negative/fractional/blank inputs and out-of-range counts without showing stale answers.');
  await fill('#packing-items','17');await fill('#packing-size','5');await click('#packing-form button');await screenshot('arithmetic-mobile.png');
  await evaluate(`document.querySelector('#packing-form').closest('.score-lab').scrollIntoView({block:'start'})`);await screenshot('arithmetic-model-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});await evaluate(`document.querySelector('#packing-form').closest('.score-lab').scrollIntoView({block:'start'})`);await screenshot('arithmetic-model-desktop.png');
  await go('arithmetic/arithmetic-build');await click('#arithmetic-hint');await click('#arithmetic-hint');await click('#arithmetic-hint');
  await check(`document.querySelector('#arithmetic-hint').disabled && document.querySelector('#arithmetic-hint-text').textContent.startsWith('Hint 3:') && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).arithmetic.assistance`,'Arithmetic hints stop after the final hint and record assistance.');
  await go('arithmetic/arithmetic-review');await click('#arithmetic-complete');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).arithmetic.completedAt===null`,'Arithmetic cannot be completed with an unchecked checklist.');
  await evaluate(`document.querySelectorAll('#arithmetic-complete-form input').forEach(input=>input.checked=true)`);await click('#arithmetic-complete');
  const arithmeticCompleted=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).arithmetic.completedAt`);
  await click('#arithmetic-complete');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).arithmetic.completedAt===${JSON.stringify(arithmeticCompleted)} && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).completedAt===${JSON.stringify(legacy.completedAt)} && document.querySelectorAll('#arithmetic-review-dates .review-item').length===3`,'Arithmetic completion schedules its own reviews and preserves the variables completion date.');
  await fill('#arithmetic-review-answer','6, 2');await click('#arithmetic-review-form button');
  await check(`[...document.querySelectorAll('#arithmetic-review-dates .status-pill')].every(e=>e.textContent==='Upcoming') && document.querySelector('#arithmetic-review-feedback').classList.contains('good')`,'An early arithmetic review does not complete a future review date.');
  await evaluate('location.reload()');await wait(300);
  await check(`document.querySelector('#arithmetic-progress-summary').textContent.includes('Completed (self-reported)') && document.querySelector('#arithmetic-progress-summary').textContent.includes('Hints / reference used')`,'Arithmetic completion and assistance survive reload.');
  const allProgress=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);
  allProgress.arithmetic.completedAt=base.toISOString();allProgress.arithmetic.reviewHistory=[];
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(allProgress))});location.reload()`);await wait(300);
  await fill('#arithmetic-review-answer','2,6');await click('#arithmetic-review-form button');
  await check(`document.querySelector('#arithmetic-review-dates .status-pill').textContent==='Needs another try'`,'An incorrect overdue arithmetic review records a retry need.');
  await fill('#arithmetic-review-answer','6,2');await click('#arithmetic-review-form button');
  await check(`document.querySelector('#arithmetic-review-dates .status-pill').textContent==='Attempt recorded' && document.querySelectorAll('#arithmetic-review-dates .status-pill')[1].textContent==='Upcoming' && JSON.stringify(JSON.parse(localStorage.getItem('java-marathon-progress-v1')).reviewHistory)===${JSON.stringify(JSON.stringify(legacy.reviewHistory))}`,'A corrected arithmetic review repairs its own slot without changing variables reviews.');
  await go('revision');
  const bothDirectory=path.join(qa,`both-lessons-${Date.now()}`);mkdirSync(bothDirectory,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:bothDirectory});await click('#export-progress');
  const bothPath=path.join(bothDirectory,'java-marathon-progress.json');for(let i=0;i<100&&!existsSync(bothPath);i++)await wait(100);
  assert(existsSync(bothPath) && JSON.parse(readFileSync(bothPath,'utf8')).arithmetic.completedAt && JSON.parse(readFileSync(bothPath,'utf8')).completedAt,'Both lessons exported.');checks.push('Progress export contains both lessons and their separate review histories.');
  const freshRoot=await command('DOM.getDocument');const freshInput=await command('DOM.querySelector',{nodeId:freshRoot.root.nodeId,selector:'#import-progress'});
  const badArithmetic=path.join(qa,'bad-arithmetic-progress.json');writeFileSync(badArithmetic,JSON.stringify({...allProgress,arithmetic:{...allProgress.arithmetic,assistance:'yes'}}));
  await command('DOM.setFileInputFiles',{nodeId:freshInput.nodeId,files:[badArithmetic]});await wait(120);
  await check(`document.querySelector('#import-feedback').textContent.includes('arithmetic progress is invalid') && document.querySelector('#import-preview').hidden`,'Invalid arithmetic data cannot be imported.');
  const legacyPath=path.join(qa,'legacy-progress.json');writeFileSync(legacyPath,JSON.stringify(legacy));
  await command('DOM.setFileInputFiles',{nodeId:freshInput.nodeId,files:[legacyPath]});for(let i=0;i<50&&await evaluate(`document.querySelector('#import-preview').hidden`);i++)await wait(100);await click('#confirm-import');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).arithmetic.completedAt===null && [...document.querySelectorAll('#arithmetic-complete-form input')].every(input=>!input.checked)`,'Importing an old backup clears arithmetic completion and its checklist without losing variables.');
  await command('DOM.setFileInputFiles',{nodeId:freshInput.nodeId,files:[bothPath]});for(let i=0;i<50&&await evaluate(`document.querySelector('#import-preview').hidden`);i++)await wait(100);await click('#confirm-import');
  await check(`document.querySelector('#arithmetic-progress-summary').textContent.includes('Completed (self-reported)') && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).arithmetic.reviewHistory.length===2`,'A two-lesson backup restores arithmetic completion and review attempts.');
  // Unit 5: content, conversion order and three-lesson progress compatibility.
  const twoLessonSnapshot=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);delete twoLessonSnapshot.types;
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(twoLessonSnapshot))});location.reload()`);await wait(300);
  await go('arithmetic/arithmetic-review');await click('a[href="#types"]');
  await check(`location.hash==='#types' && document.title==='Types, names & conversions | Java Marathon' && document.querySelectorAll('[data-types-step]:not([hidden])').length===1`,'Arithmetic links directly to the types lesson, which opens on one small step.');
  await check(`document.querySelector('#types-progress-summary').textContent.includes('Not completed') && document.querySelector('#arithmetic-progress-summary').textContent.includes('Completed (self-reported)')`,'A two-lesson backup preserves earlier progress and starts types as incomplete.');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  const typesSteps=await evaluate('window.TYPES_DATA.steps');
  for(const step of typesSteps) {
    await go(`types/${step.id}`);
    await check(`document.documentElement.scrollWidth <= window.innerWidth + 1`,`Types step fits the mobile viewport: ${step.id}`);
    if(!step.question)continue;
    await click(`[data-types-check="${step.id}"] button`);
    assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent.includes('Choose an answer first')`),`Unanswered types checkpoint: ${step.id}`);
    for(let choice=0;choice<step.question.options.length;choice++) {
      await click(`input[name="${step.id}"][value="${choice}"]`);await click(`[data-types-check="${step.id}"] button`);
      assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent===${JSON.stringify(step.question.feedback[choice])} && document.querySelector('#${step.id}-feedback').classList.contains('${choice===step.question.answer?'good':'bad'}')`),`Types feedback mismatch: ${step.id}/${choice}`);
    }
    checks.push(`Every choice and unanswered state works for ${step.id}.`);
  }
  await go('types/types-division');
  for(const [points,sessions,late,early] of [[7,2,'3.0','3.5'],[9,2,'4.0','4.5'],[8,2,'4.0','4.0'],[0,2,'0.0','0.0'],[11,4,'2.0','2.75'],[100,10,'10.0','10.0']]) {
    await fill('#types-total',String(points));await fill('#types-sessions',String(sessions));await click('#types-lab-form button');
    await check(`document.querySelector('#types-integer-result').textContent==='${late}' && document.querySelector('#types-late-result').textContent==='${late}' && document.querySelector('#types-early-result').textContent==='${early}' && !document.querySelector('#types-lab-results').hidden`,`Conversion model ${points}/${sessions}: late ${late}, early ${early}.`);
  }
  for(const [points,sessions] of [['7','0'],['-1','2'],['7.5','2'],['','2'],['101','2'],['7','11'],['7','1.5']]) {
    await fill('#types-total',points);await fill('#types-sessions',sessions);await click('#types-lab-form button');
    assert(await evaluate(`document.querySelector('#types-lab-results').hidden && document.querySelector('#types-lab-feedback').classList.contains('bad')`),`Invalid conversion input ${points}/${sessions}`);
  }
  checks.push('Conversion model rejects zero sessions, blanks, fractions, negative counts and out-of-range values without stale results.');
  await fill('#types-total','7');await fill('#types-sessions','2');await click('#types-lab-form button');
  await evaluate(`document.querySelector('#types-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('types-model-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});await evaluate(`document.querySelector('#types-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('types-model-desktop.png');
  await go('types');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('types-desktop.png');
  await go('types/types-build');await click('#types-hint');await click('#types-hint');await click('#types-hint');
  await check(`document.querySelector('#types-hint').disabled && document.querySelector('#types-hint-text').textContent.startsWith('Hint 3:') && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).types.assistance`,'Types hints stop after three and record assistance for the correct lesson.');
  await go('types/types-review');await click('#types-complete');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).types.completedAt===null`,'Types completion requires its own checklist.');
  await evaluate(`document.querySelectorAll('#types-complete-form input').forEach(input=>input.checked=true)`);await click('#types-complete');
  const typesCompletion=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).types.completedAt`);
  await click('#types-complete');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).types.completedAt===${JSON.stringify(typesCompletion)} && JSON.stringify(JSON.parse(localStorage.getItem('java-marathon-progress-v1')).arithmetic)===${JSON.stringify(JSON.stringify(twoLessonSnapshot.arithmetic))} && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).completedAt===${JSON.stringify(twoLessonSnapshot.completedAt)}`,'Types completion is stable and leaves the earlier lessons unchanged.');
  await fill('#types-review-answer','4.0, 4.5');await click('#types-review-form button');
  await check(`document.querySelector('#types-review-feedback').classList.contains('good') && [...document.querySelectorAll('#types-review-dates .status-pill')].length===3 && [...document.querySelectorAll('#types-review-dates .status-pill')].every(e=>e.textContent==='Upcoming')`,'An early types review recognises the answer without completing future dates.');
  await evaluate('location.reload()');await wait(300);
  await check(`document.querySelector('#types-progress-summary').textContent.includes('Completed (self-reported)') && document.querySelector('#types-progress-summary').textContent.includes('Hints / reference used')`,'Types completion and assistance survive reload.');
  const threeProgress=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);threeProgress.types.completedAt=base.toISOString();threeProgress.types.reviewHistory=[];
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(threeProgress))});location.reload()`);await wait(300);
  await fill('#types-review-answer','4.5,4.5');await click('#types-review-form button');
  await check(`document.querySelector('#types-review-dates .status-pill').textContent==='Needs another try'`,'Incorrect overdue types review records the need to retry.');
  await fill('#types-review-answer','4.0,4.5');await click('#types-review-form button');
  await check(`document.querySelector('#types-review-dates .status-pill').textContent==='Attempt recorded' && document.querySelectorAll('#types-review-dates .status-pill')[1].textContent==='Upcoming' && JSON.stringify(JSON.parse(localStorage.getItem('java-marathon-progress-v1')).arithmetic)===${JSON.stringify(JSON.stringify(twoLessonSnapshot.arithmetic))}`,'A corrected types review repairs its own slot without changing arithmetic progress.');
  await go('revision');
  const threeDirectory=path.join(qa,`three-lessons-${Date.now()}`);mkdirSync(threeDirectory,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:threeDirectory});await click('#export-progress');
  const threePath=path.join(threeDirectory,'java-marathon-progress.json');for(let i=0;i<100&&!existsSync(threePath);i++)await wait(100);
  assert(existsSync(threePath) && JSON.parse(readFileSync(threePath,'utf8')).types.completedAt && JSON.parse(readFileSync(threePath,'utf8')).arithmetic.completedAt,'Three lessons exported.');checks.push('The backup exports completion and separate histories for all three lessons.');
  const typesRoot=await command('DOM.getDocument');const typesInput=await command('DOM.querySelector',{nodeId:typesRoot.root.nodeId,selector:'#import-progress'});
  const beforeBadTypes=await evaluate(`localStorage.getItem('java-marathon-progress-v1')`);
  const badTypesPath=path.join(qa,'bad-types-progress.json');writeFileSync(badTypesPath,JSON.stringify({...threeProgress,types:{...threeProgress.types,assistance:'yes'}}));
  await command('DOM.setFileInputFiles',{nodeId:typesInput.nodeId,files:[badTypesPath]});await wait(120);
  await check(`document.querySelector('#import-feedback').textContent.includes('types progress is invalid') && document.querySelector('#import-preview').hidden && localStorage.getItem('java-marathon-progress-v1')===${JSON.stringify(beforeBadTypes)}`,'Invalid types progress is rejected without changing any lesson.');
  const twoPath=path.join(qa,'two-lesson-legacy.json');writeFileSync(twoPath,JSON.stringify(twoLessonSnapshot));
  await command('DOM.setFileInputFiles',{nodeId:typesInput.nodeId,files:[twoPath]});for(let i=0;i<50&&await evaluate(`document.querySelector('#import-preview').hidden`);i++)await wait(100);await click('#confirm-import');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).types.completedAt===null && [...document.querySelectorAll('#types-complete-form input')].every(input=>!input.checked) && JSON.stringify(JSON.parse(localStorage.getItem('java-marathon-progress-v1')).arithmetic)===${JSON.stringify(JSON.stringify(twoLessonSnapshot.arithmetic))}`,'Importing a two-lesson backup clears only the missing types lesson and restores earlier progress.');
  await command('DOM.setFileInputFiles',{nodeId:typesInput.nodeId,files:[threePath]});for(let i=0;i<50&&await evaluate(`document.querySelector('#import-preview').hidden`);i++)await wait(100);await click('#confirm-import');
  await check(`document.querySelector('#types-progress-summary').textContent.includes('Completed (self-reported)') && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).types.reviewHistory.length===2`,'A three-lesson backup restores types completion and its review history.');
  await click('#open-search');await fill('#lesson-search','types');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);await click('#search-results a');
  await check(`location.hash==='#types' && !document.querySelector('#search-dialog').open`,'Search finds and opens the delivered types lesson.');
  // Unit 6: waiting, complete lines and a fourth independent progress record.
  const beforeInput=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);delete beforeInput.input;
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(beforeInput))});location.reload()`);await wait(300);
  await go('types/types-review');await click('a[href="#input"]');
  await check(`location.hash==='#input' && document.title==='Keyboard input | Java Marathon' && document.querySelectorAll('[data-input-step]:not([hidden])').length===1`,'Types links to keyboard input, which opens on one small step.');
  await check(`document.querySelector('#input-progress-summary').textContent.includes('Not completed') && document.querySelector('#types-progress-summary').textContent.includes('Completed (self-reported)')`,'A three-lesson backup preserves earlier work and starts keyboard input as incomplete.');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  const inputSteps=await evaluate('window.INPUT_DATA.steps');
  for(const step of inputSteps) {
    await go(`input/${step.id}`);
    await check(`document.documentElement.scrollWidth <= window.innerWidth + 1`,`Keyboard input step fits the mobile viewport: ${step.id}`);
    if(!step.question)continue;
    await click(`[data-input-check="${step.id}"] button`);
    assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent.includes('Choose an answer first')`),`Unanswered input checkpoint: ${step.id}`);
    for(let choice=0;choice<step.question.options.length;choice++) {
      await click(`input[name="${step.id}"][value="${choice}"]`);await click(`[data-input-check="${step.id}"] button`);
      assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent===${JSON.stringify(step.question.feedback[choice])} && document.querySelector('#${step.id}-feedback').classList.contains('${choice===step.question.answer?'good':'bad'}')`),`Input feedback mismatch: ${step.id}/${choice}`);
    }
    checks.push(`Every choice and the unanswered state works for ${step.id}.`);
  }
  await go('input/input-lines');
  await check(`document.querySelector('#input-console-line').disabled && document.querySelector('#input-console-state').textContent==='Not started'`,'The input model begins before the program has started.');
  await click('#input-console-start');
  await check(`document.querySelector('#input-console-output').textContent===${JSON.stringify('Reader name:\n')} && document.querySelector('#input-console-state').textContent.startsWith('Waiting') && document.querySelector('#input-console-value').textContent==='Not read yet'`,'Starting the input model prints a prompt and waits without assigning the name.');
  await fill('#input-console-line','Ada Okafor');
  await check(`document.querySelector('#input-console-state').textContent.startsWith('Waiting') && document.querySelector('#input-console-value').textContent==='Not read yet'`,'Typing without Enter does not complete the read.');
  await click('#input-console-submit');
  await check(`document.querySelector('#input-console-output').textContent===${JSON.stringify('Reader name:\nAda Okafor\n')} && document.querySelector('#input-console-value').textContent===JSON.stringify('Ada Okafor') && document.querySelector('#input-console-submit').disabled`,'Submitting the line preserves its internal space, stores it and completes the program.');
  await evaluate(`document.querySelector('#input-console-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('input-model-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});await evaluate(`document.querySelector('#input-console-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('input-model-desktop.png');
  await click('#input-console-start');await fill('#input-console-line','  Tobi Ade  ');await click('#input-console-submit');
  await check(`document.querySelector('#input-console-output').textContent===${JSON.stringify('Reader name:\n  Tobi Ade  \n')}`,'A new run clears previous state and nextLine preserves surrounding name spaces.');
  await click('#input-console-start');await click('#input-console-submit');
  await check(`document.querySelector('#input-console-output').textContent===${JSON.stringify('Reader name:\n\n')} && document.querySelector('#input-console-value').textContent==='""' && document.querySelector('#input-console-state').textContent.startsWith('Finished')`,'Submitting an empty line stores empty text and finishes without an automatic retry.');
  await click('#input-console-start');await fill('#input-console-line','<b>Ada</b>');await click('#input-console-submit');
  await check(`document.querySelector('#input-console-output').textContent===${JSON.stringify('Reader name:\n<b>Ada</b>\n')} && document.querySelector('#input-console-output').children.length===0`,'Typed markup is displayed as text rather than interpreted as HTML.');
  await go('input');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('input-desktop.png');
  await go('input/input-build');await click('#input-hint');await click('#input-hint');await click('#input-hint');
  await check(`document.querySelector('#input-hint').disabled && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).input.assistance`,'Input hints stop after three and record help for this lesson.');
  await go('input/input-review');await click('#input-complete');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).input.completedAt===null`,'Keyboard input requires its own completed checklist.');
  await evaluate(`document.querySelectorAll('#input-complete-form input').forEach(input=>input.checked=true)`);await click('#input-complete');
  const inputCompletion=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).input.completedAt`);await click('#input-complete');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).input.completedAt===${JSON.stringify(inputCompletion)} && JSON.stringify(JSON.parse(localStorage.getItem('java-marathon-progress-v1')).types)===${JSON.stringify(JSON.stringify(beforeInput.types))} && JSON.stringify(JSON.parse(localStorage.getItem('java-marathon-progress-v1')).arithmetic)===${JSON.stringify(JSON.stringify(beforeInput.arithmetic))}`,'Input completion is stable and preserves types and arithmetic progress.');
  await fill('#input-review-answer','4, 4.5');await click('#input-review-form button');
  await check(`document.querySelector('#input-review-feedback').classList.contains('good') && document.querySelectorAll('#input-review-dates .status-pill').length===3 && [...document.querySelectorAll('#input-review-dates .status-pill')].every(e=>e.textContent==='Upcoming')`,'An early input review accepts the traced outputs without completing future dates.');
  await evaluate('location.reload()');await wait(300);
  await check(`document.querySelector('#input-progress-summary').textContent.includes('Completed (self-reported)') && document.querySelector('#input-progress-summary').textContent.includes('Hints / reference used')`,'Input completion and assistance survive reload.');
  const fourProgress=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);fourProgress.input.completedAt=base.toISOString();fourProgress.input.reviewHistory=[];
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(fourProgress))});location.reload()`);await wait(300);
  await fill('#input-review-answer','4.5,4');await click('#input-review-form button');
  await check(`document.querySelector('#input-review-dates .status-pill').textContent==='Needs another try'`,'An incorrect overdue input review records a retry need.');
  await fill('#input-review-answer','4,4.5');await click('#input-review-form button');
  await check(`document.querySelector('#input-review-dates .status-pill').textContent==='Attempt recorded' && document.querySelectorAll('#input-review-dates .status-pill')[1].textContent==='Upcoming' && JSON.stringify(JSON.parse(localStorage.getItem('java-marathon-progress-v1')).types)===${JSON.stringify(JSON.stringify(beforeInput.types))}`,'A corrected input review repairs its own slot without changing the preceding lesson.');
  await go('revision');
  const fourDirectory=path.join(qa,`four-lessons-${Date.now()}`);mkdirSync(fourDirectory,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:fourDirectory});await click('#export-progress');
  const fourPath=path.join(fourDirectory,'java-marathon-progress.json');for(let i=0;i<100&&!existsSync(fourPath);i++)await wait(100);
  assert(existsSync(fourPath) && JSON.parse(readFileSync(fourPath,'utf8')).input.completedAt && JSON.parse(readFileSync(fourPath,'utf8')).types.completedAt,'Four lessons exported.');checks.push('The progress backup includes all four lesson records.');
  const inputRoot=await command('DOM.getDocument');const importInput=await command('DOM.querySelector',{nodeId:inputRoot.root.nodeId,selector:'#import-progress'});
  const savedBeforeBadInput=await evaluate(`localStorage.getItem('java-marathon-progress-v1')`);
  const badInputPath=path.join(qa,'bad-input-progress.json');writeFileSync(badInputPath,JSON.stringify({...fourProgress,input:{...fourProgress.input,checks:[true]}}));
  await command('DOM.setFileInputFiles',{nodeId:importInput.nodeId,files:[badInputPath]});await wait(120);
  await check(`document.querySelector('#import-feedback').textContent.includes('input progress is invalid') && document.querySelector('#import-preview').hidden && localStorage.getItem('java-marathon-progress-v1')===${JSON.stringify(savedBeforeBadInput)}`,'Malformed input-lesson progress cannot overwrite any saved lesson.');
  const threeLegacyPath=path.join(qa,'three-lesson-legacy.json');writeFileSync(threeLegacyPath,JSON.stringify(beforeInput));
  await command('DOM.setFileInputFiles',{nodeId:importInput.nodeId,files:[threeLegacyPath]});for(let i=0;i<50&&await evaluate(`document.querySelector('#import-preview').hidden`);i++)await wait(100);await click('#confirm-import');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).input.completedAt===null && [...document.querySelectorAll('#input-complete-form input')].every(input=>!input.checked) && JSON.stringify(JSON.parse(localStorage.getItem('java-marathon-progress-v1')).types)===${JSON.stringify(JSON.stringify(beforeInput.types))}`,'An older three-lesson backup restores previous work and clears the absent input lesson.');
  await command('DOM.setFileInputFiles',{nodeId:importInput.nodeId,files:[fourPath]});for(let i=0;i<50&&await evaluate(`document.querySelector('#import-preview').hidden`);i++)await wait(100);await click('#confirm-import');
  await check(`document.querySelector('#input-progress-summary').textContent.includes('Completed (self-reported)') && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).input.reviewHistory.length===2`,'A four-lesson backup restores input completion and review attempts.');
  await click('#open-search');await fill('#lesson-search','keyboard');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);await click('#search-results a');
  await check(`location.hash==='#input' && !document.querySelector('#search-dialog').open`,'Search opens the delivered keyboard-input lesson.');
  // Unit 7: comparisons, boundary model and a fifth independent record.
  const beforeBooleans=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);delete beforeBooleans.booleans;
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(beforeBooleans))});location.reload()`);await wait(300);
  await go('input/input-review');await click('a[href="#booleans"]');
  await check(`location.hash==='#booleans' && document.title==='Comparisons & boolean expressions | Java Marathon' && document.querySelectorAll('[data-booleans-step]:not([hidden])').length===1`,'Input links to comparisons, which opens on one small step.');
  await check(`document.querySelector('#booleans-progress-summary').textContent.includes('Not completed') && document.querySelector('#input-progress-summary').textContent.includes('Completed (self-reported)')`,'A four-lesson backup preserves earlier work and starts comparisons incomplete.');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  const booleanSteps=await evaluate('window.BOOLEANS_DATA.steps');
  for(const step of booleanSteps) {
    await go(`booleans/${step.id}`);
    await check(`document.documentElement.scrollWidth <= window.innerWidth + 1`,`Comparisons step fits the mobile viewport: ${step.id}`);
    if(!step.question)continue;
    await click(`[data-booleans-check="${step.id}"] button`);
    assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent.includes('Choose an answer first')`),`Unanswered comparison checkpoint: ${step.id}`);
    for(let choice=0;choice<step.question.options.length;choice++) {
      await click(`input[name="${step.id}"][value="${choice}"]`);await click(`[data-booleans-check="${step.id}"] button`);
      assert(await evaluate(`document.querySelector('#${step.id}-feedback').textContent===${JSON.stringify(step.question.feedback[choice])} && document.querySelector('#${step.id}-feedback').classList.contains('${choice===step.question.answer?'good':'bad'}')`),`Comparisons feedback mismatch: ${step.id}/${choice}`);
    }
    checks.push(`Every choice and the unanswered state works for ${step.id}.`);
  }
  await go('booleans/booleans-or-not');
  await check(`document.querySelector('#booleans-conditions-results').hidden`,'The comparisons model requests a prediction before showing results.');
  const conditionCases=[[-5,false,true,false,true],[9,false,true,false,true],[10,true,true,true,false],[15,true,true,true,false],[20,true,true,true,false],[21,true,false,false,true],[30,true,false,false,true]];
  for(const [count,lower,upper,inside,outside] of conditionCases) {
    await fill('#booleans-condition-count',String(count));await click('#booleans-conditions-form button');
    const expected={lower,upper,inside,outside,not:!inside};
    await check(`!document.querySelector('#booleans-conditions-results').hidden && ${Object.entries(expected).map(([key,value])=>`document.querySelector('#booleans-condition-${key}').textContent==='${value}'`).join(' && ')}`,`The model agrees with the Java boundary cases at ${count}.`);
  }
  await fill('#booleans-condition-count','10');
  await check(`document.querySelector('#booleans-condition-snapshot').textContent==='Last evaluated pagesRead: 30' && document.querySelector('#booleans-condition-inside').textContent==='false'`,'Editing the count alone leaves the labelled last evaluation unchanged.');
  // Submit using the keyboard as a learner would.
  await evaluate(`document.querySelector('#booleans-condition-count').focus()`);
  await command('Input.dispatchKeyEvent',{type:'keyDown',key:'Enter',code:'Enter',windowsVirtualKeyCode:13,text:'\r',unmodifiedText:'\r'});
  await command('Input.dispatchKeyEvent',{type:'keyUp',key:'Enter',code:'Enter',windowsVirtualKeyCode:13});await wait(120);
  await check(`document.querySelector('#booleans-condition-snapshot').textContent==='Last evaluated pagesRead: 10' && document.querySelector('#booleans-condition-inside').textContent==='true'`,'Pressing Enter evaluates the model and labels the new snapshot.');
  for(const value of ['', '-6', '31', '10.5']) {
    await fill('#booleans-condition-count',value);await click('#booleans-conditions-form button');
    assert(await evaluate(`document.querySelector('#booleans-conditions-results').hidden && document.querySelector('#booleans-conditions-feedback').classList.contains('bad')`),`Invalid model input accepted: ${value}`);
  }
  checks.push('Blank, fractional and out-of-range model inputs hide stale results and explain recovery.');
  await fill('#booleans-condition-count','20');await click('#booleans-conditions-form button');
  await check(`!document.querySelector('#booleans-conditions-results').hidden && document.querySelector('#booleans-condition-inside').textContent==='true'`,'The model recovers after invalid input.');
  await evaluate(`document.querySelector('#booleans-conditions-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('booleans-model-mobile.png');
  await go('booleans');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('booleans-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await go('booleans/booleans-or-not');await evaluate(`document.querySelector('#booleans-conditions-lab').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('booleans-model-desktop.png');
  await go('booleans');await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);await screenshot('booleans-desktop.png');
  await go('booleans/booleans-build');await click('#booleans-hint');await click('#booleans-hint');await click('#booleans-hint');
  await check(`document.querySelector('#booleans-hint').disabled && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).booleans.assistance`,'Comparisons hints stop after three and record assistance for this lesson.');
  await go('booleans/booleans-review');await click('#booleans-complete');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).booleans.completedAt===null`,'Comparisons requires its own completed checklist.');
  await evaluate(`document.querySelectorAll('#booleans-complete-form input').forEach(input=>input.checked=true)`);await click('#booleans-complete');
  const booleanCompletion=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).booleans.completedAt`);await click('#booleans-complete');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).booleans.completedAt===${JSON.stringify(booleanCompletion)} && JSON.stringify(JSON.parse(localStorage.getItem('java-marathon-progress-v1')).input)===${JSON.stringify(JSON.stringify(beforeBooleans.input))} && JSON.stringify(JSON.parse(localStorage.getItem('java-marathon-progress-v1')).types)===${JSON.stringify(JSON.stringify(beforeBooleans.types))}`,'Comparisons completion is stable and preserves earlier lesson progress.');
  await fill('#booleans-review-answer','true, false');await click('#booleans-review-form button');
  await check(`document.querySelector('#booleans-review-feedback').classList.contains('good') && document.querySelectorAll('#booleans-review-dates .status-pill').length===3 && [...document.querySelectorAll('#booleans-review-dates .status-pill')].every(e=>e.textContent==='Upcoming')`,'An early boolean review accepts the answer without completing future review dates.');
  await evaluate('location.reload()');await wait(300);
  await check(`document.querySelector('#booleans-progress-summary').textContent.includes('Completed (self-reported)') && document.querySelector('#booleans-progress-summary').textContent.includes('Hints / reference used')`,'Comparisons completion and assistance survive reload.');
  const fiveProgress=await evaluate(`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`);fiveProgress.booleans.completedAt=base.toISOString();fiveProgress.booleans.reviewHistory=[];
  await evaluate(`localStorage.setItem('java-marathon-progress-v1',${JSON.stringify(JSON.stringify(fiveProgress))});location.reload()`);await wait(300);
  await fill('#booleans-review-answer','false,false');await click('#booleans-review-form button');
  await check(`document.querySelector('#booleans-review-dates .status-pill').textContent==='Needs another try'`,'An incorrect overdue boolean review records a retry need.');
  await fill('#booleans-review-answer','true,false');await click('#booleans-review-form button');
  await check(`document.querySelector('#booleans-review-dates .status-pill').textContent==='Attempt recorded' && document.querySelectorAll('#booleans-review-dates .status-pill')[1].textContent==='Upcoming' && JSON.stringify(JSON.parse(localStorage.getItem('java-marathon-progress-v1')).input)===${JSON.stringify(JSON.stringify(beforeBooleans.input))}`,'A corrected boolean review repairs its own slot without changing input progress.');
  await go('revision');
  const fiveDirectory=path.join(qa,`five-lessons-${Date.now()}`);mkdirSync(fiveDirectory,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:fiveDirectory});await click('#export-progress');
  const fivePath=path.join(fiveDirectory,'java-marathon-progress.json');for(let i=0;i<100&&!existsSync(fivePath);i++)await wait(100);
  assert(existsSync(fivePath) && JSON.parse(readFileSync(fivePath,'utf8')).booleans.completedAt && JSON.parse(readFileSync(fivePath,'utf8')).input.completedAt,'Five lessons exported.');checks.push('The progress backup includes all five lesson records.');
  const booleanRoot=await command('DOM.getDocument');const booleanImport=await command('DOM.querySelector',{nodeId:booleanRoot.root.nodeId,selector:'#import-progress'});
  const savedBeforeBadBoolean=await evaluate(`localStorage.getItem('java-marathon-progress-v1')`);
  const badBooleanPath=path.join(qa,'bad-booleans-progress.json');writeFileSync(badBooleanPath,JSON.stringify({...fiveProgress,booleans:{...fiveProgress.booleans,assistance:'yes'}}));
  await command('DOM.setFileInputFiles',{nodeId:booleanImport.nodeId,files:[badBooleanPath]});await wait(120);
  await check(`document.querySelector('#import-feedback').textContent.includes('booleans progress is invalid') && document.querySelector('#import-preview').hidden && localStorage.getItem('java-marathon-progress-v1')===${JSON.stringify(savedBeforeBadBoolean)}`,'Malformed comparisons progress cannot overwrite saved work.');
  const fourLegacyPath=path.join(qa,'four-lesson-legacy.json');writeFileSync(fourLegacyPath,JSON.stringify(beforeBooleans));
  await command('DOM.setFileInputFiles',{nodeId:booleanImport.nodeId,files:[fourLegacyPath]});for(let i=0;i<50&&await evaluate(`document.querySelector('#import-preview').hidden`);i++)await wait(100);await click('#confirm-import');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).booleans.completedAt===null && [...document.querySelectorAll('#booleans-complete-form input')].every(input=>!input.checked) && JSON.stringify(JSON.parse(localStorage.getItem('java-marathon-progress-v1')).input)===${JSON.stringify(JSON.stringify(beforeBooleans.input))}`,'An older four-lesson backup preserves input and clears the missing comparisons record.');
  await command('DOM.setFileInputFiles',{nodeId:booleanImport.nodeId,files:[fivePath]});for(let i=0;i<50&&await evaluate(`document.querySelector('#import-preview').hidden`);i++)await wait(100);await click('#confirm-import');
  await check(`document.querySelector('#booleans-progress-summary').textContent.includes('Completed (self-reported)') && JSON.parse(localStorage.getItem('java-marathon-progress-v1')).booleans.reviewHistory.length===2`,'A five-lesson backup restores comparisons completion and review attempts.');
  await click('#open-search');await fill('#lesson-search','comparisons');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);await click('#search-results a');
  await check(`location.hash==='#booleans' && !document.querySelector('#search-dialog').open`,'Search opens the delivered comparisons lesson.');

  await checkDecisions({command,evaluate,click,fill,go,check,screenshot,qa,wait,checks,base});
  await checkBoundaries({command,evaluate,click,fill,go,check,screenshot,qa,wait,checks,base});
  await checkCheckpoint({command,evaluate,click,fill,go,check,screenshot,qa,wait,checks,base});
  await checkLoops({command,evaluate,click,fill,go,check,screenshot,qa,wait,checks,base});
  await checkFor({command,evaluate,click,fill,go,check,screenshot,qa,wait,checks,base});
  await checkInputLoops({command,evaluate,click,fill,go,check,screenshot,qa,wait,checks,base});
  await checkNestedLoops({command,evaluate,click,fill,go,check,screenshot,qa,wait,checks,base});
  await checkDebugger({command,evaluate,click,fill,go,check,screenshot,qa,wait,checks,base});
  await checkMethods({command,evaluate,click,fill,go,check,screenshot,qa,wait,checks,base});
  await checkConsole({command,evaluate,click,fill,go,check,screenshot,qa,wait,checks,base});
  await checkGit({command,evaluate,click,fill,go,check,screenshot,qa,wait});
  await checkChoices({command,evaluate,click,fill,go,check,screenshot,qa,wait});
  await checkPrimitiveOutput({command,evaluate,click,fill,go,check,screenshot,qa,wait});
  await checkAlgorithms({command,evaluate,click,fill,go,check,screenshot,qa,wait});
  await checkSharing({command,evaluate,click,fill,go,check,screenshot,qa,wait});
  await checkGate({command,evaluate,click,fill,go,check,screenshot,qa,wait});
  await checkPilot({command,evaluate,click,fill,go,check,screenshot,qa,wait});
  await checkFoundations({command,evaluate,click,fill,go,check,screenshot,qa,wait});
  await click('#open-search');await fill('#lesson-search','no-lesson-matches-this');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);
  await check(`document.querySelector('#search-results').textContent.includes('No matching lesson')`,'An unmatched search provides a recovery message.');
  await click('#close-search');
  await evaluate(`localStorage.setItem('java-marathon-progress-v1','{broken');location.reload()`);await wait(300);
  await check(`!document.querySelector('#storage-warning').hidden && document.querySelector('#progress-summary').textContent.includes('0 of 1')`,'Corrupt saved progress shows a warning and leaves the course usable.');
  const blockedStorage=await command('Page.addScriptToEvaluateOnNewDocument',{source:`Storage.prototype.getItem=function(){throw new DOMException('Storage blocked','SecurityError')};Storage.prototype.setItem=function(){throw new DOMException('Storage blocked','SecurityError')};`});
  await evaluate('location.reload()');await wait(300);await go('lesson/example');
  await fill('#prediction','5');await click('#prediction-form button');
  await check(`!document.querySelector('#storage-warning').hidden && document.querySelector('#prediction-feedback').classList.contains('good')`,'Studying and feedback continue when browser storage is blocked.');
  await go('revision');
  const memoryDownloads=path.join(qa,`memory-downloads-${Date.now()}`);mkdirSync(memoryDownloads,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:memoryDownloads});await click('#export-progress');
  const memoryExport=path.join(memoryDownloads,'java-marathon-progress.json');
  for(let i=0;i<100 && !existsSync(memoryExport);i++)await wait(100);
  assert(existsSync(memoryExport) && JSON.parse(readFileSync(memoryExport,'utf8')).predictionCorrect===true,'Export preserves this visit when storage is blocked.');checks.push('In-memory progress can be exported while browser storage is blocked.');
  await command('Page.removeScriptToEvaluateOnNewDocument',{identifier:blockedStorage.identifier});
  await command('Network.enable');await command('Network.emulateNetworkConditions',{offline:true,latency:0,downloadThroughput:0,uploadThroughput:0});
  await afterPageLoad(()=>command('Page.navigate',{url:pathToFileURL(path.join(qa,'offline/index.html')).href}));await wait(400);await evaluate(`localStorage.setItem('java-marathon-open-all','1')`);await go('lesson/example');await click('#trace-next');
  await check(`document.querySelector('[data-variable="availableBooks"]').textContent==='8'`,'Extracted offline pack runs the interactive lesson with networking disabled.');
  await go('lesson/increase');await click('#score-add');
  await check(`document.querySelector('#score-value').textContent==='1'`,'The new beginner score model also works offline.');
  await go('arithmetic/arithmetic-remainder');await fill('#packing-items','29');await fill('#packing-size','4');await click('#packing-form button');
  await check(`document.querySelector('#packing-full').textContent==='7' && document.querySelector('#packing-left').textContent==='1'`,'The new arithmetic lesson and packing model work from the extracted offline pack.');
  await go('types/types-division');await fill('#types-total','11');await fill('#types-sessions','4');await click('#types-lab-form button');
  await check(`document.querySelector('#types-late-result').textContent==='2.0' && document.querySelector('#types-early-result').textContent==='2.75'`,'Types lesson and conversion model run from the extracted pack with networking disabled.');
  await go('input/input-lines');await click('#input-console-start');await fill('#input-console-line','Offline learner');await click('#input-console-submit');
  await check(`document.querySelector('#input-console-output').textContent===${JSON.stringify('Reader name:\nOffline learner\n')}`,'Keyboard-input lesson and waiting model work from the extracted offline pack.');
  await go('booleans/booleans-or-not');await fill('#booleans-condition-count','21');await click('#booleans-conditions-form button');
  await check(`document.querySelector('#booleans-condition-inside').textContent==='false' && document.querySelector('#booleans-condition-outside').textContent==='true'`,'Comparisons and the boundary model work from the extracted pack with networking disabled.');
  await go('decisions/decisions-trace');await fill('#decisions-branch-count','9');await click('#decisions-branch-form button');
  await click('#decisions-branch-next');await click('#decisions-branch-next');await click('#decisions-branch-next');
  await check(`document.querySelector('#decisions-branch-output').textContent===${JSON.stringify('Keep reading\nCheck finished\n')}`,'Decisions and the branch trace work from the extracted pack with networking disabled.');
  await go('boundaries/boundaries-regression');await click('#boundaries-test-form input[value="10"]');await click('#boundaries-test-form button');
  await check(`document.querySelector('#boundaries-test-rows tr[data-case="10"]').dataset.result==='different'`, 'The debugging model exposes the exact-boundary fault from the offline pack with networking disabled.');
  await fill('#boundaries-test-version','repaired');await click('#boundaries-test-form button');
  await check(`document.querySelectorAll('#boundaries-test-rows tr[data-result="match"]').length===5`, 'The repaired debugging model passes the same five cases offline.');
  await go('checkpoint/checkpoint-read');
  await check(`document.querySelector('#checkpoint-read code').textContent.includes('int supplies = 14;') && !document.querySelector('#checkpoint-reference').open`, 'The independent reading task opens offline with references closed.');
  await go('checkpoint/checkpoint-compare');await click('#checkpoint-reference summary');
  await check(`document.querySelector('#checkpoint-reference').textContent.includes('public class AccessDecision') && document.querySelector('#checkpoint-reference').textContent.includes('public class PracticePlanner')`, 'All checkpoint references are available from the extracted offline pack.');
  await go('checkpoint/checkpoint-review');await fill('#checkpoint-review-answer','1,16');await click('#checkpoint-review-form button');
  await check(`document.querySelector('#checkpoint-review-feedback').classList.contains('good')`, 'Checkpoint review feedback works with networking disabled.');
  await go('loops/loops-trace');await fill('#loops-loop-count','2');await click('#loops-loop-form button');
  for(let action=0;action<8;action++)await click('#loops-loop-next');
  await check(`document.querySelector('#loops-loop-output').textContent===${JSON.stringify('1\n2\nFinished\n')} && document.querySelector('#loops-loop-tests').textContent==='3' && document.querySelector('#loops-loop-next').disabled`, 'The while model completes the same traced Java output from the offline pack.');
  await go('for-loops/for-trace');await fill('#for-loops-for-count','2');await click('#for-loops-for-form button');
  for(let action=0;action<9;action++)await click('#for-loops-for-next');
  await check(`document.querySelector('#for-loops-for-output').textContent===${JSON.stringify('1\n2\nFinished\n')} && document.querySelector('#for-loops-for-tests').textContent==='3' && document.querySelector('#for-loops-for-updates').textContent==='2' && document.querySelector('#for-loops-for-round').textContent==='Out of scope' && document.querySelector('#for-loops-for-next').disabled`, 'The for model executes setup, body and header updates from the offline pack.');
  await go('input-loops/until-trace');await click('#input-loops-stream-start');await click('#input-loops-stream-next');
  await fill('#input-loops-stream-line','7');await click('#input-loops-stream-submit');
  for(let action=0;action<4;action++)await click('#input-loops-stream-next');
  await fill('#input-loops-stream-line','-1');await click('#input-loops-stream-submit');await click('#input-loops-stream-next');await click('#input-loops-stream-next');
  await check(`document.querySelector('#input-loops-stream-output').textContent===${JSON.stringify('Pages (-1 to finish):\nPages (-1 to finish):\nEntries:\n1\nTotal pages:\n7\nLog finished\n')} && document.querySelector('#input-loops-stream-next').disabled`, 'The input-stream model reads fresh lines and stops with the tested output offline.');
  await go('nested-loops/nested-trace');await fill('#nested-loops-nest-rows','2');await fill('#nested-loops-nest-seats','1');await click('#nested-loops-nest-form button');
  await evaluate(`for(let i=0;i<100&&!document.querySelector('#nested-loops-nest-next').disabled;i++)document.querySelector('#nested-loops-nest-next').click()`);
  await check(`document.querySelector('#nested-loops-nest-output').textContent===${JSON.stringify('Row 1 seat 1\nRow 2 seat 1\nLabels: 2\n')} && document.querySelector('#nested-loops-nest-next').disabled && document.querySelector('#nested-loops-nest-innerSetups').textContent==='2'`, 'The nested trace restarts its inner counter and prints tested Java output offline.');
  await go('debugger/debug-model');await fill('#debugger-pause-version','bug');await click('#debugger-pause-form button');await click('#debugger-pause-continue');
  await check(`document.querySelector('#debugger-pause-day').textContent==='2' && document.querySelector('#debugger-pause-total').textContent==='10'`, 'The offline debugger model reaches the verified second-day breakpoint.');
  await click('#debugger-pause-next');
  await check(`document.querySelector('#debugger-pause-total').textContent==='0' && document.querySelector('#debugger-pause-location').textContent==='Paused before source line 8.'`, 'The offline debugger model exposes the faulty reset when stepped.');


  await go('methods/methods-trace');await click('#methods-call-form button');
  await evaluate(`for(let i=0;i<10;i++)document.querySelector('#methods-call-next').click()`);
  await check(`document.querySelector('#methods-call-output').textContent===${JSON.stringify('Method points: 6\nMain points: 4\nMethod points: 9\nFinished\n')} && document.querySelector('#methods-call-next').disabled`,'Methods call trace produces tested Java output with networking disabled.');
  await go('methods/methods-build');await click('#methods-reference summary');
  await check(`document.querySelector('#methods-reference').textContent.includes('static boolean isValidSeats')`,'Complete methods reference is available offline.');
  await go('console-integration/console-trace');await click('#console-integration-menu-start');
  for(const value of ['1','7','0']) {await fill('#console-integration-menu-line',value);await click('#console-integration-menu-submit');await click('#console-integration-menu-next');}
  await check(`document.querySelector('#console-integration-menu-total').textContent==='7' && document.querySelector('#console-integration-menu-entries').textContent==='1' && document.querySelector('#console-integration-menu-state').textContent.startsWith('Finished')`,'The integrated console model accepts an entry and finishes offline.');
  await go('console-integration/console-build');await click('#console-integration-reference summary');
  await check(`document.querySelector('#console-integration-reference').textContent.includes('public class WorkshopSales')`,'The complete independent sales reference is available offline.');
  await go('git/git-model');await fill('#git-snapshot-greeting','Hello, Git!');await click('#git-snapshot-form button');await click('#git-snapshot-stage');
  await fill('#git-snapshot-greeting','Hello, version history!');await click('#git-snapshot-form button');await click('#git-snapshot-commit');
  await check(`document.querySelector('#git-snapshot-head').textContent==='Hello, Git!' && document.querySelector('#git-snapshot-working').textContent==='Hello, version history!' && document.querySelector('#git-snapshot-status').textContent===' M HelloVersions.java'`,'Offline Git model commits the selection and preserves the later working edit.');
  await go('git/git-build');await click('#git-reference summary');
  await check(`document.querySelector('#git-reference').textContent.includes('git --no-pager diff --cached')`,'Independent Git reference is available offline with networking disabled.');
  await go('choices/choices-increments');await fill('#choices-update-start','3');await click('#choices-update-form button');
  await evaluate(`for(let i=0;i<6;i++)document.querySelector('#choices-update-next').click()`);
  await check(`document.querySelector('#choices-update-output').textContent===${JSON.stringify('3\n5\n3')} && document.querySelector('#choices-update-next').disabled`,'The choices model produces verified Java output with networking disabled.');
  await go('choices/choices-build');await click('#choices-reference summary');
  await check(`document.querySelector('#choices-reference').textContent.includes('public class TicketMenu')`,'The complete ticket-menu reference is available offline.');
  await go('primitive-output/primitive-bits');await fill('#primitive-output-bits-value','12');await fill('#primitive-output-bits-mask','10');await click('#primitive-output-bits-form button');
  await check(`document.querySelector('#primitive-output-bits-and-decimal').textContent==='8' && document.querySelector('#primitive-output-bits-complement').textContent.includes('~12 = -13')`,'The bit model works with networking disabled.');
  await go('primitive-output/primitive-build');await click('#primitive-output-reference summary');
  await check(`document.querySelector('#primitive-output-reference').textContent.includes('public class StockReport')`,'The stock reference is available offline.');
  await go('algorithm-practice/algorithm-nested');await fill('#algorithm-practice-work-limit','3');await click('#algorithm-practice-work-form button');
  await check(`document.querySelector('#algorithm-practice-work-nested-body-double').textContent==='36' && document.querySelector('#algorithm-practice-work-nested-tests-double').textContent==='49'`,'Work-count model works with networking disabled.');
  await go('algorithm-practice/algorithm-build');await click('#algorithm-practice-reference summary');
  await check(`document.querySelector('#algorithm-practice-reference').textContent.includes('break search;')`,'Complete algorithm reference is available offline.');
  await go('git-sharing/sharing-model');
  await click('#git-sharing-remote-author-commit');await click('#git-sharing-remote-author-push');await click('#git-sharing-remote-receiver-fetch');
  await check(`document.querySelector('#git-sharing-remote-server').textContent==='B' && document.querySelector('#git-sharing-remote-receiver').textContent==='A' && document.querySelector('#git-sharing-remote-cached').textContent==='B'`,'Offline remote model distinguishes fetch knowledge from receiver main.');
  await click('#git-sharing-remote-receiver-pull');
  await check(`document.querySelector('#git-sharing-remote-receiver').textContent==='B'`,'Remote model ff-only advance works with networking disabled.');
  await go('git-sharing/sharing-build');await click('#git-sharing-reference summary');
  await check(`document.querySelector('#git-sharing-reference').textContent.includes('Record receiver build evidence')`,'Complete two-way sharing reference is available offline.');
  await go('block1-gate/gate-compare');
  await evaluate(`document.querySelectorAll('#block1-gate-evidence-form select').forEach(e=>e.value='2');document.querySelector('#block1-gate-evidence-reading').value='0'`);
  await click('#block1-gate-evidence-form button');
  await check(`document.querySelector('#block1-gate-evidence-next a').getAttribute('href')==='#block1-gate/gate-trace'`,'Gate recovery selects the missing trace with networking disabled.');
  await click('#block1-gate-reference summary');
  await check(`document.querySelector('#block1-gate-reference').textContent.includes('public class SessionAudit')`,'Gate comparison source is available offline.');
  await go('block1-gate/gate-bank');
  await check(`window.BLOCK1_REASONING.items.length===126 && document.querySelectorAll('#block1-gate-bank-results details:not([open])').length===6`,'All reasoning data and closed topic keys are available offline.');
  await fill('#block1-gate-bank-form-filter','6');await click('#block1-gate-bank-form button');
  await check(`document.querySelector('#block1-gate-bank-results').childElementCount===1 && document.querySelector('#block1-gate-bank-summary').textContent.startsWith('1 question selected')`,'Reasoning form filters work offline.');
  await go('setup/thinking-sequence');
  await check(`document.querySelector('#thinking-sequence').textContent.includes('8 (old result)') && document.documentElement.scrollWidth===innerWidth`,'Thinking-first planning and tracing work in the current offline pack.');
  await go('teacher/block1-pilot-guide');
  await check(`document.querySelector('#block1-pilot-guide').textContent.includes('learner evidence not collected')`,'Offline pilot guide preserves pending evidence status.');
  assert.equal(errors.length,0,'No uncaught browser errors: '+JSON.stringify(errors));checks.push('No uncaught browser errors.');
  writeFileSync(path.join(qa,'browser-results.json'),JSON.stringify({passed:checks.length,checks,errors},null,2));
  console.log(`\n${checks.length} browser checks passed.`);
  }
} finally {
  if(socket?.readyState===1) {try{await command('Browser.close');}catch{}socket.close();}
  browser.kill();
}
