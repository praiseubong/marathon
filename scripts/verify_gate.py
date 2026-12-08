"""Verify authored gate references/keys and misleading repairs, not learner mastery."""
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
import json
import math
import subprocess
import tempfile
import zipfile
from pypdf import PdfReader

def expected(route,name,count,values):
    role,word,title,tl,cl,limit=('Organiser','Minutes','Session report','Total minutes','Positive entries',90) if route=='sessions' else ('Sender','Weight','Parcel report','Total weight','Light parcels',80)
    lines=[role+':','Records:'];accepted=[]
    if count<0 or count>5:return '\n'.join(lines+['Check records','Report finished'])
    for value in values:
        lines.append(word+':')
        if value not in range(limit+1):lines.append('Check '+word.lower())
        else:accepted.append(value)
    assert len(accepted)==count
    average=(Decimal(sum(accepted))/Decimal(count)).quantize(Decimal('.01'),rounding=ROUND_HALF_UP) if count else Decimal('0.00')
    matches=sum(1 for v in accepted if (v!=0 if route=='sessions' else v in range(40)))
    return '\n'.join(lines+[title+':',name,tl+': '+str(sum(accepted)),cl+': '+str(matches),'Average: '+str(average),'Peak: '+str(max(accepted,default=0)),'Report finished'])

