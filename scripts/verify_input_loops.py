"""Independent contract, mutation and snippet checks for Unit 13."""
import subprocess

PROMPT='Minutes (-1 to finish):\n'
def output(events,count,total,prompt=PROMPT):
    # Events and expected results are specified by each test, not inferred from inputs.
    return prompt+''.join(('Check minutes\n' if event=='bad' else '')+prompt for event in events)+f'Accepted entries:\n{count}\nTotal minutes:\n{total}\nLog finished'

CASES=[
    ('-1\n',[],0,0),('0\n-1\n',['ok'],1,0),('25\n-1\n',['ok'],1,25),
    ('10\n20\n30\n-1\n',['ok']*3,3,60),('120\n-1\n',['ok'],1,120),
    ('-2\n-1\n',['bad'],0,0),('121\n-1\n',['bad'],0,0),
    ('-2\n0\n15\n121\n120\n-1\n',['bad','ok','ok','bad','ok'],3,135),
    ('-2\n999\n-1\n',['bad']*2,0,0),('0\n1\n119\n120\n-1\n',['ok']*4,4,240),
    ('5\n5\n-1\n',['ok']*2,2,10),('25\n-1\n80\n',['ok'],1,25)
]

def verify_programs(source,run_folder):
    pages=source('examples/PagesUntilStop.java')
    pp='Pages (-1 to finish):\n'
    for name,inputs,reads,count,total in [
        ('empty','-1\n',1,0,0),('zero','0\n-1\n',2,1,0),('one','7\n-1\n',2,1,7),
        ('many','4\n0\n7\n-1\n',4,3,11),('upper','100\n-1\n',2,1,100),
        ('trim',' +4 \n -1 \n',2,1,4),('trailing','4\n-1\n100\n',2,1,4),
        ('contract-cap','100\n'*100+'-1\n',101,100,10000)]:
        run_folder('until-pages-'+name,{'PagesUntilStop.java':pages},'PagesUntilStop',pp*reads+f'Entries:\n{count}\nTotal pages:\n{total}\nLog finished',stdin=inputs)
    for name,inputs,expected,error in [('text','four\n',pp.strip(),'java.lang.NumberFormatException'),('ended','4\n',(pp*2).strip(),'java.util.NoSuchElementException')]:
        run_folder('until-pages-'+name,{'PagesUntilStop.java':pages},'PagesUntilStop',expected,1,error,stdin=inputs)
    tp='Daily target (0-20):\n'
    for main in ['ChooseTarget','ChooseTargetDo']:
        code=source('examples/'+main+'.java')
        for name,inputs,bad,result in [
            ('lower','0\n',0,0),('upper','20\n',0,20),('middle','5\n',0,5),
            ('retries','-2\n21\n5\n',2,5),('minus-one','-1\n0\n',1,0),
            ('repeated-invalid','21\n21\n20\n',2,20),('extremes','-2147483648\n2147483647\n10\n',2,10),
            ('trim','  +20 \n',0,20),('trailing','5\n21\n',0,5)]:
            expected=(tp+'Check target\n')*bad+tp+f'Target:\n{result}'
            run_folder('until-'+main+'-'+name,{main+'.java':code},main,expected,stdin=inputs)
        for name,inputs,expected,error in [('text','five\n',tp.strip(),'java.lang.NumberFormatException'),('ended','-2\n',(tp+'Check target\n'+tp).strip(),'java.util.NoSuchElementException')]:
            run_folder('until-'+main+'-'+name,{main+'.java':code},main,expected,1,error,stdin=inputs)

    fixed=source('solutions/PracticeLog.java');starter=source('practice/PracticeLog.java');checker=source('practice/CheckPracticeLog.java')
    for n,(inputs,events,count,total) in enumerate(CASES):
        run_folder(f'until-log-{n}',{'PracticeLog.java':fixed},'PracticeLog',output(events,count,total),stdin=inputs)
    for name,inputs,events,count,total in [
        ('trim',' +10 \n 0 \n -1 \n',['ok']*2,2,10),
        ('extremes','-2147483648\n2147483647\n-1\n',['bad']*2,0,0),
        ('rejected-last','15\n121\n-1\n',['ok','bad'],1,15),
        ('contract-cap','120\n'*100+'-1\n',['ok']*100,100,12000)]:
        run_folder('until-log-'+name,{'PracticeLog.java':fixed},'PracticeLog',output(events,count,total),stdin=inputs)
    for name,inputs,expected,error in [
        ('text','ten\n',PROMPT.strip(),'java.lang.NumberFormatException'),
        ('fraction','2.5\n',PROMPT.strip(),'java.lang.NumberFormatException'),
        ('ended','25\n',(PROMPT*2).strip(),'java.util.NoSuchElementException'),
        ('rejected-ended','121\n',(PROMPT+'Check minutes\n'+PROMPT).strip(),'java.util.NoSuchElementException')]:
        run_folder('until-log-'+name,{'PracticeLog.java':fixed},'PracticeLog',expected,1,error,stdin=inputs)
    run_folder('until-log-checker',{'PracticeLog.java':fixed,'CheckPracticeLog.java':checker},'CheckPracticeLog','PASS: all 12 practice log cases match.\nNow explain the stop value, rejected inputs and a fresh stopping rule.')
    extra_sentinel=fixed.replace('        System.out.println("Accepted entries:");','        totalMinutes = totalMinutes + minutes;\n        System.out.println("Accepted entries:");')
    count_rejected=fixed.replace('                entries = entries + 1;\n','').replace('            System.out.println("Minutes (-1 to finish):");','            entries = entries + 1;\n            System.out.println("Minutes (-1 to finish):");')
    reset=fixed.replace('while (minutes != -1) {','while (minutes != -1) {\n            totalMinutes = 0;')
    extra_prompt=fixed.replace('        System.out.println("Accepted entries:");','        System.out.println("Minutes (-1 to finish):");\n        System.out.println("Accepted entries:");')
    for name,code,n,actual in [
        ('starter',starter,0,'(no output)'),('adds-sentinel',extra_sentinel,0,output([],0,-1)),
        ('counts-rejected',count_rejected,5,output(['bad'],1,0)),
        ('rejects-zero',fixed.replace('minutes >= 0','minutes > 0'),1,output(['bad'],0,0)),
        ('rejects-upper',fixed.replace('minutes <= 120','minutes < 120'),4,output(['bad'],0,0)),
        ('all-negative-stop',fixed.replace('minutes != -1','minutes >= 0'),5,output([],0,0)),
        ('range-or',fixed.replace('minutes >= 0 && minutes <= 120','minutes >= 0 || minutes <= 120'),5,output(['ok'],1,-2)),
        ('reset-total',reset,3,output(['ok']*3,3,30)),('extra-prompt',extra_prompt,0,PROMPT+output([],0,0))]:
        inputs,events,count,total=CASES[n]
        report=f'NOT YET: case {n+1}\nInput lines:\n{inputs.strip()}\nExpected output:\n{output(events,count,total)}\nYour output:\n{actual}'
        run_folder('until-checker-reject-'+name,{'PracticeLog.java':code,'CheckPracticeLog.java':checker},'CheckPracticeLog',report,1)
    refresh='            System.out.println("Minutes (-1 to finish):");\n            minutes = Integer.parseInt(input.nextLine().trim());'
    stalled=fixed.replace(refresh,'')
    printing=stalled.replace('        while (minutes != -1) {','        while (minutes != -1) {\n            System.out.println(minutes);')
    accepted_only=stalled.replace('                entries = entries + 1;', '                entries = entries + 1;\n'+refresh)
    for name,code,case in [('silent',stalled,2),('printing',printing,2),('rejected-path',accepted_only,6)]:
        report=f'NOT YET: case {case}\nThe program did not finish within 10 seconds.\nCheck the loop condition, counter update and input reads.'
        run_folder('until-checker-stall-'+name,{'PracticeLog.java':code,'CheckPracticeLog.java':checker},'CheckPracticeLog',report,1)
    # Any read after the sentinel violates the contract; EOF makes it observable.
    extra_read=fixed.replace('        System.out.println("Accepted entries:");','        minutes = Integer.parseInt(input.nextLine().trim());\n        System.out.println("Accepted entries:");')
    run_folder('until-read-past-stop',{'PracticeLog.java':extra_read},'PracticeLog',PROMPT.strip(),1,'java.util.NoSuchElementException',stdin='-1\n')
    changed=fixed.replace('-1','-9')
    for name,inputs,events,count,total in [('mixed','-1\n0\n15\n-9\n',['bad','ok','ok'],2,15),('empty','-9\n',[],0,0),('upper','120\n-9\n',['ok'],1,120)]:
        run_folder('until-new-stop-'+name,{'PracticeLog.java':changed},'PracticeLog',output(events,count,total,PROMPT.replace('-1','-9')),stdin=inputs)

