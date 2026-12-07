"""Synthetic regressions for pilot revision and delayed-evidence safeguards."""
from copy import deepcopy
from pathlib import Path
import json
import subprocess
import sys
import tempfile
import zipfile
from analyze_block1_pilot import analyze, report
from freeze_block1_pilot import fingerprint, check_manifest

ROOT=Path(__file__).resolve().parents[1]
QA=ROOT/'tmp/qa'
checks=[]

def check(condition, message):
    assert condition, message
    checks.append(message)
    print('PASS: '+message)

def rejects(function, message):
    try:
        function()
    except ValueError:
        check(True, message)
    else:
        raise AssertionError(message)

empty=json.loads((ROOT/'pilot/block1-pilot-template.json').read_text())
baseline=dict(dimension='trace',level='independent',date='2026-11-01',assessor='Synthetic observer',
              artifact='synthetic/original.md',freshTask=True,substantialHelp=False,permittedDocumentation=False)
retained=dict(dimension='trace',level='retained',date='2026-11-08',assessor='Synthetic observer',
              artifact='synthetic/fresh.md',freshTask=True,substantialHelp=False,permittedDocumentation=False,
              baselineDimension='trace',baselineDate='2026-11-01',baselineArtifact='synthetic/original.md',targetDelayDays=7)
learner=dict(id='synthetic-only',priorExperience='Synthetic novice',scopeUnits=[1],includesPrelude=False,
             completedUnits=[],preludeCompleted=False,sessions=[],observations=[baseline,retained],withdrawalReason=None)
data={**empty,'learners':[learner]}
summary=analyze(data,as_of='2026-11-15')
entry=summary['learners'][0]['observations'][1]
check(entry['daysSinceBaseline']==7 and entry['baselineArtifact']==baseline['artifact'],'Fresh delayed work references an earlier independent baseline.')
check(entry['assessor']==retained['assessor'] and not entry['substantialHelp'],'JSON summary preserves evidence identity and assistance fields.')
rendered=report(summary)
check(all(s in rendered for s in ['Synthetic observer','synthetic/original.md','synthetic/fresh.md','7 / 7','False','Dimensions without']),'Markdown report exposes actual declared artifacts, help and delay for review.')
check('masteryDecision' in summary and 'Not automated' in rendered,'Valid retention produces no automated readiness decision.')
for message,change in [
    ('Same-day retention is rejected',{'date':'2026-11-01'}),
    ('Early review cannot satisfy a seven-day target',{'date':'2026-11-07'}),
    ('Backward retention date is rejected',{'date':'2026-10-31'}),
    ('Missing baseline is rejected',{'baselineArtifact':None}),
    ('A different learner artifact cannot serve as the baseline',{'baselineArtifact':'synthetic/other-learner.md'}),
    ('Unrecorded baseline date is rejected',{'baselineDate':'2026-10-31'}),
    ('A runtime baseline cannot establish retained tracing',{'baselineDimension':'runtime'}),
    ('Reuse of the original artifact is rejected',{'artifact':'synthetic/original.md'}),
    ('Zero-day target is rejected',{'targetDelayDays':0}),
    ('Boolean day target is rejected',{'targetDelayDays':True}),
    ('Fractional day target is rejected',{'targetDelayDays':1.5}),
    ('Missing day target is rejected',{'targetDelayDays':None}),
    ('Future result must remain pending',{'date':'2026-11-16'}),
    ('Substantial answer help cannot count as retained',{'substantialHelp':True})]:
    candidate=deepcopy(data)
    candidate['learners'][0]['observations'][1].update(change)
    rejects(lambda:analyze(candidate,as_of='2026-11-15'),message)
