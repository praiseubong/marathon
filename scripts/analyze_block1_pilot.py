"""Validate and summarize actual pilot observations; never certify learner mastery."""
from datetime import datetime, date
from pathlib import Path
from statistics import median
import argparse
import json
import math

CATEGORIES=('teaching','dsa','questions','project','assessment')
PHASES=('study','setup','attempt','recovery','retry','transfer')
DIMENSIONS=('writing','trace','debugging','reasoning','runtime','ide','algorithms','git','retention')
LEVELS=('pending','not-yet','supported','independent','retained')

def require(condition,message):
    if not condition:raise ValueError(message)

def text(value):return isinstance(value,str) and bool(value.strip())
def units(value):
    return isinstance(value,list) and all(type(v) is int and 1<=v<=23 for v in value) and value==sorted(set(value))
def minutes(value):return type(value) in (int,float) and math.isfinite(value) and value>=0
def timestamp(value):
    require(text(value) and 'T' in value,'Session timestamps need ISO dates, T and timezone offsets.')
    parsed=datetime.fromisoformat(value.replace('Z','+00:00'))
    require(parsed.utcoffset() is not None,'Session timestamps require an explicit timezone offset.')
    return parsed

def calendar_date(value):
    require(text(value) and date.fromisoformat(value).isoformat()==value,'Observation date must be YYYY-MM-DD.')
    return date.fromisoformat(value)

