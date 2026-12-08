import {mkdirSync, existsSync, readFileSync} from 'node:fs';
import path from 'node:path';
export async function checkPilot({command,evaluate,click,go,check,screenshot,qa,wait}) {
  await go('block1-gate/gate-review');
  await evaluate(`document.querySelectorAll('#block1-gate-complete-form input').forEach(e=>e.checked=true)`);await click('#block1-gate-complete');
  const before=await evaluate(`localStorage.getItem('java-marathon-progress-v1')`);
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  await go('setup/thinking-first');
  await check(`document.querySelectorAll('[data-view]:not([hidden])').length===1 && document.querySelector('#thinking-first').compareDocumentPosition([...document.querySelectorAll('[data-view="setup"] h2')].find(e=>e.textContent==='1. Check your tools')) & Node.DOCUMENT_POSITION_FOLLOWING`,'Thinking preparation appears before tools in the active setup view.');
  await check(`!document.querySelector('#thinking-comparison').open`,'Preparation comparison keys start closed.');
  for(const id of ['thinking-first','thinking-sequence','thinking-selection','thinking-repetition']) {
    await go('setup/'+id);
    await check(`!!document.querySelector('#${id}') && document.documentElement.scrollWidth===innerWidth`,'Thinking-first section fits a phone: '+id);
  }
  await check(`document.querySelector('#thinking-sequence').textContent.includes('8 (old result)') && document.querySelector('#thinking-selection').querySelectorAll('tbody tr').length===4 && document.querySelector('#thinking-repetition').textContent.includes('The last check is the one that says false')`,'Preparation contains complete state, truth-table and loop-test reasoning.');
  await click('#thinking-comparison summary');
  await check(`document.querySelector('#thinking-comparison').textContent.includes('outputs 13 then 9') && document.querySelector('#thinking-comparison').textContent.includes('99 is never read')`,'Closed comparison reveals accurate fresh-task keys after an attempt.');
  await check(`localStorage.getItem('java-marathon-progress-v1')===${JSON.stringify(before)} && window.COURSE_DATA.units.length===23`,'Reading preparation does not replace gate progress or invent a numbered unit.');
  await go('setup/thinking-sequence');
  await evaluate(`document.querySelector('#thinking-sequence').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('thinking-sequence-mobile.png');
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await evaluate(`document.querySelector('#thinking-sequence').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('thinking-sequence-desktop.png');
  await go('teacher/block1-pilot-guide');
  await check(`document.querySelector('#block1-pilot-guide').textContent.includes('learner evidence not collected') && !!document.querySelector('#block1-pilot-guide a[href="#setup/thinking-first"]')`,'Teacher guide identifies the prepared protocol and pending real observations.');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  await check(`document.documentElement.scrollWidth===innerWidth`,'Pilot teacher card fits a phone.');
  await go('downloads');
  await check(`document.querySelectorAll('#pilot-download a[download]').length===5 && !!document.querySelector('#block1-pilot-guide a[href="downloads/block-1-first-round.md"]') && document.querySelector('#block1-pilot-guide').textContent.includes('fresh delayed artifact')`,'All five pilot downloads include the frozen first-round instructions and delayed-evidence guidance.');
  await check(`['block-1-independent-gate.pdf','block-1-assessor-guide.pdf','share-a-repository-with-git-remotes.pdf','algorithm-design-and-bounded-practice.pdf','save-meaningful-versions-with-git.pdf'].every(f=>!!document.querySelector('[data-view="downloads"] a[href="downloads/'+f+'"]')) && !!document.querySelector('[data-nav="block1-gate"]') && !!document.querySelector('[data-nav="git-sharing"]')`,'Later-unit downloads and full-gate/remote-sharing navigation are discoverable.');
  await screenshot('pilot-downloads-mobile.png');
  const width=await evaluate(`({width:innerWidth,scroll:document.documentElement.scrollWidth,overflow:[...document.querySelectorAll('[data-view="downloads"] *')].filter(e=>e.getBoundingClientRect().right>innerWidth).map(e=>({tag:e.tagName,cls:e.className,text:e.textContent.slice(0,65),right:e.getBoundingClientRect().right})).slice(0,8)})`);
  await check(`document.documentElement.scrollWidth===innerWidth`,'Pilot downloads fit a phone: '+JSON.stringify(width));
  const folder=path.join(qa,'pilot-download-'+Date.now());mkdirSync(folder,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:folder});
  await click('#pilot-download a[href="downloads/block-1-pilot-tools.zip"]');
  const file=path.join(folder,'block-1-pilot-tools.zip');
  for(let i=0;i<100&&!existsSync(file);i++)await wait(100);
  await check(`${existsSync(file) && readFileSync(file).length>1000}`,'Pilot tools download succeeds locally.');
}
