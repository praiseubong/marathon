import {mkdirSync, existsSync, readFileSync, writeFileSync} from 'node:fs';
import path from 'node:path';
export async function checkSharing({command,evaluate,click,fill,go,check,screenshot,qa,wait}) {
  const state=`JSON.parse(localStorage.getItem('java-marathon-progress-v1'))`;
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  const steps=await evaluate('window.SHARING_DATA.steps');
  for(const step of steps) {
    await go('git-sharing/'+step.id);
    await check(`document.querySelectorAll('[data-git-sharing-step]:not([hidden])').length===1 && !document.querySelector('#${step.id}').hidden && document.documentElement.scrollWidth===innerWidth`,'Sharing mobile step fits and is singular: '+step.id);
    if(step.question) {
      const form=`[data-git-sharing-check="${step.id}"]`;
      await click(form+' button');
      await check(`document.querySelector('#${step.id}-feedback').textContent.includes('Choose an answer')`,'Sharing unanswered check guides the learner: '+step.id);
      for(let i=0;i<step.question.options.length;i++) {
        await click(`${form} input[value="${i}"]`);await click(form+' button');
        await check(`document.querySelector('#${step.id}-feedback').textContent===${JSON.stringify(step.question.feedback[i])} && document.querySelector('#${step.id}-feedback').classList.contains('${i===step.question.answer?'good':'bad'}')`,'Sharing feedback matches choice: '+step.id+'/'+i);
      }
    }
  }
  await go('git-sharing/sharing-model');
  const el=k=>`document.querySelector('#git-sharing-remote-${k}')`;
  async function refs(expected,label) {
    await check(['author','server','receiver','cached'].map((k,i)=>`${el(k)}.textContent===${JSON.stringify(expected[i])}`).join(' && '),label);
  }
  const act=k=>click('#git-sharing-remote-'+k);
  await refs(['A','A','A','A'],'Remote model begins with baseline everywhere.');
  await act('author-commit');await refs(['B','A','A','A'],'Author local commit does not publish itself.');
  await act('receiver-fetch');await refs(['B','A','A','A'],'Receiver fetch cannot learn an unpushed author commit.');
  await act('author-push');await refs(['B','B','A','A'],'Push leaves receiver main and cached reference stale.');
  await act('receiver-fetch');await refs(['B','B','A','B'],'Fetch changes cached knowledge without changing checked-out main.');
  await act('receiver-pull');await refs(['B','B','B','B'],'ff-only pull advances receiver along the same history.');
  await act('receiver-pull');await refs(['B','B','B','B'],'Repeated pull of equal histories retains all references.');
  await act('receiver-commit');await refs(['B','B','R','B'],'Receiver commit remains local until pushed.');
  await act('receiver-pull');await refs(['B','B','R','B'],'Pull preserves an already-ahead receiver branch.');
  await check(`${el('feedback')}.textContent.includes('already ahead')`,'Ahead receiver gets an explanation, not a false divergence refusal.');
  await act('receiver-push');await refs(['B','R','R','R'],'Receiver push updates its remote knowledge and server but leaves author main.');
  await act('author-push');await refs(['B','R','R','R'],'Stale author cannot overwrite a newer server history.');
  await act('reset');await act('receiver-commit');await act('author-commit');await act('author-push');
  await act('receiver-fetch');await refs(['B','B','R','B'],'Fetched divergence preserves both children of A.');
  await act('receiver-pull');await refs(['B','B','R','B'],'Divergent ff-only pull refuses without replacing either branch.');
  await check(`${el('feedback')}.textContent.includes('refused divergence') && ${el('history')}.textContent.includes('B <- A') && ${el('history')}.textContent.includes('R <- A')`,'Model exposes divergent parents and the refusal.');
  await act('receiver-push');await refs(['B','B','R','B'],'Divergent receiver push preserves server and receiver history.');
  await evaluate(`${el('lab')}.scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('sharing-model-mobile.png');
  await act('reset');await act('author-commit');await act('author-commit');await act('author-push');await act('receiver-pull');
  await refs(['B2','B2','B2','B2'],'Pull performs its own fetch and advances across multiple commits.');
  await check(`${el('history')}.textContent.includes('B2 <- B')`,'Repeated commits retain a parent chain.');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await evaluate(`${el('lab')}.scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('sharing-model-desktop.png');
  await go('git-sharing/sharing-host');
  await check(`document.querySelector('#sharing-host').textContent.includes('EMPTY repository') && document.querySelector('#sharing-host').textContent.includes('Credential Manager')`,'Hosted path teaches empty destination and browser credentials.');
  await go('git-sharing/sharing-integrate');
  await check(`document.querySelector('#sharing-integrate').textContent.includes('git merge --abort') && document.querySelector('#sharing-integrate').textContent.includes('clean committed tree')`,'Conflict abort includes its clean-tree precondition.');
  await go('git-sharing/sharing-build');
  await check(`!document.querySelector('#git-sharing-reference').open`,'Independent sharing reference begins closed.');
  for(let i=0;i<3;i++)await click('#git-sharing-hint');
  await check(`document.querySelector('#git-sharing-hint').disabled && ${state}.gitSharing.assistance`,'Sharing hints stop after three and record support.');
  await click('#git-sharing-reference summary');
  await check(`document.querySelector('#git-sharing-reference').textContent.includes('Record receiver build evidence')`,'Sharing reference includes the return evidence commit.');
  await go('git-sharing/sharing-review');await click('#git-sharing-complete');
  await check(`${state}.gitSharing.completedAt===null`,'Sharing completion rejects unchecked evidence.');
  await evaluate(`document.querySelectorAll('#git-sharing-complete-form input').forEach((e,i)=>e.checked=i!==1)`);await click('#git-sharing-complete');
  await check(`${state}.gitSharing.completedAt===null`,'Local rehearsal without hosted evidence remains incomplete.');
  await evaluate(`document.querySelectorAll('#git-sharing-complete-form input').forEach(e=>e.checked=true)`);await click('#git-sharing-complete');
  const at=await evaluate(state+'.gitSharing.completedAt');await click('#git-sharing-complete');
  await check(`!!${JSON.stringify(at)} && ${state}.gitSharing.completedAt===${JSON.stringify(at)}`,'Repeated completion preserves the original review schedule.');
  await fill('#git-sharing-review-answer','A, A');await click('#git-sharing-review-form button');
  await check(`document.querySelector('#git-sharing-review-feedback').classList.contains('good') && [...document.querySelectorAll('#git-sharing-review-dates .status-pill')].every(e=>e.textContent==='Upcoming')`,'Fresh local-only trace records early correct practice without completing future reviews.');
  await fill('#git-sharing-review-answer','B,B');await click('#git-sharing-review-form button');
  await check(`document.querySelector('#git-sharing-review-feedback').classList.contains('bad') && ${state}.gitSharing.reviewHistory.length===2`,'Unpushed-commit misconception records a separate retrieval attempt.');
  await evaluate('location.reload()');await wait(200);
  await check(`${state}.gitSharing.completedAt===${JSON.stringify(at)} && document.querySelector('#git-sharing-progress-summary').textContent.includes('Completed (self-reported)')`,'Sharing progress survives reload.');
  await go('revision');
  const downloads=path.join(qa,'sharing-backup-'+Date.now());mkdirSync(downloads,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:downloads});await click('#export-progress');
  const exported=path.join(downloads,'java-marathon-progress.json');
  for(let i=0;i<100&&!existsSync(exported);i++)await wait(100);
  const valid=JSON.parse(readFileSync(exported,'utf8'));
  await check(`${JSON.stringify(valid.gitSharing.completedAt)}===${JSON.stringify(at)}`,'Export includes sharing completion and review evidence.');
  const document=await command('DOM.getDocument');const input=await command('DOM.querySelector',{nodeId:document.root.nodeId,selector:'#import-progress'});
  for(const changes of [{checks:[true]},{assistance:'yes'},{completedAt:'invalid'},{reviewHistory:[{at:'bad',correct:true}]}]) {
    const file=path.join(qa,'bad-sharing-progress.json');writeFileSync(file,JSON.stringify({...valid,gitSharing:{...valid.gitSharing,...changes}}));
    await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[file]});await wait(160);
    await check(`document.querySelector('#import-preview').hidden && document.querySelector('#import-feedback').textContent.includes('Git remote sharing progress is invalid') && ${state}.gitSharing.completedAt===${JSON.stringify(at)}`,'Malformed sharing backup preserves current learner evidence.');
  }
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[exported]});await wait(160);
  await check(`document.querySelector('#import-description').textContent.includes('Git remote sharing: completed') && document.querySelector('#import-description').textContent.includes('all '+window.COURSE_DATA.units.filter(u=>u.route&&!['setup','output'].includes(u.id)).length+' units')`,'Current preview describes all twenty progress records.');await click('#confirm-import');
  await check(`${state}.gitSharing.completedAt===${JSON.stringify(at)} && ${state}.gitSharing.reviewHistory.length===2`,'Current sharing backup restores evidence.');
  const legacy={...valid};delete legacy.gitSharing;const file=path.join(qa,'nineteen-record-legacy.json');writeFileSync(file,JSON.stringify(legacy));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[file]});await wait(160);await click('#confirm-import');
  await check(`${state}.gitSharing.completedAt===null && JSON.stringify(${state}.algorithmPractice)===${JSON.stringify(JSON.stringify(valid.algorithmPractice))} && JSON.stringify(${state}.git)===${JSON.stringify(JSON.stringify(valid.git))}`,'Legacy backup retains Unit 18/21 evidence and starts sharing incomplete.');
  await go('algorithm-practice/algorithm-review');
  await check(`!!document.querySelector('#algorithm-review a[href="#git-sharing"]')`,'Unit 21 links to the delivered remote unit.');
  await click('#open-search');await fill('#lesson-search','remotes');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);
  await check(`!!document.querySelector('#search-results a[href="#git-sharing"]')`,'Search finds the ready sharing lesson.');await click('#close-search');
}
