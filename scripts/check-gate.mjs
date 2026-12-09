import {mkdirSync, existsSync, readFileSync, writeFileSync} from 'node:fs';
import path from 'node:path';
export async function checkGate({command,evaluate,click,fill,go,check,screenshot,qa,wait}) {
  const state=`(JSON.parse(localStorage.getItem('java-marathon-progress-v1')) || {block1Gate:{completedAt:null}})`;
  const el=k=>`document.querySelector('#block1-gate-${k}')`;
  // Preserve populated evidence, not just empty defaults, through a gate backup.
  for(const [route,section,key] of [['git','git-review','git'],['algorithm-practice','algorithm-review','algorithmPractice'],['git-sharing','sharing-review','gitSharing']]) {
    await go(route+'/'+section);
    await evaluate(`document.querySelectorAll('#${route}-complete-form input').forEach(e=>e.checked=true)`);
    await click('#'+route+'-complete');
    await check(`!!${state}.${key}.completedAt`,'Earlier unit has completion evidence before gate backup checks: '+key);
  }
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  const steps=await evaluate('window.GATE_DATA.steps');
  for(const step of steps) {
    await go('block1-gate/'+step.id);
    await check(`document.querySelectorAll('[data-block1-gate-step]:not([hidden])').length===1 && !document.querySelector('#${step.id}').hidden && document.documentElement.scrollWidth===innerWidth`,'Gate mobile step fits and is singular: '+step.id);
    if(step.question) {
      const form=`[data-block1-gate-check="${step.id}"]`;
      await click(form+' button');
      await check(`document.querySelector('#${step.id}-feedback').textContent.includes('Choose an answer')`,'Gate unanswered preparation check: '+step.id);
      for(let i=0;i<step.question.options.length;i++) {
        await click(`${form} input[value="${i}"]`);await click(form+' button');
        await check(`document.querySelector('#${step.id}-feedback').textContent===${JSON.stringify(step.question.feedback[i])} && document.querySelector('#${step.id}-feedback').classList.contains('${i===step.question.answer?'good':'bad'}')`,'Gate feedback matches preparation choice: '+step.id+'/'+i);
      }
    }
  }
  await go('block1-gate/gate-compare');
  await check(`!${el('reference')}.open`,'Gate comparison solution starts closed.');
  await click('#block1-gate-evidence-form button');
  await check(`${el('evidence-next')}.querySelectorAll('a').length===7 && ${el('evidence-feedback')}.textContent.includes('hand trace is mandatory') && ${state}.block1Gate.completedAt===null`,'Missing dimensions suggest all seven recoveries without certifying readiness.');
  await evaluate(`document.querySelectorAll('#block1-gate-evidence-form select').forEach(e=>e.value='2');${el('evidence-reading')}.value='1'`);
  await click('#block1-gate-evidence-form button');
  await check(`${el('evidence-next')}.querySelectorAll('a').length===1 && ${el('evidence-next')}.querySelector('a').getAttribute('href')==='#block1-gate/gate-trace'`,'A supported trace alone selects tracing recovery.');
  const next=await evaluate(el('evidence-next')+'.innerHTML');
  for(const value of ['', '-1', '4','bad']) {
    await fill('#block1-gate-evidence-writing',value);await click('#block1-gate-evidence-form button');
    await check(`${el('evidence-next')}.innerHTML===${JSON.stringify(next)} && ${el('evidence-feedback')}.textContent.includes('Choose a valid observed level')`,'Invalid evidence level preserves prior recovery: '+JSON.stringify(value));
  }
  for(const level of ['2','3']) {
    await evaluate(`document.querySelectorAll('#block1-gate-evidence-form select').forEach(e=>e.value='${level}')`);await click('#block1-gate-evidence-form button');
    await check(`${el('evidence-next')}.childElementCount===0 && ${el('evidence-feedback')}.textContent.includes('do not decide whether you are ready') && ${state}.block1Gate.completedAt===null`,'High evidence selections still require assessor and delayed/pilot evidence: '+level);
  }
  await evaluate(`${el('evidence-lab')}.scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('gate-recovery-mobile.png');
  await go('block1-gate/gate-bank');
  const items=await evaluate('window.BLOCK1_REASONING.items');
  const topics=[...new Set(items.map(i=>i.topic))];
  for(const topic of topics) {
    await fill('#block1-gate-bank-topic',topic);await fill('#block1-gate-bank-form-filter','all');await click('#block1-gate-bank-form button');
    await check(`${el('bank-results')}.querySelectorAll('[data-reasoning-item]').length===6 && [...${el('bank-results')}.querySelectorAll('details')].every(e=>!e.open)`,'Topic filter shows all six closed keys: '+topic);
    for(const item of items.filter(i=>i.topic===topic)) {
      await fill('#block1-gate-bank-form-filter',String(item.form));await click('#block1-gate-bank-form button');
      const card=`document.querySelector('[data-reasoning-item="${item.id}"]')`;
      await check(`${el('bank-results')}.childElementCount===1 && ${card}.querySelector('p').textContent===${JSON.stringify(item.prompt)} && ${card}.textContent.includes(${JSON.stringify(item.variation)}) && ${card}.querySelector('a').getAttribute('href')===${JSON.stringify(item.route)} && ${card}.querySelector('details p').textContent===${JSON.stringify(item.answer)} && !${card}.querySelector('details').open && document.documentElement.scrollWidth===innerWidth`,'Reasoning prompt/key/variation/prerequisite and form filter match: '+item.id);
    }
  }
  await fill('#block1-gate-bank-form-filter','all');await click('#block1-gate-bank-form button');
  await click('#block1-gate-bank-results details summary');
  await check(`${state}.block1Gate.assistance && ${el('bank-results')}.querySelector('details').open`,'Opening a reasoning key records assistance.');
  await click('#block1-gate-bank-form button');
  await check(`[...${el('bank-results')}.querySelectorAll('details')].every(e=>!e.open)`,'New bank selection closes prior keys.');
  await evaluate(`${el('bank-lab')}.scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('gate-bank-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await evaluate(`${el('bank-lab')}.scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('gate-bank-desktop.png');
  await go('block1-gate/gate-compare');
  for(let i=0;i<3;i++)await click('#block1-gate-hint');
  await check(`${el('hint')}.disabled && ${state}.block1Gate.assistance`,'Gate hints are bounded and recorded as support.');
  await click('#block1-gate-reference summary');
  await check(`${el('reference')}.textContent.includes('public class SessionAudit')`,'Gate comparison includes the complete console reference.');
  await go('block1-gate/gate-review');await click('#block1-gate-complete');
  await check(`${state}.block1Gate.completedAt===null`,'Gate study completion requires evidence/recovery checkboxes.');
  await evaluate(`document.querySelectorAll('#block1-gate-complete-form input').forEach((e,i)=>e.checked=i!==1)`);await click('#block1-gate-complete');
  await check(`${state}.block1Gate.completedAt===null`,'Incomplete recovery checklist does not record study completion.');
  await evaluate(`document.querySelectorAll('#block1-gate-complete-form input').forEach(e=>e.checked=true)`);await click('#block1-gate-complete');
  const at=await evaluate(state+'.block1Gate.completedAt');await click('#block1-gate-complete');
  await check(`!!${JSON.stringify(at)} && ${state}.block1Gate.completedAt===${JSON.stringify(at)} && ${el('progress-summary')}.textContent.includes('self-reported') && !('passed' in ${state}.block1Gate)`,'Completion records study once, preserves dates and carries no block-pass field.');
  await fill('#block1-gate-review-answer',' NO, TRACE ');await click('#block1-gate-review-form button');
  await check(`${el('review-feedback')}.classList.contains('good') && [...${el('review-dates')}.querySelectorAll('.status-pill')].every(e=>e.textContent==='Upcoming')`,'Fresh review rejects checker-only readiness; early practice leaves delayed reviews upcoming.');
  await fill('#block1-gate-review-answer','YES,TRACE');await click('#block1-gate-review-form button');
  await check(`${el('review-feedback')}.classList.contains('bad') && ${state}.block1Gate.reviewHistory.length===2`,'Incorrect readiness claim records a separate retrieval attempt.');
  await evaluate('location.reload()');await wait(200);
  await check(`${state}.block1Gate.completedAt===${JSON.stringify(at)} && document.querySelectorAll('#block1-gate-evidence-next a').length===0 && ${el('evidence-writing')}.value==='0'`,'Progress survives reload while recovery selections remain temporary.');
  await go('revision');
  const downloads=path.join(qa,'gate-backup-'+Date.now());mkdirSync(downloads,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:downloads});await click('#export-progress');
  const exported=path.join(downloads,'java-marathon-progress.json');
  for(let i=0;i<100&&!existsSync(exported);i++)await wait(100);
  const valid=JSON.parse(readFileSync(exported,'utf8'));
  const document=await command('DOM.getDocument');const input=await command('DOM.querySelector',{nodeId:document.root.nodeId,selector:'#import-progress'});
  for(const changes of [{checks:[true]},{assistance:'yes'},{completedAt:'invalid'},{reviewHistory:[{at:'bad',correct:true}]}]) {
    const file=path.join(qa,'bad-gate-progress.json');writeFileSync(file,JSON.stringify({...valid,block1Gate:{...valid.block1Gate,...changes}}));
    await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[file]});await wait(160);
    await check(`document.querySelector('#import-preview').hidden && document.querySelector('#import-feedback').textContent.includes('full Block 1 gate progress is invalid') && ${state}.block1Gate.completedAt===${JSON.stringify(at)}`,'Malformed gate backup preserves current evidence.');
  }
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[exported]});await wait(160);
  await check(`document.querySelector('#import-description').textContent.includes('Full gate study: completed') && document.querySelector('#import-description').textContent.includes('all 23 units')`,'Backup preview describes all twenty-three records (including Units 01-02) and gate study.');await click('#confirm-import');
  await check(`${state}.block1Gate.completedAt===${JSON.stringify(at)} && ${state}.block1Gate.reviewHistory.length===2`,'Current backup restores gate completion and retrieval evidence.');
  const legacy={...valid};delete legacy.block1Gate;const file=path.join(qa,'twenty-record-legacy.json');writeFileSync(file,JSON.stringify(legacy));
  await command('DOM.setFileInputFiles',{nodeId:input.nodeId,files:[file]});await wait(160);await click('#confirm-import');
  await check(`${state}.block1Gate.completedAt===null`,'Older backup starts gate study incomplete.');
  for(const key of ['git','algorithmPractice','gitSharing'])await check(`JSON.stringify(${state}.${key})===${JSON.stringify(JSON.stringify(valid[key]))}`,'Legacy backup preserves earlier evidence: '+key);
  await go('git-sharing/sharing-review');
  await check(`!!document.querySelector('#sharing-review a[href="#block1-gate"]')`,'Unit 22 links to the full gate.');
  await click('#open-search');await fill('#lesson-search','gate');await evaluate(`document.querySelector('#lesson-search').dispatchEvent(new Event('input'))`);
  await check(`!!document.querySelector('#search-results a[href="#block1-gate"]')`,'Search finds the assessment-ready gate.');await click('#close-search');
}
