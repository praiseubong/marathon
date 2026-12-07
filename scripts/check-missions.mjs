import path from 'node:path';
import {readFileSync, writeFileSync, existsSync, mkdirSync} from 'node:fs';
import {pathToFileURL} from 'node:url';

export async function checkMissions({command,evaluate,click,fill,go,check,screenshot,qa,wait,afterPageLoad}) {
  await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await check(`window.MISSION_DATA.missions.length===46 && document.querySelectorAll('[data-mission]').length===46 && document.querySelectorAll('.mission-intro').length===23`, 'All 23 units show two concrete practice missions with inline task cards.');
  await check(`[...document.querySelectorAll('.sidebar [data-nav]')][2].dataset.nav==='missions' && !!document.querySelector('#ide-debug #mission-u02-mini')`, 'Missions are easy to find and the IDE debugger task follows its taught prerequisites.');
  await go('missions');
  await check(`!document.querySelector('[data-view="missions"]').hidden && document.querySelector('#mission-total').textContent==='0 of 46 missions recorded'`, 'The mission room starts with an honest empty practice trail.');
  await evaluate(`document.querySelector('#missions-filter').value='03';document.querySelector('#missions-filter').dispatchEvent(new Event('change'))`);
  await check(`[...document.querySelectorAll('[data-mission-unit]')].filter(e=>!e.hidden).length===1 && !document.querySelector('[data-mission-unit="03"]').hidden`, 'The mission room filters by taught unit.');
  await go('lesson/increase');
  await check(`!document.querySelector('#increase').hidden && document.querySelector('#mission-u03-mini').textContent.includes('Mission03.java')`, 'The variables warm-up appears immediately after the taught update concept.');
  await fill('#u03-mini-output','3\n2\n4');
  await click('#mission-u03-mini [data-compare-mission]');
  await check(`document.querySelector('#mission-u03-mini [data-mission-comparison]').classList.contains('good')`, 'A real sample output can be compared with the specified result.');
  await fill('#u03-mini-output','3\n2\n99');
  await click('#mission-u03-mini [data-compare-mission]');
  await check(`document.querySelector('#mission-u03-mini [data-mission-comparison]').classList.contains('bad')`, 'A wrong sample receives useful retry feedback.');
  await fill('#u03-mini-notes','I tested the original and 5-heart start. Each assignment reads the current hearts before storing the new value. No help used.');
  await evaluate(`document.querySelectorAll('#mission-u03-mini input[type=checkbox]').forEach(e=>e.checked=true)`);
  await click('#mission-u03-mini button[type=submit]:not([data-mission-draft])');
  await check(`!JSON.parse(localStorage.getItem('java-marathon-progress-v1'))?.missions?.['u03-mini']?.completedAt`, 'A mismatching sample cannot be recorded as completed practice.');
  await click('#mission-u03-mini [data-mission-draft]');
  await check(`JSON.parse(localStorage.getItem('java-marathon-progress-v1')).missions['u03-mini'].completedAt===null`, 'A failing attempt can be saved as work in progress.');
  await fill('#u03-mini-output','3\r\n2\r\n4\r\n');
  await click('#mission-u03-mini button[type=submit]:not([data-mission-draft])');
  await check(`!!JSON.parse(localStorage.getItem('java-marathon-progress-v1')).missions['u03-mini'].completedAt && document.querySelector('#mission-total').textContent==='1 of 46 missions recorded'`, 'Windows console output records a completed practice mission and advances the trail.');
  await evaluate(`location.reload()`); await wait(300);
  await check(`document.getElementById('u03-mini-notes').value.includes('current hearts') && document.querySelector('#mission-u03-mini input').checked`, 'Mission evidence and checklists survive reopening the course.');
  await go('revision');
  const downloads=path.join(qa,'mission-downloads-'+process.pid);
  mkdirSync(downloads,{recursive:true});
  await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:downloads});
  await click('#export-progress');
  const exportPath=path.join(downloads,'java-marathon-progress.json');
  for(let i=0;i<100 && !existsSync(exportPath);i++)await wait(100);
  const exported=JSON.parse(readFileSync(exportPath,'utf8'));
  await check(`!!${JSON.stringify(exported.missions['u03-mini'].notes.includes('current hearts'))}`, 'The ordinary progress export includes real mission notes and completion records.');
  const imported=structuredClone(exported);imported.missions['u03-mini'].notes='Restored from the portable progress backup.';
  const importPath=path.join(qa,'mission-import.json');writeFileSync(importPath,JSON.stringify(imported));
  async function upload(file) { const document=await command('DOM.getDocument');const node=await command('DOM.querySelector',{nodeId:document.root.nodeId,selector:'#import-progress'});await command('DOM.setFileInputFiles',{nodeId:node.nodeId,files:[file]});await wait(150); }
  await upload(importPath);await click('#confirm-import');
  await check(`document.getElementById('u03-mini-notes').value==='Restored from the portable progress backup.'`, 'Importing a backup restores mission controls as well as lesson progress.');
  const bad=structuredClone(exported);bad.missions['u03-mini'].checks=[true];writeFileSync(importPath,JSON.stringify(bad));await upload(importPath);
  await check(`document.getElementById('import-feedback').textContent.includes('mission progress is invalid')`, 'Malformed mission records are rejected without replacing current progress.');
  const large=structuredClone(exported);
  const missionBank=await evaluate('window.MISSION_DATA.missions');
  large.missions={};
  for(const mission of missionBank.filter(m=>m.className))large.missions[mission.id]={checks:[false,false,false],notes:'Draft evidence. '.repeat(190),output:'Console notes\n'.repeat(500),completedAt:null};
  writeFileSync(importPath,JSON.stringify(large));await upload(importPath);await click('#confirm-import');
  await check(`document.getElementById('u03-mini-notes').value.length>2000 && document.getElementById('storage-warning').hidden`, 'A valid backup with extensive mission evidence can be imported beyond the old 100 KB limit.');
  delete imported.missions;writeFileSync(importPath,JSON.stringify(imported));await upload(importPath);await click('#confirm-import');
  await check(`document.getElementById('mission-total').textContent==='0 of 46 missions recorded' && document.getElementById('u03-mini-notes').value===''`, 'An older backup loads safely with new missions incomplete and stale controls cleared.');
  await evaluate(`localStorage.removeItem('java-marathon-theme');location.reload()`);await wait(200);
  await command('Emulation.setEmulatedMedia',{features:[{name:'prefers-color-scheme',value:'dark'}]});await wait(100);
  await check(`document.documentElement.dataset.theme==='dark'`, 'Without a saved preference the theme follows the system appearance.');
  await click('#theme-toggle');
  await check(`document.documentElement.dataset.theme==='light' && localStorage.getItem('java-marathon-theme')==='light'`, 'The theme control saves an explicit light choice.');
  await click('#theme-toggle');await evaluate(`location.reload()`);await wait(200);
  await check(`document.documentElement.dataset.theme==='dark' && document.querySelector('#theme-toggle').getAttribute('aria-pressed')==='true'`, 'Dark theme persists after reopening with an accessible toggle state.');
  await go('lesson/increase');
  await evaluate(`document.getElementById('mission-u03-mini').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('missions-dark-desktop.png');
  await check(`getComputedStyle(document.querySelector('.mission-card')).backgroundColor==='rgb(25, 34, 29)' && getComputedStyle(document.querySelector('#u03-mini-notes')).color==='rgb(226, 236, 228)'`, 'Dark mission cards and evidence fields use readable dark surfaces and light text.');
  await check(`getComputedStyle(document.querySelector('#mission-u03-mini p code')).backgroundColor==='rgb(43, 64, 48)'`, 'Inline Java filenames remain readable in dark theme.');
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  for (const route of ['missions','lesson/increase','input/input-numbers','primitive-output/primitive-format','block1-gate/gate-write']) {
    await go(route);await check(`document.documentElement.scrollWidth===innerWidth`, `${route}: dark lessons and missions fit a phone viewport.`);
  }
  await go('lesson/increase');await evaluate(`document.getElementById('mission-u03-mini').scrollIntoView({block:'start',behavior:'instant'})`);await screenshot('missions-dark-mobile.png');
  await click('#theme-toggle');await screenshot('missions-light-mobile.png');
  // Exercise the actual generated offline copy with networking disabled.
  await command('Network.enable');await command('Network.emulateNetworkConditions',{offline:true,latency:0,downloadThroughput:0,uploadThroughput:0});
  await afterPageLoad(()=>command('Page.navigate',{url:pathToFileURL(path.join(qa,'offline/index.html')).href}));await wait(300);
  await go('missions');await check(`window.MISSION_DATA.missions.length===46 && !document.querySelector('[data-view="missions"]').hidden`, 'The extracted offline course includes the mission room and all 46 tasks without networking.');
  await click('#theme-toggle');await check(`['light','dark'].includes(document.documentElement.dataset.theme)`, 'The theme control works in the extracted offline course.');
  await command('Network.emulateNetworkConditions',{offline:false,latency:0,downloadThroughput:-1,uploadThroughput:-1});
}
