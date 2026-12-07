"""Unit 11 real execution, incorrect loops and bounded checker failures."""
import subprocess

CASES = [
    ('0\n','Total minutes:\n0'),
    ('1\n25\n','Minutes practised:\nTotal minutes:\n25'),
    ('3\n10\n20\n30\n','Minutes practised:\nMinutes practised:\nMinutes practised:\nTotal minutes:\n60'),
    ('5\n120\n120\n120\n120\n120\n','Minutes practised:\n'*5+'Total minutes:\n600'),
    ('-1\n','Check sessions'),('6\n','Check sessions'),
    ('1\n0\n','Minutes practised:\nTotal minutes:\n0'),
    ('1\n120\n','Minutes practised:\nTotal minutes:\n120'),
    ('1\n-1\n','Minutes practised:\nSkipped invalid minutes\nTotal minutes:\n0'),
    ('1\n121\n','Minutes practised:\nSkipped invalid minutes\nTotal minutes:\n0'),
    ('3\n-1\n15\n121\n','Minutes practised:\nSkipped invalid minutes\nMinutes practised:\nMinutes practised:\nSkipped invalid minutes\nTotal minutes:\n15'),
    ('2\n-5\n130\n','Minutes practised:\nSkipped invalid minutes\nMinutes practised:\nSkipped invalid minutes\nTotal minutes:\n0')
]

def verify_programs(source,run_folder):
    rounds=source('examples/CountRounds.java')
    for limit in range(5):
        output='\n'.join([str(n) for n in range(1,limit+1)]+['Finished'])
        run_folder(f'while-rounds-{limit}',{'CountRounds.java':rounds.replace('limit = 3',f'limit = {limit}')},'CountRounds',output)
    reading=source('examples/ReadingLog.java')
    for label,supplied,expected in [
        ('zero','0\n','Total pages:\n0'),('one','1\n9\n','Pages today:\nTotal pages:\n9'),
        ('many','3\n4\n0\n7\n','Pages today:\n'*3+'Total pages:\n11'),
        ('maximum','3\n100\n100\n100\n','Pages today:\n'*3+'Total pages:\n300'),
        ('negative','-1\n','Check days'),('too-many','4\n','Check days')]:
        run_folder('while-reading-'+label,{'ReadingLog.java':reading},'ReadingLog','Days to record:\n'+expected+'\nLog finished',stdin=supplied)
    for label,supplied,error in [('ended','1\n','java.util.NoSuchElementException'),('text','1\nten\n','java.lang.NumberFormatException')]:
        run_folder('while-reading-'+label,{'ReadingLog.java':reading},'ReadingLog','Days to record:\nPages today:',1,error,stdin=supplied)

    fixed=source('solutions/PracticeMinutes.java');starter=source('practice/PracticeMinutes.java');checker=source('practice/CheckPracticeMinutes.java')
    prefix='Sessions to record:\n';end='\nPractice finished'
    for index,(supplied,expected) in enumerate(CASES):
        run_folder('while-minutes-'+str(index),{'PracticeMinutes.java':fixed},'PracticeMinutes',prefix+expected+end,stdin=supplied)
    for label,supplied,expected in [
        ('trim',' +2 \n 10 \n 15 \n','Minutes practised:\nMinutes practised:\nTotal minutes:\n25'),
        ('extra-line','1\n25\n99\n','Minutes practised:\nTotal minutes:\n25'),
        ('huge-count','2147483647\n','Check sessions'),
        ('extreme-minutes','2\n-2147483648\n2147483647\n','Minutes practised:\nSkipped invalid minutes\n'*2+'Total minutes:\n0')]:
        run_folder('while-minutes-'+label,{'PracticeMinutes.java':fixed},'PracticeMinutes',prefix+expected+end,stdin=supplied)
    for label,supplied,expected,error in [
        ('bad-count','two\n',prefix.strip(),'java.lang.NumberFormatException'),
        ('bad-minutes','1\n2.5\n',prefix+'Minutes practised:','java.lang.NumberFormatException'),
        ('ended','1\n',prefix+'Minutes practised:','java.util.NoSuchElementException')]:
        run_folder('while-minutes-'+label,{'PracticeMinutes.java':fixed},'PracticeMinutes',expected,1,error,stdin=supplied)
    passed='PASS: all 12 practice minutes cases match.\nNow explain progress, skipped inputs and a fresh limit.'
    run_folder('while-minutes-checker',{'PracticeMinutes.java':fixed,'CheckPracticeMinutes.java':checker},'CheckPracticeMinutes',passed)
    reset=fixed.replace('while (session <= sessions) {','while (session <= sessions) {\n                totalMinutes = 0;')
    mutations=[
        ('starter',starter,0,'(no output)'),
        ('exclusive-count',fixed.replace('session <= sessions','session < sessions'),1,prefix+'Total minutes:\n0'+end),
        ('reset-total',reset,2,prefix+CASES[2][1].replace('60','30')+end),
        ('excluded-zero',fixed.replace('minutes >= 0','minutes > 0'),6,prefix+'Minutes practised:\nSkipped invalid minutes\nTotal minutes:\n0'+end),
        ('excluded-maximum',fixed.replace('minutes <= 120','minutes < 120'),3,prefix+('Minutes practised:\nSkipped invalid minutes\n'*5)+'Total minutes:\n0'+end),
        ('missing-skip-message',fixed.replace('System.out.println("Skipped invalid minutes");',''),8,prefix+'Minutes practised:\nTotal minutes:\n0'+end),
        ('wrong-total-operation',fixed.replace('totalMinutes + minutes','minutes'),2,prefix+CASES[2][1].replace('60','30')+end)
    ]
    for label,code,index,actual in mutations:
        supplied,expected=CASES[index]
        report=f'NOT YET: case {index+1}\nInput lines:\n{supplied.strip()}\nExpected output:\n{prefix}{expected}{end}\nYour output:\n{actual}'
        run_folder('while-checker-reject-'+label,{'PracticeMinutes.java':code,'CheckPracticeMinutes.java':checker},'CheckPracticeMinutes',report,1)
    # Missing progress must neither hang the checker nor accumulate unbounded output.
    stalled=fixed.replace('int minutes = Integer.parseInt(input.nextLine().trim());','int minutes = 10;').replace('                session = session + 1;','')
    timeout='NOT YET: case 2\nThe program did not finish within 10 seconds.\nCheck the loop condition, counter update and input reads.'
    for label,code in [('printing',stalled),('silent',stalled.replace('System.out.println("Minutes practised:");',''))]:
        run_folder('while-checker-stall-'+label,{'PracticeMinutes.java':code,'CheckPracticeMinutes.java':checker},'CheckPracticeMinutes',timeout,1)
    # A missing update around real input reaches EOF rather than an endless print.
    missing_update=fixed.replace('                session = session + 1;','')
    run_folder('while-input-no-progress',{'PracticeMinutes.java':missing_update},'PracticeMinutes',prefix+'Minutes practised:\nMinutes practised:',1,'java.util.NoSuchElementException',stdin='1\n25\n')
    changed=fixed.replace('sessions > 5','sessions > 7')
    for label,supplied,expected in [('seven','7\n1\n2\n3\n4\n5\n6\n7\n','Minutes practised:\n'*7+'Total minutes:\n28'),('eight','8\n','Check sessions'),('zero','0\n','Total minutes:\n0')]:
        run_folder('while-new-limit-'+label,{'PracticeMinutes.java':changed},'PracticeMinutes',prefix+expected+end,stdin=supplied)