candidate=deepcopy(data);candidate['learners'][0]['observations'][0]['level']='supported'
rejects(lambda:analyze(candidate,as_of='2026-11-15'),'A supported baseline cannot establish independent retention.')
candidate=deepcopy(data);candidate['learners'][0]['observations'].reverse()
check(analyze(candidate,as_of='2026-11-15')['learners'][0]['observations'][0]['daysSinceBaseline']==7,'Record order does not replace chronological baseline validation.')
for days in (1,7,30):
    candidate=deepcopy(data)
    candidate['learners'][0]['observations'][1].update(date='2026-12-02',targetDelayDays=days)
    check(analyze(candidate,as_of='2026-12-02')['learners'][0]['observations'][1]['daysSinceBaseline']==31,'Late observed review preserves actual delay for target '+str(days))
candidate=deepcopy(data);candidate['learners'][0]['observations']=[{**baseline,'dimension':'retention'}]
check('retention' in analyze(candidate,as_of='2026-11-15')['learners'][0]['dimensionsWithoutFreshIndependentEntry'],'Immediate independence does not fill the delayed retention gap.')
candidate=deepcopy(data);candidate['learners'][0]['observations'][1]['dimension']='retention'
check('retention' not in analyze(candidate,as_of='2026-11-15')['learners'][0]['dimensionsWithoutFreshIndependentEntry'],'General delayed evidence names the independently revisited skill.')
candidate=deepcopy(data);candidate['learners'][0]['observations'].append({**baseline,'level':'pending','date':'2026-12-01','assessor':None,'artifact':None,'freshTask':False})
check(analyze(candidate,as_of='2026-11-15')['learners'][0]['observations'][-1]['level']=='pending','Future scheduled work stays visible as pending.')
session=dict(id='synthetic-session',unit=1,category='teaching',phase='study',startedAt='2026-11-15T10:00:00+01:00',endedAt='2026-11-16T10:00:00+01:00',activeMinutes=1,breakMinutes=0,waitingMinutes=0,teacherMinutes=0)
candidate=deepcopy(data);candidate['learners'][0]['sessions']=[session]
rejects(lambda:analyze(candidate,as_of='2026-11-15'),'Future-ended sessions are rejected by the report cutoff.')
check(analyze(empty,as_of='2026-11-15')['learnerCount']==0,'The blank cohort remains empty after the evidence changes.')

folder=Path(tempfile.mkdtemp(prefix='pilot-evidence-synthetic-',dir=QA))
def pack(name,items,stamp=(2026,11,15,0,0,0)):
    p=folder/name
    with zipfile.ZipFile(p,'w') as z:
        for key,value in items:
            entry=zipfile.ZipInfo(key,date_time=stamp)
            entry.filename=key;entry.orig_filename=key
            z.writestr(entry,value)
    return p
items=[('index.html','original'),('assets/app.js','script'),('downloads/notes.md','notes')]
original=pack('original.zip',items)
manifest=fingerprint(original)
check(check_manifest(original,manifest)==manifest,'Saved pack matches its complete content fingerprint.')
repacked=pack('renamed.zip',list(reversed(items)),stamp=(2025,1,1,0,0,0))
check(fingerprint(repacked)==manifest,'Outer filename, archive order and ZIP timestamps do not change the content revision.')
for name,changed in [('content',[(n,'edited' if n=='index.html' else v) for n,v in items]),('missing',items[:-1]),('added',items+[('downloads/new.md','new')])]:
    changed_pack=pack(name+'.zip',changed)
    rejects(lambda:check_manifest(changed_pack,manifest),'Detects '+name+' course files against the frozen revision.')
for name in ('../outside.txt','/absolute.txt','assets\\bad.js','C:/bad.txt','assets/./bad.js'):
    candidate_pack=pack('unsafe-'+str(len(checks))+'.zip',items+[(name,'bad')])
    rejects(lambda:fingerprint(candidate_pack),'Rejects noncanonical archive path '+name)
candidate_pack=pack('duplicate.zip',items+[items[0]])
rejects(lambda:fingerprint(candidate_pack),'Duplicate archive entries cannot create an ambiguous revision.')
with zipfile.ZipFile(folder/'symlink.zip','w') as archive:
    entry=zipfile.ZipInfo('link');entry.create_system=3;entry.external_attr=(0o120777 << 16)
    archive.writestr(entry,'elsewhere')