def verify_gate(source,run_folder,javac,java,qa,check):
    root=Path(__file__).resolve().parents[1]
    root_had_git=(root/'.git').exists()  # the course folder may itself be a repository (it is pushed to GitHub)
    checker=source('gate/GateChecks.java');signals_checker=source('gate/CheckGateSignals.java')
    signalA=source('gate/solutions/GateSignals.java');signalB=source('gate/solutions/RetrySignals.java')
    starters=[source('gate/attempt/GateSignals.java'),source('gate/retry/RetrySignals.java')]
    for route,cls,where,maximum in [('sessions','SessionAudit','attempt',90),('parcels','ParcelAudit','retry',80)]:
        reference=source('gate/solutions/'+cls+'.java');starter=source('gate/'+where+'/'+cls+'.java')
        check(50<=len(reference.splitlines())<=100,'Gate reference is a complete 50-100-line console program: '+cls)
        check('while (!validValue(value))' in reference and 'for (int record' in reference,'Gate reference demonstrates counted records, fresh retries and helper calls: '+cls)
        cases=[('Ada',0,[]),(' Ada ',3,[maximum,0,40]),('',5,[0,1,39,40,maximum]),('Mina',1,[-1,maximum+1,maximum]),('Ada',2,[-2147483648,2147483647,15,0]),('Ada',-1,[]),('Ada',6,[]),('Ada',2147483647,[]),('Ada',1,[39]),('Ada',1,[40]),('Ada',1,[maximum])]
        for i,(name,count,values) in enumerate(cases):
            stdin='\n'.join([name,str(count),*map(str,values)])+'\n'
            run_folder('gate-'+route+'-'+str(i),{cls+'.java':reference},cls,expected(route,name,count,values),stdin=stdin)
        run_folder('gate-'+route+'-padded-numbers',{cls+'.java':reference},cls,expected(route,' Ada ',3,[maximum,0,40]),stdin=' Ada \n +3 \n +'+str(maximum)+' \n 0 \n 40 \n')
        expected_check='PASS: '+route+' behavior matches; source inspection and fresh explanation still required.'
        # run_folder has no CLI arguments; a supplied launcher selects the checker route.
        launch='public class RunGate { public static void main(String[] args) throws Exception { GateChecks.main(new String[]{"'+route+'"}); } }'
        run_folder('gate-'+route+'-checker',{cls+'.java':reference,'GateChecks.java':checker,'RunGate.java':launch},'RunGate',expected_check)
        folder=Path(tempfile.mkdtemp(prefix='gate-blank-',dir=qa));(folder/(cls+'.java')).write_text(starter,encoding='utf-8')
        built=subprocess.run([javac,'--release','21',cls+'.java'],cwd=folder,capture_output=True,text=True,timeout=30)
        result=subprocess.run([java,cls],cwd=folder,capture_output=True,text=True,timeout=10)
        check(built.returncode==0 and result.returncode!=0 and not (folder/(cls+'.class')).exists(),'Blank first-attempt file supplies no executable class/main: '+cls)
        variants=[('cast',reference.replace('(double) total / records','(double) (total / records)')),('retry',reference.replace('                value = Integer.parseInt(input.nextLine().trim());','                // faulty stale value')),('bound',reference.replace('value <= MAX_VALUE','value < MAX_VALUE')),('extra-output',reference.replace('System.out.println("Report finished");','System.out.println("Report finished");\n            System.out.println();')),('flood',reference.replace('System.out.println("Report finished");','System.out.println("Report finished");\n            System.out.print("x".repeat(9000));'))]
        if route=='sessions':variants.append(('reset',reference.replace('            total += value;','            total = 0;\n            total += value;')))
        else:variants.append(('threshold',reference.replace('value < 40','value <= 40')))
        for label,bad in variants:
            run_folder('gate-'+route+'-reject-'+label,{cls+'.java':bad,'GateChecks.java':checker,'RunGate.java':launch},'RunGate',None,exit_code=1,output_contains='NOT YET:')
        # Fresh variation is evaluated independently of the original checker.
        changed=reference.replace('MAX_RECORDS = 5','MAX_RECORDS = 8').replace('MAX_VALUE = '+str(maximum),'MAX_VALUE = 120')
        name='Fresh';values=[120,0,30,40,1,99,60,50];count=len(values)
        prompts=('Organiser:\nRecords:\n'+'Minutes:\n'*8) if route=='sessions' else ('Sender:\nRecords:\n'+'Weight:\n'*8)
        tail=('Session report:\nFresh\nTotal minutes: 400\nPositive entries: 7\nAverage: 50.00\nPeak: 120\nReport finished') if route=='sessions' else ('Parcel report:\nFresh\nTotal weight: 400\nLight parcels: 3\nAverage: 50.00\nPeak: 120\nReport finished')
        run_folder('gate-'+route+'-fresh',{cls+'.java':changed},cls,prompts+tail,stdin='\n'.join([name,str(count),*map(str,values)])+'\n')
    for letter,output,counts in [('A','1:1=1\n1:3=2\n2:1=4\n2:3=6\nTotal=6','2,1,7,5,6'),('B','1:1=1\n1:2=3\n1:4=7\n2:1=8\n2:2=10\nTotal=10','2,1,7,5,6')]:
        cls='GateTrace'+letter;trace=source('gate/'+('attempt' if letter=='A' else 'retry')+'/'+cls+'.java')
        check(len(trace.splitlines())==20,'Gate hand trace has exactly twenty source lines: '+letter)
        run_folder('gate-trace-'+letter,{cls+'.java':trace},cls,output)
        instrumented=trace.replace('public class '+cls+' {','public class '+cls+' {\n static int ot,ou,it,iu,body;').replace('row <= 3','(++ot>0 && row <= 3)').replace('seat <= '+('3' if letter=='A' else '4'),'(++it>0 && seat <= '+('3' if letter=='A' else '4')+')').replace('row++)','row++, ou++)').replace('seat++)','seat++, iu++)').replace('                if (seat ==','                body++;\n                if (seat ==').replace('System.out.println("Total=" + total);','System.out.println("Total=" + total);\n System.out.println(ot+","+ou+","+it+","+iu+","+body);')
        run_folder('gate-trace-counts-'+letter,{cls+'.java':instrumented},cls,output+'\n'+counts)
    for letter,var,default,good,bad in [('A','count',3,{0:0,3:6,4:10},3),('B','rounds',3,{0:0,3:12,4:20},6)]:
        cls='GateRepair'+letter;fault=source('gate/faults/'+cls+'.java');fixed=source('gate/solutions/'+cls+'.java')
        folder=Path(tempfile.mkdtemp(prefix='gate-errors-',dir=qa))
        def compile_stage(text,diagnostic):
            (folder/(cls+'.java')).write_text(text,encoding='utf-8')
            result=subprocess.run([javac,'-XDrawDiagnostics','--release','21',cls+'.java'],cwd=folder,capture_output=True,text=True,timeout=30)
            check(result.returncode!=0 and diagnostic in result.stderr,'Gate repair '+letter+' exposes expected next source defect: '+diagnostic)
        compile_stage(fault,'compiler.err.expected')
        first=fault.replace('int count = 3\n','int count = 3;\n') if letter=='A' else fault.replace('int total = 0\n','int total = 0;\n')
        compile_stage(first,'compiler.misc.inconvertible.types')
        second=first.replace('ready = 1','ready = true') if letter=='A' else first.replace('rounds = "3"','rounds = 3')
        compile_stage(second,'compiler.err.cant.resolve.location')
        compilable=second.replace('println(total)','println(subtotal)') if letter=='A' else second.replace('println(result)','println(total)')
        run_folder('gate-repair-logic-'+letter,{cls+'.java':compilable},cls,str(bad))
        for number,value in good.items():run_folder('gate-repair-fixed-'+letter+'-'+str(number),{cls+'.java':fixed.replace(var+' = 3',var+' = '+str(number))},cls,str(value))
    for route,selected in [('signals',signalA),('retry-signals',signalB)]:
        cls='GateSignals' if route=='signals' else 'RetrySignals';end=60 if route=='signals' else 72
        launch='public class RunGate { public static void main(String[] args) throws Exception { GateChecks.main(new String[]{"'+route+'"}); } }'
        files={'GateSignals.java':signalA,'RetrySignals.java':signalB,'CheckGateSignals.java':signals_checker,'GateChecks.java':checker,'RunGate.java':launch}
        run_folder('gate-'+route+'-checker',files,'RunGate','PASS: '+route+' behavior matches; source inspection and fresh explanation still required.')
        for kind,bad in [('starter',starters[0 if route=='signals' else 1]),('output',selected.replace('public static String label(int value) {','public static String label(int value) { System.out.println();')),('stalled',selected.replace('public static String label(int value) {','public static String label(int value) { while(value>0) {}'))]:
            run_folder('gate-'+route+'-reject-'+kind,{**files,cls+'.java':bad},'RunGate',None,exit_code=1,output_contains='NOT YET:')
        a,b,t1,t2=(3,5,'Tri','Five') if route=='signals' else (4,6,'Four','Six')
        multiplesA=set(range(a,end+1,a));multiplesB=set(range(b,end+1,b));values=[(t1 if n in multiplesA else '')+(t2 if n in multiplesB else '') or str(n) for n in range(1,end+1)]
        oracle='public class SignalRange { public static void main(String[] args) { for(int i=1;i<='+str(end)+';i++) System.out.println('+cls+'.label(i)); } }'
        run_folder('gate-'+route+'-all-inputs',{cls+'.java':selected,'SignalRange.java':oracle},'SignalRange','\n'.join(values))
    gcd=source('examples/GcdSubtract.java');run_folder('gate-gcd-worked',{'GcdSubtract.java':gcd},'GcdSubtract','6\n12\n1\n0')
    expected_pairs=','.join(str(math.gcd(a,b)) for a in range(101) for b in range(101))
    oracle='''public class GcdRange { public static void main(String[] args) { for(int a=0;a<=100;a++) for(int b=0;b<=100;b++) { if(a!=0||b!=0) System.out.print(","); System.out.print(GcdSubtract.gcd(a,b)); } } }'''
    run_folder('gate-gcd-all-pairs',{'GcdSubtract.java':gcd,'GcdRange.java':oracle},'GcdRange',expected_pairs)
    bank=json.loads((root/'content/block1-reasoning.json').read_text(encoding='utf-8'));items=bank['items']
    check(len(items)==126 and len({i['id'] for i in items})==126,'Reasoning bank has 126 unique items.')
    check(len({i['topic'] for i in items})==21 and all(sum(i['form']==f for i in items)==21 for f in range(1,7)),'Reasoning bank balances all six forms across twenty-one groups.')
    check(all(i['prompt'] and i['answer'] and i['variation'] and i['prerequisite'] and i['route'].startswith('#') for i in items),'Every reasoning item has a deciding-property key, fresh variation and prerequisite.')
    gate=json.loads((root/'content/lessons/block1-gate.json').read_text(encoding='utf-8'))
    check(gate['pdfOmitReferences'] and gate['review']['answer']=='NO,TRACE','Gate separates learner keys and rejects checker-only readiness in its fresh review.')
    for file in ['block-1-independent-gate.pdf','block-1-assessor-guide.pdf']:
        pdf=PdfReader(root/'output/pdf'/file);text=' '.join(p.extract_text() or '' for p in pdf.pages)
        check(all(len((p.extract_text() or '').strip())>180 for p in pdf.pages),'Gate PDF has no near-empty spillovers: '+file)
        check((root/'output/pdf'/file).read_bytes()==(root/'site/downloads'/file).read_bytes(),'Gate PDF download matches output: '+file)
        if 'independent' in file:check('public class SessionAudit' not in text and 'Deciding property:' not in text,'Learner packet omits complete writing solution and reasoning keys.')
        else:check(all(i['id'] in text for i in items),'Assessor packet includes all 126 item IDs.')
    with zipfile.ZipFile(root/'site/downloads/java-practice.zip') as z:
        for p in (root/'java/gate').rglob('*'):
            if p.is_file():check(z.read(p.relative_to(root/'java').as_posix())==p.read_bytes(),'Gate Java archive is current: '+p.name)
    with zipfile.ZipFile(root/'site/downloads/java-marathon-offline.zip') as z:
        for name in ['assets/gate-lab.js','downloads/block-1-independent-gate.pdf','downloads/block-1-assessor-guide.pdf','downloads/block-1-reasoning-bank.md']:check(z.read(name)==(root/'site'/name).read_bytes(),'Gate offline asset is current: '+name)
    check((root/'.git').exists()==root_had_git,'Gate verification does not initialise the shared course repository.')

