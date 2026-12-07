import path from 'node:path';
import {mkdirSync, writeFileSync, existsSync, readFileSync} from 'node:fs';

export async function checkGit({command,evaluate,click,fill,go,check,screenshot,qa,wait}) {
  const state="JSON.parse(localStorage.getItem('java-marathon-progress-v1'))";
  await go('console-integration/console-review');
  await check(`!!document.querySelector('[data-view="console-integration"] a[href="#git"]')`,'Unit 17 links to the delivered Git lesson.');
  await go('git');
  await check(`document.title==='Save meaningful versions with Git | Java Marathon' && !document.querySelector('#git-purpose').hidden`,'Git opens on its purpose and correct title.');
  await screenshot('git-desktop.png');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  const data=await evaluate('window.GIT_DATA');
  for (const step of data.steps) {
    await go('git/'+step.id);
    await check(`document.querySelectorAll('[data-git-step]:not([hidden])').length===1 && !document.querySelector('#${step.id}').hidden && document.documentElement.scrollWidth===innerWidth`,'Git mobile step is singular and fits: '+step.id);
    if(step.question) {
      const form=`[data-git-check="${step.id}"]`;
      await click(form+' button');
      await check(`document.querySelector('#${step.id}-feedback').textContent.includes('Choose an answer')`,'Git unanswered check provides guidance: '+step.id);
      for(let i=0;i<step.question.options.length;i++) {
        await click(`${form} input[value="${i}"]`);await click(form+' button');
        await check(`document.querySelector('#${step.id}-feedback').textContent===${JSON.stringify(step.question.feedback[i])} && document.querySelector('#${step.id}-feedback').classList.contains('${i===step.question.answer?'good':'bad'}')`,'Git feedback matches answer: '+step.id+'/'+i);
      }
    }
  }
  await go('git/git-model');
  await go('git/git-recovery');
  await check(`document.querySelector('#git-recovery').textContent.includes('git restore --staged -- HelloVersions.java') && document.querySelector('#git-recovery').textContent.includes('git rm --cached -- HelloVersions.class')`,'Git recovery gives focused commands with working-file preservation.');
  await go('git/git-model');
  const f=suffix=>`document.querySelector('#git-snapshot-${suffix}')`;
  await check(`${f('working')}.textContent==='Hello, Java!' && ${f('head')}.textContent==='Hello, Java!' && ${f('commit')}.disabled && ${f('history')}.children.length===1`,'Git model begins with one real-workflow baseline.');
  await fill('#git-snapshot-greeting','Hello, Git!');await click('#git-snapshot-form button');
  await check(`${f('status')}.textContent===' M HelloVersions.java' && ${f('staged')}.textContent==='Hello, Java!' && ${f('commit')}.disabled`,'Save changes only working contents and right-column status.');
  await click('#git-snapshot-stage');
  await check(`${f('staged')}.textContent==='Hello, Git!' && ${f('status')}.textContent==='M  HelloVersions.java' && !${f('commit')}.disabled`,'Stage selects current contents and left-column status.');
  await fill('#git-snapshot-greeting','Hello, version history!');await click('#git-snapshot-form button');
  await check(`${f('working')}.textContent==='Hello, version history!' && ${f('staged')}.textContent==='Hello, Git!' && ${f('status')}.textContent==='MM HelloVersions.java'`,'An edit after add preserves the selection and creates MM status.');
  await evaluate(`${f('lab')}.scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('git-model-mobile.png');
  await click('#git-snapshot-commit');
  await check(`${f('head')}.textContent==='Hello, Git!' && ${f('working')}.textContent==='Hello, version history!' && ${f('status')}.textContent===' M HelloVersions.java' && ${f('staged-diff')}.textContent==='(no changes)' && ${f('history')}.children.length===2`,'Commit matches real Git: selected version saved, later working edit remains.');
  await check(`${f('feedback')}.textContent.includes('later working edit') && ${f('working-diff')}.textContent.includes('+ Hello, version history!')`,'After commit the model explains and exposes the remaining edit.');
  await click('#git-snapshot-commit');
  await check(`${f('history')}.children.length===2`,'Empty staged changes cannot create another model commit.');
  await click('#git-snapshot-stage');await click('#git-snapshot-commit');
  await check(`${f('head')}.textContent==='Hello, version history!' && ${f('status')}.textContent==='(clean)' && ${f('history')}.children.length===3`,'Restaging saves the later edit as its own third version.');
  await click('#git-snapshot-reset');
  await fill('#git-snapshot-greeting','Hello, Git!');await click('#git-snapshot-form button');await click('#git-snapshot-stage');
  await fill('#git-snapshot-greeting','Hello, version history!');await click('#git-snapshot-form button');await click('#git-snapshot-stage');await click('#git-snapshot-commit');
  await check(`${f('head')}.textContent==='Hello, version history!' && ${f('history')}.children.length===2 && ${f('status')}.textContent==='(clean)'`,'Restaging before committing includes the newest edit in one milestone.');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await evaluate(`${f('lab')}.scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('git-model-desktop.png');
  await go('git/git-build');
  await check(`!document.querySelector('#git-reference').open`,'Independent Git command reference starts closed.');
  for(let i=0;i<3;i++)await click('#git-hint');
  await check(`document.querySelector('#git-hint').disabled && ${state}.git.assistance`,'Git staged hints stop and record assistance.');
  await click('#git-reference summary');
  await check(`document.querySelector('#git-reference').textContent.includes('git --no-pager diff --cached')`,'Git reference includes the full inspected workflow.');
  await go('git/git-review');await click('#git-complete');
  await check(`${state}.git.completedAt===null`,'Git completion requires all three evidence checks.');
  await evaluate(`document.querySelectorAll('#git-complete-form input').forEach(e=>e.checked=true)`);await click('#git-complete');
  const at=await evaluate(state+'.git.completedAt');await click('#git-complete');
  await check(`!!${JSON.stringify(at)} && ${state}.git.completedAt===${JSON.stringify(at)}`,'Repeated Git completion preserves the first schedule.');
  await fill('#git-review-answer','B, C');await click('#git-review-form button');
  await check(`document.querySelector('#git-review-feedback').classList.contains('good') && [...document.querySelectorAll('#git-review-dates .status-pill')].every(e=>e.textContent==='Upcoming')`,'Git retrieval records a correct early attempt without completing future reviews.');
  await fill('#git-review-answer','C,C');await click('#git-review-form button');
  await check(`document.querySelector('#git-review-feedback').classList.contains('bad') && ${state}.git.reviewHistory.length===2`,'Incorrect staging prediction gets recovery feedback and a separate record.');
  await evaluate('location.reload()');await wait(200);
  await check(`${state}.git.completedAt===${JSON.stringify(at)} && document.querySelector('#git-progress-summary').textContent.includes('Completed (self-reported)')`,'Git progress survives page reload.');
  await go('revision');
  const downloads=path.join(qa,'git-backup-'+Date.now());mkdirSync(downloads,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:downloads});await click('#export-progress');
  const exported=path.join(downloads,'java-marathon-progress.json');
  for(let i=0;i<100&&!existsSync(exported);i++)await wait(100);
  const valid=JSON.parse(readFileSync(exported,'utf8'));
  await check(`${JSON.stringify(valid.git.completedAt)}===${JSON.stringify(at)}`,'Export contains Git completion and review evidence.');
  const document=await command('DOM.getDocument');const input=await command('DOM.querySelector',{nodeId:document.root.nodeId,selector:'#import-progress'});
  const file=path.join(qa,'bad-git-progress.json');writeFileSync(file,JSON.stringify({...valid,git:{...valid.git,checks:[true]}}));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[file]});await wait(180);
  await check(`document.querySelector('#import-preview').hidden && document.querySelector('#import-feedback').textContent.includes('local Git progress is invalid') && ${state}.git.completedAt===${JSON.stringify(at)}`,'Invalid Git backup preserves existing progress.');
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[exported]});await wait(180);
  await check(`document.querySelector('#import-description').textContent.includes('Local Git: completed')`,'Shared backup preview includes Git completion.');await click('#confirm-import');
  await check(`${state}.git.completedAt===${JSON.stringify(at)} && ${state}.git.reviewHistory.length===2`,'Git progress restores from the shared backup.');
  const legacy={...valid};delete legacy.git;const older=path.join(qa,'fifteen-record-legacy.json');writeFileSync(older,JSON.stringify(legacy));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[older]});await wait(180);await click('#confirm-import');
  await check(`${state}.git.completedAt===null && ${state}.consoleIntegration.completedAt===${JSON.stringify(valid.consoleIntegration.completedAt)}`,'Older backup preserves console progress and starts Git incomplete.');
  await click('#open-search');await fill('#lesson-search','Git');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);
  await check(`!!document.querySelector('#search-results a[href="#git"]')`,'Search finds the delivered Git lesson.');await click('#close-search');
}
