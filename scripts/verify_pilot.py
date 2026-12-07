"""Synthetic software QA for pilot tooling; never actual beginner-pilot evidence."""
from pathlib import Path
from html.parser import HTMLParser
from copy import deepcopy
import json
import subprocess
import sys
import tempfile
import zipfile
from pypdf import PdfReader
from analyze_block1_pilot import analyze, report
from build import render_page, teacher_notes, PILOT, COURSE
from pilot_pack import protocol_markdown, first_round_markdown

ROOT=Path(__file__).resolve().parents[1];QA=ROOT/'tmp/qa';checks=[]
def check(condition,message):
    assert condition,message
    checks.append(message);print('PASS:',message)
class Links(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.views=set();self.paths=[]
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if 'id' in d:self.ids.append(d['id'])
        if 'data-view' in d:self.views.add(d['data-view'])
        if tag in ('a','script','link') and (d.get('href') or d.get('src')):self.paths.append(d.get('href') or d['src'])

page=(ROOT/'site/index.html').read_text(encoding='utf-8');links=Links();links.feed(page)
check(page==render_page(),'Current site matches source rendering.')
check((ROOT/'CURRICULUM.md').read_text(encoding='utf-8')==teacher_notes(),'Teacher notes match source and identify pending pilot evidence.')
check(len(links.ids)==len(set(links.ids)),'Published IDs are unique.')
check(page.index('id="thinking-first"')<page.index('<h2>1. Check your tools</h2>'),'Thinking-first preparation precedes Java installation.')
for path in links.paths:
    if path.startswith('https://'):continue
    if path.startswith('#'):
        parts=path[1:].split('/');check(parts[0] in links.views or parts[0] in links.ids,'View exists: '+path)
        if len(parts)>1:check(parts[1] in links.ids,'Anchor exists: '+path)
    else:check((ROOT/'site'/path).is_file(),'Asset/download exists: '+path)
ledger=json.loads((ROOT/'content/block1-concept-ledger.json').read_text())
bank=json.loads((ROOT/'content/block1-reasoning.json').read_text())
check(len(ledger['items'])==26 and {i['topic'] for i in bank['items']}<={i['concept'] for i in ledger['items']},'Ledger maps 26 groups and all 21 bank topics.')
for row in ledger['items']:
    for key in ('introduction','guided','independent','review'):
        parts=row[key][1:].split('/');check(parts[0] in links.views and (len(parts)==1 or parts[1] in links.ids),'Ledger location exists: '+row['concept']+'/'+key)
check(sum(PILOT['originalHours'].values())==120 and PILOT['originalHours']['project']==0 and COURSE['blocks'][0]['hours']==[PILOT['originalHours'][k] for k in ['teaching','dsa','project','questions','assessment']],'The website Block 1 hours equal the specification allocation.')
check((ROOT/'BLOCK1_PILOT.md').read_text()==protocol_markdown(PILOT,COURSE),'Pilot protocol is generated from shared source.')
check((ROOT/'pilot/BLOCK1_FIRST_ROUND.md').read_text()==first_round_markdown(COURSE)
      and (ROOT/'site/downloads/block-1-first-round.md').read_bytes()==(ROOT/'pilot/BLOCK1_FIRST_ROUND.md').read_bytes(),
      'First-round route and downloadable run sheet match the shared course source.')
for name,source in [('block-1-pilot-protocol.md','BLOCK1_PILOT.md'),('block-1-concept-ledger.md','BLOCK1_CONCEPT_LEDGER.md')]:
    check((ROOT/'site/downloads'/name).read_bytes()==(ROOT/source).read_bytes(),'Download matches '+source)
with zipfile.ZipFile(ROOT/'site/downloads/block-1-pilot-tools.zip') as z:
    expected={'pilot/README.md','pilot/block1-pilot-template.json','pilot/BLOCK1_FIRST_ROUND.md','scripts/analyze_block1_pilot.py','scripts/freeze_block1_pilot.py'}
    check(set(z.namelist())==expected,'Pilot tool ZIP contains only supplied protocol/template/tool, never collected learner records.')
    check(all(z.read(name)==(ROOT/name).read_bytes() for name in expected),'Pilot tools match source bytes.')
with zipfile.ZipFile(ROOT/'site/downloads/java-practice.zip') as z:
    files=list((ROOT/'java').rglob('*.java'))
    check(len(files)==129 and all(z.read(p.relative_to(ROOT/'java').as_posix())==p.read_bytes() for p in files),'All 129 previously verified Java sources are unchanged in the current pack.')
with zipfile.ZipFile(ROOT/'site/downloads/java-marathon-offline.zip') as z:
    expected={p.relative_to(ROOT/'site').as_posix() for p in (ROOT/'site').rglob('*') if p.is_file() and p.name not in ['java-marathon-offline.zip','variables-and-assignment.pdf']}
    check(set(z.namelist())==expected|{'READ-ME.txt'},'Offline pack contains all current assets and downloads.')
    check(all(z.read(n)==(ROOT/'site'/n).read_bytes() for n in expected if n!='index.html'),'All offline assets match published bytes.')
    check('id="thinking-first"' in z.read('index.html').decode(),'Thinking-first guide is available offline.')
    z.extractall(QA/'offline')
for p in (ROOT/'output/pdf').glob('*.pdf'):
    published=ROOT/'site/downloads'/p.name
    if published.exists():check(p.read_bytes()==published.read_bytes(),'Published PDF matches reviewed output: '+p.name)
pdf=PdfReader(ROOT/'output/pdf'/PILOT['pdf'])
check(len(pdf.pages)==9 and all(len((p.extract_text() or '').strip())>400 for p in pdf.pages),'Pilot PDF has nine substantive pages with no spillovers.')

# Fixtures below are synthetic QA only and are not distributed as learner data.
empty=json.loads((ROOT/'pilot/block1-pilot-template.json').read_text())
check(analyze(empty)['learnerCount']==0 and not analyze(empty)['scopes'],'Empty template yields no measured cohort or mastery claim.')
session=dict(id='synthetic-S1',unit=1,category='teaching',phase='study',startedAt='2026-11-15T10:00:00+01:00',endedAt='2026-11-15T11:00:00+01:00',activeMinutes=40,breakMinutes=10,waitingMinutes=10,teacherMinutes=20)
learner=dict(id='synthetic-L1',priorExperience='Synthetic novice fixture',scopeUnits=[1],includesPrelude=False,completedUnits=[1],preludeCompleted=False,sessions=[session],observations=[],withdrawalReason=None)
data={**empty,'learners':[learner]}
summary=analyze(data)
check(summary['learners'][0]['activeMinutes']==40 and summary['learners'][0]['teacherMinutes']==20,'Teacher minutes do not inflate learner active minutes.')
check(summary['scopes'][0]['medianActiveHours']==40/60 and summary['scopes'][0]['originalBlockReferenceHours'] is None,'Completed one-unit scope is not extrapolated to a 120-hour block.')
partial=deepcopy(learner);partial.update(id='synthetic-partial',completedUnits=[],withdrawalReason='Synthetic withdrawal')
two=analyze({**empty,'learners':[learner,partial]})
check(two['scopes'][0]['learners']==2 and two['scopes'][0]['completeMeasurements']==1 and two['scopes'][0]['partialOrWithdrawnMeasurements']==1,'Withdrawal remains visible without depressing a complete-scope median to zero.')
missing=deepcopy(data);missing['learners'][0]['sessions'][0]['waitingMinutes']=0
check(analyze(missing)['scopes'][0]['medianActiveHours'] is None and analyze(missing)['learners'][0]['unclassifiedMinutes']==10,'Unclassified elapsed time excludes a supposedly complete measurement.')
teacher=deepcopy(session);teacher.update(id='synthetic-review',learnerPresent=False,activeMinutes=0,breakMinutes=0,waitingMinutes=0,teacherMinutes=15)
td=deepcopy(data);td['learners'][0]['sessions'].append(teacher)
check(analyze(td)['learners'][0]['activeMinutes']==40 and analyze(td)['learners'][0]['teacherMinutes']==35,'Teacher-only review may overlap a learner session without adding learner time.')
for label,mutation in [
    ('duplicate learner',lambda d:d['learners'].append(deepcopy(d['learners'][0]))),
    ('duplicate session',lambda d:d['learners'][0]['sessions'].append(deepcopy(session))),
    ('overlap',lambda d:d['learners'][0]['sessions'].append({**session,'id':'other'})),
    ('negative time',lambda d:d['learners'][0]['sessions'][0].update(activeMinutes=-1)),
    ('boolean time',lambda d:d['learners'][0]['sessions'][0].update(activeMinutes=True)),
    ('infinite time',lambda d:d['learners'][0]['sessions'][0].update(activeMinutes=float('inf'))),
    ('NaN time',lambda d:d['learners'][0]['sessions'][0].update(activeMinutes=float('nan'))),
    ('time exceeds elapsed',lambda d:d['learners'][0]['sessions'][0].update(activeMinutes=61)),
    ('teacher exceeds elapsed',lambda d:d['learners'][0]['sessions'][0].update(teacherMinutes=61)),
    ('backward interval',lambda d:d['learners'][0]['sessions'][0].update(endedAt='2026-11-15T09:00:00+01:00')),
    ('missing offset',lambda d:d['learners'][0]['sessions'][0].update(startedAt='2026-11-15T10:00:00')),
    ('out of scope',lambda d:d['learners'][0]['sessions'][0].update(unit=23)),
    ('boolean unit',lambda d:d['learners'][0]['sessions'][0].update(unit=True)),
    ('graded project',lambda d:d['learners'][0]['sessions'][0].update(category='project')),
    ('teacher-only student minutes',lambda d:d['learners'][0]['sessions'][0].update(learnerPresent=False)),
    ('false independent claim',lambda d:d['learners'][0]['observations'].append(dict(dimension='trace',level='independent',date='2026-11-15',assessor=None,artifact=None,freshTask=False,substantialHelp=True)))]:
    bad=deepcopy(data);mutation(bad)
    try:analyze(bad)
    except ValueError:check(True,'Rejects '+label)
    else:raise AssertionError('Accepted '+label)
valid=deepcopy(data);valid['learners'][0]['observations']=[dict(dimension='git',level='independent',date='2026-11-15',assessor='Synthetic assessor',artifact='synthetic/path',freshTask=True,substantialHelp=False,permittedDocumentation=True)]
check(analyze(valid)['learners'][0]['observations'][0]['level']=='independent' and 'Not automated' in analyze(valid)['masteryDecision'],'Permitted Apply documentation is distinct from answer help; observation still produces no automated pass.')
full=deepcopy(learner);full.update(scopeUnits=list(range(1,24)),completedUnits=list(range(1,24)),includesPrelude=True,preludeCompleted=True,sessions=[])
for unit in range(24):
    s=deepcopy(session);s.update(id='synthetic-'+str(unit),unit=unit,startedAt=f'2026-11-{unit+1:02}T10:00:00+01:00',endedAt=f'2026-11-{unit+1:02}T11:00:00+01:00');full['sessions'].append(s)
check(analyze({**empty,'learners':[full]},as_of='2026-11-24')['scopes'][0]['originalBlockReferenceHours']==120,'Only a complete full declared scope with prelude gets the 120-hour comparison reference.')
full['sessions'].pop()
check(analyze({**empty,'learners':[full]},as_of='2026-11-24')['scopes'][0]['medianActiveHours'] is None,'Missing unit time cannot yield a complete-block measurement.')
check('Not measured' not in report(summary) and 'Not automated' in report(summary),'Human-readable report distinguishes measured partial scope from mastery.')
folder=Path(tempfile.mkdtemp(prefix='pilot-synthetic-',dir=QA));input_file=folder/'input.json';input_file.write_text(json.dumps(data));output=folder/'summary.json'
cmd=[sys.executable,str(ROOT/'scripts/analyze_block1_pilot.py'),'--input',str(input_file),'--json-out',str(output)]
first=subprocess.run(cmd,capture_output=True,text=True)
check(first.returncode==0 and json.loads(output.read_text())['learnerCount']==1,'CLI writes a valid local summary.')
before=output.read_bytes();second=subprocess.run(cmd,capture_output=True,text=True)
check(second.returncode==2 and output.read_bytes()==before,'CLI refuses to overwrite an existing summary.')
protected=subprocess.run(cmd[:-1]+[str(input_file)],capture_output=True,text=True)
check(protected.returncode==2 and json.loads(input_file.read_text())==data,'CLI refuses input overwrite and preserves evidence.')
results={'passed':len(checks),'kind':'Synthetic software QA; no learner-pilot data','checks':checks}
(QA/'pilot-results.json').write_text(json.dumps(results,indent=2))
print(f'\n{len(checks)} readiness/pilot content, archive and synthetic analyzer checks passed.')
