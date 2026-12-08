// Browser checks for Unit 01 (how Java runs), Unit 02 (IntelliJ and the debugger) and the drill room.
export async function checkFoundations({command,evaluate,click,fill,go,check,screenshot,wait}) {
  const state = `JSON.parse(localStorage.getItem('java-marathon-progress-v1')||'null')`;
  await go('setup');
  await check(`document.querySelector('[data-view="setup"] a[href="#runtime"]').textContent.includes('Unit 01: How Java runs') && !document.querySelector('[data-view="setup"] a.button[href="#lesson"]')`,'The setup guide continues into Unit 01, not straight to variables.');
  await check(`window.COURSE_DATA.units[0].route==='runtime' && window.COURSE_DATA.units[1].route==='ide' && window.COURSE_DATA.units.length===23`,'Units 01 and 02 are full lessons in the course map, still 23 units.');

  for (const [uid, steps, review, nextRoute] of [['runtime', 9, 'Greeting.class, Greeting', 'ide'], ['ide', 9, '8, 16', 'lesson']]) {
    await go(uid);
    await check(`document.querySelectorAll('[data-${uid}-step]').length===${steps} && document.querySelectorAll('[data-${uid}-step]:not([hidden])').length===1`,`Unit ${uid} shows one of its ${steps} steps at a time.`);
    const data = await evaluate(`JSON.stringify(window.${uid.toUpperCase()}_DATA.steps.filter(s=>s.question).map(s=>({id:s.id,answer:s.question.answer,wrong:(s.question.answer+1)%s.question.options.length,good:s.question.feedback[s.question.answer]})))`);
    for (const q of JSON.parse(data)) {
      await go(`${uid}/${q.id}`);
      await click(`[data-${uid}-check="${q.id}"] input[value="${q.wrong}"]`);await click(`[data-${uid}-check="${q.id}"] button`);
      await check(`document.getElementById('${q.id}-feedback').classList.contains('bad')`,`${q.id}: a wrong choice gets corrective feedback.`);
      await click(`[data-${uid}-check="${q.id}"] input[value="${q.answer}"]`);await click(`[data-${uid}-check="${q.id}"] button`);
      await check(`document.getElementById('${q.id}-feedback').classList.contains('good') && document.getElementById('${q.id}-feedback').textContent===${JSON.stringify(q.good)}`,`${q.id}: the correct choice is confirmed with its explanation.`);
    }
    await go(`${uid}/${uid}-build`);
    await check(`${state}===null || !${state}.${uid}?.assistance`,`Unit ${uid} starts with no help recorded.`);
    await click(`#${uid}-hint`);
    await check(`document.getElementById('${uid}-hint-text').textContent.startsWith('Hint 1:') && ${state}.${uid}.assistance===true`,`Unit ${uid}: opening a hint records assistance.`);
    await check(`!document.getElementById('${uid}-reference').open && !!document.querySelector('#${uid}-reference pre')`,`Unit ${uid}: the reference solution starts closed.`);
    await go(`${uid}/${uid}-review`);
    await fill(`#${uid}-review-answer`,'wrong');await click(`#${uid}-review-form button`);
    await check(`document.getElementById('${uid}-review-feedback').classList.contains('bad')`,`Unit ${uid}: a wrong review answer is marked for another try.`);
    await fill(`#${uid}-review-answer`,review);await click(`#${uid}-review-form button`);
    await check(`document.getElementById('${uid}-review-feedback').classList.contains('good') && ${state}.${uid}.reviewHistory.length===2`,`Unit ${uid}: the correct review answer is accepted and both attempts are kept.`);
    await evaluate(`document.querySelectorAll('#${uid}-complete-form input').forEach(e=>e.checked=true)`);await click(`#${uid}-complete`);
    await check(`!!${state}.${uid}.completedAt && document.getElementById('${uid}-review-dates').querySelectorAll('.review-item').length===3`,`Unit ${uid}: completion schedules three review dates.`);
    await check(`!!document.querySelector('[data-view="${uid}"] a[href="#${nextRoute}"]')`,`Unit ${uid} links forward to the next unit.`);
  }
  await evaluate(`location.reload()`);await wait(400);
  await check(`!!${state}.runtime.completedAt && !!${state}.ide.completedAt && document.getElementById('runtime-progress-summary').textContent.includes('Completed (self-reported)')`,'Unit 01 and 02 progress survives a reload.');
  // A backup made before Units 01/02 existed must still import, with both new units incomplete.
  await evaluate(`(()=>{const old=JSON.parse(localStorage.getItem('java-marathon-progress-v1'));delete old.runtime;delete old.ide;localStorage.setItem('java-marathon-progress-v1',JSON.stringify(old));location.reload();})()`);await wait(400);
  await check(`${state} && document.getElementById('storage-warning').hidden && document.getElementById('ide-progress-summary').textContent.includes('Not completed')`,'An older backup without Units 01/02 still loads, with both new units incomplete.');

  await go('ide/ide-debug');
  await check(`document.querySelector('#ide-debug').textContent.includes('points = points * 2;') && document.querySelectorAll('#ide-debug .line-number').length===11`,'The debugger step shows StepThrough with numbered lines.');

  await go('drills');
  await check(`document.querySelectorAll('.drill-card').length===301 && document.querySelectorAll('.drill-group').length===12`,'The drill room shows all 301 drills in 12 unit groups.');
  await check(`[...document.querySelectorAll('.drill-card details')].every(d=>!d.open)`,'Every drill answer starts hidden.');
  await click('#d001 details summary');
  await check(`document.querySelector('#d001 details').open && document.querySelector('#d001 details pre').textContent==='7\\n6'`,'Opening a drill reveals its real JDK 21 output.');
  await go('drills/drills-u12');
  await check(`!!document.getElementById('drills-u12') && document.querySelectorAll('#drills-u12 .drill-card').length===40`,'A unit link opens that unit drill group.');
  await go('for-loops/for-review');
  await check(`!!document.querySelector('[data-view="for-loops"] a[href="#drills/drills-u12"]')`,'Unit 12 links to its own drills.');
  // Course navigation: days unlock in order, tasks unlock in order, later lessons stay locked.
  await evaluate(`(()=>{const s=JSON.parse(localStorage.getItem('java-marathon-progress-v1'));if(s){s.plan={done:[],steps:[]};localStorage.setItem('java-marathon-progress-v1',JSON.stringify(s));}localStorage.removeItem('java-marathon-open-all');location.reload();})()`);await wait(400);
  await go('home');
  await check(`document.getElementById('home-today').textContent.includes('Start here: Day 1') && document.querySelector('#home-today a').getAttribute('href')==='#plan/day-1'`,'Home tells a new learner to start at Day 1.');
  await check(`document.querySelector('.sidebar nav a[data-nav="plan"]').textContent.includes('Course navigation') && document.querySelector('.sidebar nav a').nextElementSibling.dataset.nav==='plan'`,'Course navigation is the second item in the menu, right after the overview.');
  await go('plan');
  await check(`document.querySelectorAll('[data-plan-day]').length===120 && document.querySelectorAll('.plan-week').length===18 && document.querySelectorAll('[data-plan-row]').length===120 && !document.getElementById('plan-overview').hidden && document.getElementById('plan-player').hidden`,'Course navigation lists 120 days in 17 weeks plus the finish line.');
  await check(`[...document.querySelectorAll('.plan-week')].filter(w=>w.open).length===1 && document.querySelector('.plan-week[data-plan-week="1"]').open`,'Only the current week is open.');
  await check(`document.querySelector('[data-plan-row="1"]').dataset.state==='next' && document.querySelector('[data-plan-row="2"]').dataset.state==='locked' && document.querySelector('[data-plan-row="120"]').dataset.state==='locked'`,'Day 1 is the next day; every later day starts locked.');
  await check(`document.querySelector('#day-6').classList.contains('plan-review') && document.querySelector('#day-7').classList.contains('plan-challenge') && document.querySelector('#day-120').classList.contains('plan-finish')`,'Days 6 and 7 are revision and algorithm days; day 120 is the finish line.');
  await check(`document.querySelector('.sidebar nav a[data-nav="types"]').classList.contains('nav-locked') && !document.querySelector('.sidebar nav a[data-nav="setup"]')?.classList.contains('nav-locked')`,'Units for later days are marked locked in the menu.');
  await go('types/types-review');
  await check(`!document.querySelector('[data-view="locked"]').hidden && document.querySelector('[data-view="types"]').hidden && document.getElementById('locked-text').textContent.includes('You are on Day 1') && document.getElementById('locked-link').getAttribute('href')==='#plan/day-1'`,'Opening a later lesson directly shows a lock page that points back to Day 1.');
  await go('plan/day-2');
  await check(`!document.getElementById('plan-locked').hidden && document.getElementById('plan-player').hidden && document.querySelector('[data-plan-locked-link]').getAttribute('href')==='#plan/day-1'`,'Day 2 stays locked until Day 1 is finished.');
  await go('plan/day-1');
  const visible = n => `document.querySelector('#day-${n} [data-plan-stage]:not([hidden])')`;
  await check(`!document.getElementById('day-1').hidden && ${visible(1)}.dataset.planStage==='0' && ${visible(1)}.textContent.includes('Before you start') && ${visible(1)}.textContent.includes('goal') && ${visible(1)}.textContent.includes('What you need')`,'Each day opens with a briefing: what today is, its goal and what you need.');
  await click('#day-1 [data-plan-stage="0"] [data-plan-next]');
  await check(`${visible(1)}.dataset.planStage==='1' && !!document.querySelector('#day-1 [data-plan-stage="1"] [data-plan-slot] #thinking-sequence') && ${visible(1)}.textContent.includes('Why this task')`,'Task 1 shows the real lesson content inside the day, with why it matters.');
  await click('#day-1 [data-plan-stage="1"] [data-plan-next]');
  await check(`${visible(1)}.dataset.planStage==='2' && !!document.querySelector('#day-1 [data-plan-stage="2"] #thinking-selection') && !document.querySelector('#day-1 [data-plan-stage="1"] #thinking-sequence') && !!document.querySelector('[data-view="setup"] #thinking-sequence')`,'Moving on shows the next task and puts the previous one back in its unit.');
  await click('#day-1 [data-plan-stage="2"] [data-plan-next]');
  // The day ends with a written test. Any wrong answer sends the learner back to the start of the day.
  await check(`!!${visible(1)}.querySelector('form[data-plan-test="1"]') && ${visible(1)}.querySelectorAll('[data-plan-q] textarea').length===window.PLAN_DATA.tests['1'].length`,'Day 1 ends with a written test, one answer box per question.');
  await check(`(()=>{const m=window.dayTestMatches,t=window.PLAN_DATA.tests;return Object.values(t).every(qs=>qs.every(q=>m(q.accept[0],q)))})()`,'Every written-test question accepts its own model answer.');
  await check(`(()=>{const m=window.dayTestMatches,q1=window.PLAN_DATA.tests['1'][0],q3=window.PLAN_DATA.tests['1'][2],c=window.PLAN_DATA.tests['4'][2];
    return m('14, 14',q1)&&m('14 then 14',q1)&&m(' 14\\n\\n14 ',q1)&&!m('14, 9',q1)&&m('CONTINUE.',q3)&&!m('Ready',q3)&&!m('',q3)
      &&m('public class Echo{public static void main(String[] args){System.out.println("Ready");\\n System.out.println("Go");}}',c)
      &&!m('public class Echo{public static void main(String[] args){System.out.println("ready");System.out.println("Go");}}',c)})()`,'Marking ignores spacing, line breaks, commas and capital letters, but not wrong values or wrong text inside quotes.');
  const fillDay1 = answers => evaluate(`document.querySelectorAll('#day-1 [data-plan-q] textarea').forEach((b,i)=>{b.value=${JSON.stringify(answers)}[i]??''})`);
  await fillDay1(['14\n14','11','Ready','true']);
  await click('#day-1 [data-plan-finish]');await wait(150);
  await check(`(()=>{const s=JSON.parse(localStorage.getItem('java-marathon-progress-v1')).plan;const st=${visible(1)};
    return !s.done.includes(1) && !s.steps.some(x=>x.startsWith('1.')) && st.querySelectorAll('.plan-q-mark.bad').length===1 && st.querySelector('[data-plan-q="2"] .plan-q-mark').classList.contains('bad')
      && !st.querySelector('[data-plan-retry]').hidden && st.querySelector('[data-plan-finish-note]').textContent.includes('3 of 4') && st.querySelector('[data-plan-finish]').disabled
      && document.querySelector('[data-plan-row="2"]').dataset.state==='locked'})()`,'One wrong answer keeps Day 2 locked, marks which question was wrong and resets the day to its start.');
  await click('#day-1 [data-plan-restart]');
  await check(`${visible(1)}.dataset.planStage==='0' && ${visible(1)}.querySelector('[data-plan-retake-note]').textContent.includes('3 of 4')`,'Retaking starts the day again from its briefing, with a note about the last score.');
  await click('#day-1 [data-plan-stage="0"] [data-plan-next]');await click('#day-1 [data-plan-stage="1"] [data-plan-next]');await click('#day-1 [data-plan-stage="2"] [data-plan-next]');
  await check(`${visible(1)}.querySelector('[data-plan-q] textarea').value==='' && !${visible(1)}.querySelector('[data-plan-finish]').disabled`,'The retake starts with empty answer boxes.');
  await fillDay1(['14, 14','eleven? no: 11','continue','TRUE']);
  await click('#day-1 [data-plan-finish]');await wait(150);
  await check(`${visible(1)}.querySelector('[data-plan-q="1"] .plan-q-mark').classList.contains('bad') && !JSON.parse(localStorage.getItem('java-marathon-progress-v1')).plan.done.includes(1)`,'An answer with extra wrong words is not accepted.');
  await click('#day-1 [data-plan-restart]');
  for (const k of [0,1,2]) await click(`#day-1 [data-plan-stage="${k}"] [data-plan-next]`);
  await fillDay1(['14, 14','11','continue','TRUE']);
  await click('#day-1 [data-plan-finish]');await wait(150);
  await check(`${visible(1)}.querySelectorAll('.plan-q-mark.good').length===4 && !${visible(1)}.querySelector('[data-plan-onward]').hidden && [...${visible(1)}.querySelectorAll('[data-plan-q-model]')].every(m=>!m.hidden) && localStorage.getItem('java-marathon-retake')===null`,'All answers correct finishes the day and shows the model answers.');
  await click('#day-1 [data-plan-go-next]');await wait(150);
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).plan.done.join()==='1' && location.hash==='#plan/day-2' && !document.getElementById('day-2').hidden && document.querySelector('[data-plan-row="2"]').dataset.state==='next' && document.querySelector('[data-plan-row="1"]').dataset.state==='done'`,'Finishing Day 1 saves it, unlocks Day 2 and opens it.');
  // A "Pause and check" question must be answered correctly before the next task unlocks.
  await click('#day-2 [data-plan-stage="0"] [data-plan-next]');
  const gated = await evaluate(`(()=>{for(let i=0;i<12;i++){const s=${visible(2)};const f=s.querySelector('[data-plan-slot] form[data-runtime-check]');if(f){f.querySelector('.feedback').classList.remove('good');return s.dataset.planStage+'|'+f.getAttribute('data-runtime-check');}s.querySelector('[data-plan-next]').click();}return '';})()`);
  const [gStage, gId] = gated.split('|');
  await check(`!!${JSON.stringify(gId)} && window.RUNTIME_DATA.steps.some(s=>s.id===${JSON.stringify(gId)})`,'Day 2 reaches a Unit 01 step with a Pause and check question.');
  await click(`#day-2 [data-plan-stage="${gStage}"] [data-plan-next]`);
  await check(`${visible(2)}.dataset.planStage===${JSON.stringify(gStage)} && document.querySelector('#day-2 [data-plan-stage="${gStage}"] [data-plan-next]').disabled && !document.querySelector('#day-2 [data-plan-stage="${gStage}"] [data-plan-gate-note]').hidden`,'Without a correct answer the next task stays locked and says why.');
  const answer = await evaluate(`window.RUNTIME_DATA.steps.find(s=>s.id===${JSON.stringify(gId)}).question.answer`);
  await click(`[data-runtime-check="${gId}"] input[value="${answer}"]`);await click(`[data-runtime-check="${gId}"] button`);await wait(60);
  await check(`!document.querySelector('#day-2 [data-plan-stage="${gStage}"] [data-plan-next]').disabled`,'A correct answer unlocks the next task.');
  await click(`#day-2 [data-plan-stage="${gStage}"] [data-plan-next]`);
  await check(`${visible(2)}.dataset.planStage===${JSON.stringify(String(Number(gStage)+1))}`,'The next task opens.');
  await evaluate(`location.reload()`);await wait(400);
  await go('home');
  await check(`document.getElementById('home-today').textContent.includes('Continue: Day 2')`,'After a reload, home continues from Day 2.');
  await go('plan/day-2');
  await check(`${visible(2)}.dataset.planStage===${JSON.stringify(String(Number(gStage)+1))}`,'Reopening a day resumes at the first unfinished task.');
  await go('runtime/runtime-why');
  await check(`document.querySelector('[data-view="locked"]').hidden && !document.querySelector('[data-view="runtime"]').hidden && !!document.querySelector('[data-view="runtime"] #runtime-why')`,'Lessons for days already reached open normally, back inside their own unit.');
  // Review mode opens everything for teachers and reviewers.
  await go('plan');
  await click('#plan-open-all');
  await check(`localStorage.getItem('java-marathon-open-all')==='1' && [...document.querySelectorAll('[data-plan-row]')].every(r=>r.dataset.state!=='locked') && !document.querySelector('.sidebar nav a.nav-locked')`,'Review mode unlocks every day and every lesson.');
  await go('plan/day-50');
  await check(`!document.getElementById('day-50').hidden && document.querySelector('.plan-week[data-plan-week="8"]')`,'A day link opens that day.');
  await check(`[...document.querySelectorAll('[data-plan-route]')].every(s=>{const r=s.dataset.planRoute.split('/');return !!document.querySelector('[data-view="'+r[0]+'"]') && !!document.getElementById(r[1]);})`,'Every task in every day leads to real content.');
  await go('types');
  await check(`!!document.querySelector('[data-view="types"] .plan-banner a[href^="#plan/day-"]')`,'Each unit shows its days in the plan.');
  await go('types/types-review');
  await check(`document.querySelectorAll('[data-view="types"] .go-deeper').length===1 && !document.getElementById('types-review').hidden && document.querySelector('#types-review .go-deeper').textContent.includes('0.30000000000000004') && document.querySelector('#types-review .go-deeper').textContent.includes('Python')`,'The final step of a unit shows its Go deeper section with Java, Python and JavaScript.');
  await go('arithmetic/arithmetic-review');
  await check(`!!document.querySelector('#arithmetic-review .go-deeper') && document.querySelector('#arithmetic-review .go-deeper').textContent.includes('-4')`,'Units with their own renderer also show Go deeper in their final step.');
  await go('loops/loops-build');
  await check(`!!document.querySelector('#loops-build .faded-step') && !document.querySelector('#loops-build .faded-step details').open && document.querySelector('#loops-build .faded-step').textContent.includes('CountLaps')`,'The build step opens with a fill-the-gaps variant whose answers start hidden.');
  await go('loops/loops-review');
  await check(`!!document.querySelector('#loops-review .prove-step') && [...document.querySelectorAll('#loops-review .prove-step details')].every(d=>!d.open)`,'The final step has a Prove-it task with every expected output hidden until predicted.');
  await check(`document.querySelectorAll('.go-deeper').length===23`,'All 23 units have a Go deeper section.');
  await go('builds');
  await check(`document.querySelectorAll('.build-card').length===5 && [...document.querySelectorAll('.build-card details')].every(d=>!d.open)`,'The build room shows five builds with every hint and reference closed.');
  await check(`['UnitConverter','GradeCalculator','GuessingGame','TimesTable'].every(c=>document.querySelector('[data-view="builds"]').textContent.includes('java Check'+c))`,'Each build shows how to run its checker.');
  await click('#build-guessing details.build-hint summary');
  await check(`document.querySelector('#build-guessing details.build-hint').open && !document.getElementById('build-guessing-reference').open`,'Opening a hint does not reveal the reference.');
  for (const [route, build] of [['decisions','build-converter'],['boundaries','build-grades'],['input-loops','build-guessing'],['nested-loops','build-table']]) {
    await check(`!!document.querySelector('[data-view="${route}"] a[href="#builds/${build}"]')`,`The unit that completes the prerequisites links to ${build}.`);
  }
  await go('builds/build-table');
  await check(`!document.getElementById('build-table').hidden && document.querySelector('#build-table').textContent.includes('1 2 3')`,'A build link opens that build.');
  await go('downloads');
  await check(`!!document.querySelector('a[href="downloads/how-java-runs.pdf"]') && !!document.querySelector('a[href="downloads/intellij-errors-and-debugger.pdf"]') && !!document.querySelector('a[href="downloads/block-1-drills.md"]')`,'Downloads offer both new PDFs and the printable drills.');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  for (const route of ['runtime/runtime-main','ide/ide-shortcuts','drills/drills-u04','builds/build-converter','builds/build-table','types/types-review','plan/day-50']) {
    await go(route);
    await check(`document.documentElement.scrollWidth===innerWidth`,`${route} fits a phone without sideways scrolling.`);
  }
  await go('runtime/runtime-main');await screenshot('runtime-main-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await go('drills/drills-u14');await screenshot('drills-desktop.png');
  // Later checks in the full suite (offline pack) expect the phone viewport the previous module left.
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
}