def analyze(data, as_of=None):
    as_of=date.today() if as_of is None else calendar_date(as_of)
    require(isinstance(data,dict) and type(data.get('version')) is int and data['version']==1,'Unsupported pilot record version.')
    require(text(data.get('pilotId')) and text(data.get('courseRevision')),'Record pilot ID and course revision.')
    require(isinstance(data.get('learners'),list),'learners must be a list.')
    ids=set();learner_results=[];groups={}
    for learner in data['learners']:
        require(isinstance(learner,dict),'Each learner must be an object.')
        lid=learner.get('id');require(text(lid) and lid not in ids,'Learner IDs must be nonempty and unique.');ids.add(lid)
        require(text(learner.get('priorExperience')),'Record prior experience for '+lid)
        scope=learner.get('scopeUnits');done=learner.get('completedUnits')
        require(units(scope) and scope and units(done) and set(done)<=set(scope),'Invalid declared/completed scope for '+lid)
        prelude=learner.get('includesPrelude');prelude_done=learner.get('preludeCompleted')
        require(type(prelude) is bool and type(prelude_done) is bool and (prelude or not prelude_done),'Invalid prelude record for '+lid)
        withdrawn=learner.get('withdrawalReason');require(withdrawn is None or text(withdrawn),'Withdrawal reason must be text or null.')
        sessions=learner.get('sessions');observations=learner.get('observations')
        require(isinstance(sessions,list) and isinstance(observations,list),'Sessions and observations must be lists.')
        totals={k:0.0 for k in CATEGORIES};phases={k:0.0 for k in PHASES};teacher=waiting=breaks=unclassified=0.0
        session_ids=set();intervals=[];covered=set()
        for session in sessions:
            require(isinstance(session,dict),'Session must be an object.')
            sid=session.get('id');require(text(sid) and sid not in session_ids,'Session IDs must be unique within a learner.');session_ids.add(sid)
            unit=session.get('unit');require(type(unit) is int and (unit in scope or unit==0 and prelude),'Session unit is outside the declared scope.')
            category=session.get('category');phase=session.get('phase')
            require(category in CATEGORIES and phase in PHASES,'Unknown session category or phase.')
            require(category!='project','Block 1 has no graded project; classify ungraded console practice as teaching or dsa.')
            fields=('activeMinutes','breakMinutes','waitingMinutes','teacherMinutes')
            require(all(minutes(session.get(k)) for k in fields),'Minute values must be finite, nonnegative numbers, not booleans.')
            start=timestamp(session.get('startedAt'));end=timestamp(session.get('endedAt'));elapsed=(end-start).total_seconds()/60
            require(end.date()<=as_of,'Measured sessions must have ended by the report cutoff date.')
            classified=sum(session[k] for k in fields[:3])
            require(elapsed>=0 and classified<=elapsed+1e-7 and session['teacherMinutes']<=elapsed+1e-7,'Impossible session interval or minute totals.')
            learner_present=session.get('learnerPresent',True)
            require(type(learner_present) is bool and (learner_present or classified==0),'Teacher-only intervals cannot contain learner study, break or waiting time.')
            if learner_present:
                intervals.append((start,end,sid));covered.add(unit);unclassified+=max(0,elapsed-classified)
            totals[category]+=session['activeMinutes'];phases[phase]+=session['activeMinutes']
            teacher+=session['teacherMinutes'];breaks+=session['breakMinutes'];waiting+=session['waitingMinutes']
        intervals.sort()
        for before,after in zip(intervals,intervals[1:]):require(before[1]<=after[0],'Overlapping sessions would count learner minutes twice: '+lid)
        pending=[];observed=[]
        for observation in observations:
            require(isinstance(observation,dict),'Observation must be an object.')
            dim=observation.get('dimension');level=observation.get('level')
            require(dim in DIMENSIONS and level in LEVELS,'Unknown assessment dimension or level.')
            when=observation.get('date');observed_date=calendar_date(when)
            require(level=='pending' or observed_date<=as_of,'A future observation must remain pending as of the report date.')
            require(type(observation.get('freshTask')) is bool and type(observation.get('substantialHelp')) is bool,'Record fresh task and substantial help as booleans.')
            require(type(observation.get('permittedDocumentation',False)) is bool,'Permitted documentation must be boolean.')
            if level in ('independent','retained'):
                require(text(observation.get('assessor')) and text(observation.get('artifact')) and observation['freshTask'] and not observation['substantialHelp'],'Independent/retained entries need actual assessor/artifact, fresh work and no substantial answer help.')
            else:
                require(observation.get('assessor') is None or text(observation['assessor']),'Invalid assessor entry.')
                require(observation.get('artifact') is None or text(observation['artifact']),'Invalid artifact entry.')
            baseline_date=observation.get('baselineDate');baseline_artifact=observation.get('baselineArtifact')
            baseline_dimension=observation.get('baselineDimension');delay=observation.get('targetDelayDays')
            elapsed_days=None
            if level=='retained':
                require(baseline_dimension in DIMENSIONS and text(baseline_artifact),'Retained entries need the earlier independent dimension and artifact.')
                require(baseline_dimension==dim if dim!='retention' else baseline_dimension!='retention','Retention must reference the same skill, or a named skill for the retention dimension.')
                prior_date=calendar_date(baseline_date)
                require(type(delay) is int and delay>0,'Retained entries need a positive targetDelayDays, such as 1, 7 or 30.')
                elapsed_days=(observed_date-prior_date).days
                require(elapsed_days>=delay,'Retained work must occur after its declared delay from the baseline.')
                require(observation['artifact']!=baseline_artifact,'Retained work needs a different fresh artifact from its baseline.')
                require(any(o.get('dimension')==baseline_dimension and o.get('date')==baseline_date and o.get('artifact')==baseline_artifact and o.get('level')=='independent' for o in observations),'Retained baseline must reference an independent entry in this learner record.')
            observed.append({**observation,'baselineDate':baseline_date,'baselineArtifact':baseline_artifact,
                             'baselineDimension':baseline_dimension,'targetDelayDays':delay,'daysSinceBaseline':elapsed_days})
        for dim in DIMENSIONS:
            qualifying=('retained',) if dim=='retention' else ('independent','retained')
            if not any(o['dimension']==dim and o['level'] in qualifying for o in observations):pending.append(dim)
        expected=set(scope)|({0} if prelude else set())
        missing_time=sorted(expected-covered)
        complete=done==scope and (not prelude or prelude_done) and not withdrawn and not missing_time and unclassified<1e-7
        result={'id':lid,'scopeUnits':scope,'includesPrelude':prelude,'completedUnits':done,'withdrawalReason':withdrawn,
                'completeForWorkload':complete,'missingTimeUnits':missing_time,'unclassifiedMinutes':round(unclassified,6),
                'activeMinutes':round(sum(totals.values()),6),'teacherMinutes':round(teacher,6),'breakMinutes':round(breaks,6),'waitingMinutes':round(waiting,6),
                'categoryMinutes':totals,'phaseMinutes':phases,'observations':observed,'dimensionsWithoutFreshIndependentEntry':pending}
        learner_results.append(result)
        groups.setdefault((tuple(scope),prelude),[]).append(result)
    scope_results=[]
    for (scope,prelude),rows in sorted(groups.items()):
        completed=[r for r in rows if r['completeForWorkload']]
        hours=[r['activeMinutes']/60 for r in completed];teacher_hours=[r['teacherMinutes']/60 for r in completed]
        full=list(scope)==list(range(1,24)) and prelude
        scope_results.append({'scopeUnits':list(scope),'includesPrelude':prelude,'learners':len(rows),'completeMeasurements':len(completed),
            'partialOrWithdrawnMeasurements':len(rows)-len(completed),'medianActiveHours':median(hours) if hours else None,
            'minActiveHours':min(hours) if hours else None,'maxActiveHours':max(hours) if hours else None,
            'medianTeacherHours':median(teacher_hours) if teacher_hours else None,
            'originalBlockReferenceHours':120 if full else None,
            'medianCategoryHours':{k:median([r['categoryMinutes'][k]/60 for r in completed]) if completed else None for k in CATEGORIES}})
    return {'pilotId':data['pilotId'],'courseRevision':data['courseRevision'],'asOfDate':as_of.isoformat(),'learnerCount':len(ids),
            'evidenceStatus':'No learner observations collected' if not ids else 'Recorded observations require human review',
            'masteryDecision':'Not automated; inspect actual fresh artifacts and all essential dimensions.',
            'workloadLimit':'To-date measurements only. Future recovery/retry/transfer may remain pending; partial scopes are not extrapolated to Block 1 or the programme. Category medians need not sum to the total median.',
            'scopes':scope_results,'learners':learner_results}