def verify_fragments(lesson,snippet,compile_error,javac,java,qa,check):
    steps={s['id']:s for s in lesson['steps']}
    expected={'loops-purpose':'1\n2\n3','loops-sum':'12\n4','loops-choose':'30\n4','loops-review':'0\n3'}
    for sid,s in steps.items():
        if s.get('code') and sid!='loops-stop':snippet(sid,s['code'],expected[sid])
    snippet('while-stop-repair',steps['loops-stop']['code'].replace('System.out.println(round);','System.out.println(round);\n    round = round + 1;'),'1\n2\n3')
    for left in [0,1]:snippet('while-countdown-'+str(left),steps['loops-review']['code'].replace('left = 3',f'left = {left}'),f'0\n{left}')
    snippet('while-stored-boolean','int round = 1; boolean keepGoing = round <= 3; round = 4; System.out.println(keepGoing); System.out.println(round <= 3);','true\nfalse')
    compile_error('while-body-scope','int n = 0; while (n < 1) { int total = 1; n = n + 1; } System.out.println(total);','compiler.err.cant.resolve.location')
    compile_error('while-needs-boolean','while (1) { }','compiler.misc.inconvertible.types')
    for label,body in [('missing-update',steps['loops-stop']['code']),('empty-body','int round = 1; while (round <= 3); { round = round + 1; }'),('cached-boolean','int round = 1; boolean keepGoing = round <= 3; while (keepGoing) { round = round + 1; }')]:
        folder=qa/('while-stall-'+label);folder.mkdir(exist_ok=True)
        (folder/'Snippet.java').write_text('public class Snippet { public static void main(String[] args) { '+body+' } }',encoding='utf-8')
        result=subprocess.run([javac,'--release','21','Snippet.java'],cwd=folder,capture_output=True,text=True,timeout=30)
        check(result.returncode==0,f'Intentional {label} loop compiles before the bounded nontermination check.')
        try:
            subprocess.run([java,'Snippet'],cwd=folder,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=1,check=True)
        except subprocess.TimeoutExpired:
            check(True,f'Intentional {label} loop does not finish; the test kills it without collecting unbounded output.')
        else:raise AssertionError(f'{label} unexpectedly finished')