def verify_fragments(lesson,snippet,compile_error,javac,java,qa,check):
    review=next(s['code'] for s in lesson['steps'] if s['id']=='until-review')
    snippet('until-review',review,'-1\n3')
    for value,expected in [(0,'-2\n1'),(1,'-1\n1'),(-1,'-3\n1')]:
        snippet('until-review-'+str(value),review.replace('value = 5',f'value = {value}'),expected)
    snippet('until-while-first-false','int value = 0; int attempts = 0; while (value > 0) { value = value - 2; attempts = attempts + 1; } System.out.println(value); System.out.println(attempts);','0\n0')
    snippet('until-do-assignment','int value; do { value = 5; } while (value < 0); System.out.println(value);','5')
    compile_error('until-do-body-scope','do { int target = 5; } while (target < 0);','compiler.err.cant.resolve.location')
    compile_error('until-do-missing-semicolon','int target = 5; do { target = 0; } while (target < 0) System.out.println(target);','compiler.err.expected')
    compile_error('until-first-read-needed','int target; while (target < 0) { target = 0; }','compiler.err.var.might.not.have.been.initialized')
    folder=qa/'until-stale-value';folder.mkdir(exist_ok=True)
    (folder/'Snippet.java').write_text('public class Snippet { public static void main(String[] args) { int pages = 4; while (pages != -1) { } } }',encoding='utf-8')
    compiled=subprocess.run([javac,'--release','21','Snippet.java'],cwd=folder,capture_output=True,text=True,timeout=30)
    check(compiled.returncode==0,'A sentinel loop with an unchanged data value compiles for the bounded failure demonstration.')
    try:subprocess.run([java,'Snippet'],cwd=folder,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=1,check=True)
    except subprocess.TimeoutExpired:check(True,'The stale sentinel value never reaches its stop test; the verifier kills the demonstration.')
    else:raise AssertionError('Stale sentinel loop unexpectedly finished')