def report(summary):
    def label(s):return str(s).replace('|','\\|').replace('\r',' ').replace('\n',' ')
    def value(n):return 'Not measured' if n is None else f'{n:.2f}'
    lines=['# Block 1 pilot observations','',f"Pilot: {label(summary['pilotId'])}; revision: {label(summary['courseRevision'])}; as of {summary['asOfDate']}.",'',summary['evidenceStatus']+'.',summary['masteryDecision'],summary['workloadLimit'],'']
    for scope in summary['scopes']:
        lines += [f"## Scope units {', '.join(map(str,scope['scopeUnits']))}",'',f"Learners: {scope['learners']}; complete measurements: {scope['completeMeasurements']}; partial/withdrawn: {scope['partialOrWithdrawnMeasurements']}.",f"Median learner active hours: {value(scope['medianActiveHours'])}; range: {value(scope['minActiveHours'])} to {value(scope['maxActiveHours'])}; median teacher hours: {value(scope['medianTeacherHours'])}."]
        if scope['originalBlockReferenceHours'] is not None:lines += ['Full Block 1 reference: 120 provisional hours. This is a comparison baseline, not a revised estimate or readiness decision.']
        lines += ['']
    lines += ['| Learner | Active minutes to date | Teacher minutes | Complete for workload | Missing time units | Unclassified minutes |','|---|---:|---:|---|---|---:|']
    lines += [f"| {label(r['id'])} | {r['activeMinutes']:.2f} | {r['teacherMinutes']:.2f} | {r['completeForWorkload']} | {r['missingTimeUnits']} | {r['unclassifiedMinutes']:.2f} |" for r in summary['learners']]
    for learner in summary['learners']:
        lines += ['',f"## Evidence for {label(learner['id'])}",'',
                  'Dimensions without a qualifying fresh entry: '+', '.join(learner['dimensionsWithoutFreshIndependentEntry'])+'.',
                  'Retention requires delayed work linked to an earlier independent entry. A declared artifact path still needs human inspection.',
                  '', '| Dimension | Level | Date | Assessor | Artifact | Fresh task | Answer help | Allowed docs | Baseline | Target / actual days |',
                  '|---|---|---|---|---|---|---|---|---|---|']
        for o in learner['observations']:
            baseline=f"{o['baselineDimension']} / {o['baselineDate']} / {o['baselineArtifact']}" if o['baselineDate'] else 'Not linked'
            delay=f"{o['targetDelayDays']} / {o['daysSinceBaseline']}" if o['daysSinceBaseline'] is not None else 'Not recorded'
            lines += ['| '+' | '.join(label(v) for v in [o['dimension'],o['level'],o['date'],o.get('assessor'),o.get('artifact'),o['freshTask'],o['substantialHelp'],o.get('permittedDocumentation',False),baseline,delay])+' |']
    return '\n'.join(lines)+'\n'

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--input',required=True,type=Path);parser.add_argument('--json-out',type=Path);parser.add_argument('--report-out',type=Path);parser.add_argument('--as-of',help='Report cutoff date YYYY-MM-DD; defaults to today.');args=parser.parse_args()
    outputs=[p.resolve() for p in [args.json_out,args.report_out] if p]
    require(len(set(outputs))==len(outputs) and args.input.resolve() not in outputs,'Input and output paths must be distinct.')
    require(not any(p.exists() for p in outputs),'Output already exists; choose a new report path.')
    require(all(p.parent.is_dir() for p in outputs),'Output parent folders must already exist.')
    summary=analyze(json.loads(args.input.read_text(encoding='utf-8-sig')),as_of=args.as_of)
    encoded=json.dumps(summary,indent=2,allow_nan=False)
    if args.json_out:args.json_out.write_text(encoded+'\n',encoding='utf-8')
    if args.report_out:args.report_out.write_text(report(summary),encoding='utf-8')
    print(encoded)

if __name__=='__main__':
    import sys
    try:main()
    except (ValueError,OSError,TypeError) as error:
        print('Invalid pilot record or output: '+str(error),file=sys.stderr)
        sys.exit(2)