rejects(lambda:fingerprint(folder/'symlink.zip'),'Archive symlinks are refused without extraction.')
manifest_path=folder/'manifest.json';cohort_path=folder/'cohort.json'
command=[sys.executable,str(ROOT/'scripts/freeze_block1_pilot.py'),'--pack',str(original),'--manifest-out',str(manifest_path),'--cohort-out',str(cohort_path),'--pilot-id','synthetic-round']
completed=subprocess.run(command,capture_output=True,text=True)
check(completed.returncode==0 and json.loads(cohort_path.read_text())['learners']==[],'Freeze CLI creates an empty cohort, never synthetic learner results.')
check(json.loads(cohort_path.read_text())['courseRevision']==manifest['courseRevision'],'Prepared cohort and manifest use the same content revision.')
protected=[manifest_path.read_bytes(),cohort_path.read_bytes()]
check(subprocess.run(command,capture_output=True).returncode==2 and protected==[manifest_path.read_bytes(),cohort_path.read_bytes()],'Freeze CLI preserves existing manifest and cohort files.')
checked=subprocess.run([sys.executable,str(ROOT/'scripts/freeze_block1_pilot.py'),'--pack',str(original),'--check',str(manifest_path)],capture_output=True,text=True)
check(checked.returncode==0,'Freeze check CLI verifies the saved content manifest.')
input_bytes=original.read_bytes()
collision=subprocess.run([sys.executable,str(ROOT/'scripts/freeze_block1_pilot.py'),'--pack',str(original),'--manifest-out',str(original)],capture_output=True)
check(collision.returncode==2 and original.read_bytes()==input_bytes,'Freeze CLI refuses to overwrite its input archive.')
not_blank=folder/'not-blank.json';not_blank.write_text(json.dumps(data))
rejected=subprocess.run([sys.executable,str(ROOT/'scripts/freeze_block1_pilot.py'),'--pack',str(original),'--manifest-out',str(folder/'forbidden.json'),'--cohort-out',str(folder/'forbidden-cohort.json'),'--pilot-id','synthetic','--template',str(not_blank)],capture_output=True)
check(rejected.returncode==2 and not (folder/'forbidden.json').exists(),'Freeze CLI refuses to copy an existing learner cohort as a blank template.')
record=folder/'observations.json';record.write_text(json.dumps(data))
result=subprocess.run([sys.executable,str(ROOT/'scripts/analyze_block1_pilot.py'),'--input',str(record),'--as-of','2026-11-15'],capture_output=True,text=True)
check(result.returncode==0 and json.loads(result.stdout)['asOfDate']=='2026-11-15','Analyser CLI records a reproducible report cutoff.')
portable=folder/'portable';portable.mkdir()
with zipfile.ZipFile(ROOT/'site/downloads/block-1-pilot-tools.zip') as archive:
    archive.extractall(portable)
portable_result=subprocess.run([sys.executable,str(portable/'scripts/freeze_block1_pilot.py'),'--pack',str(original),'--manifest-out',str(portable/'manifest.json'),'--cohort-out',str(portable/'cohort.json'),'--pilot-id','synthetic-portable'],cwd=portable,capture_output=True,text=True)
check(portable_result.returncode==0 and json.loads((portable/'cohort.json').read_text())['learners']==[],
      'Downloaded tools find their blank template and freeze a round without the workspace.')
portable_analysis=subprocess.run([sys.executable,str(portable/'scripts/analyze_block1_pilot.py'),'--input',str(portable/'cohort.json')],cwd=portable,capture_output=True,text=True)
check(portable_analysis.returncode==0 and json.loads(portable_analysis.stdout)['learnerCount']==0,
      'Portable downloaded analyser reports an empty cohort without runtime packages.')
(QA/'pilot-evidence-results.json').write_text(json.dumps({'passed':len(checks),'kind':'Synthetic QA only; no learner observations','checks':checks},indent=2))
print(f'\n{len(checks)} pilot revision and delayed-evidence regression checks passed.')
