"""Java execution and mutation checks for Unit 12."""
import subprocess

PREFIX = 'Weeks to plan:\nWeekly deposit:\n'
END = '\nPlan finished'
CASES = [
    ('0\n10\n', 'Total saved:\n0'),
    ('1\n25\n', 'Week:\n1\nSaved:\n25\nTotal saved:\n25'),
    ('3\n10\n', 'Week:\n1\nSaved:\n10\nWeek:\n2\nSaved:\n20\nWeek:\n3\nSaved:\n30\nTotal saved:\n30'),
    ('5\n100\n', 'Week:\n1\nSaved:\n100\nWeek:\n2\nSaved:\n200\nWeek:\n3\nSaved:\n300\nWeek:\n4\nSaved:\n400\nWeek:\n5\nSaved:\n500\nTotal saved:\n500'),
    ('-1\n10\n', 'Check weeks'), ('6\n10\n', 'Check weeks'),
    ('2\n0\n', 'Week:\n1\nSaved:\n0\nWeek:\n2\nSaved:\n0\nTotal saved:\n0'),
    ('1\n100\n', 'Week:\n1\nSaved:\n100\nTotal saved:\n100'),
    ('2\n-1\n', 'Check deposit'), ('2\n101\n', 'Check deposit'),
    ('-1\n101\n', 'Check weeks'), ('0\n-1\n', 'Check deposit')
]


def verify_programs(source, run_folder):
    rounds=source('examples/CountRoundsFor.java')
    for limit in range(5):
        output='\n'.join([str(n) for n in range(1,limit+1)]+['Finished'])
        run_folder(f'for-rounds-{limit}',{'CountRoundsFor.java':rounds.replace('limit = 3',f'limit = {limit}')},'CountRoundsFor',output)
    reading=source('examples/ReadingLogFor.java')
    for label,supplied,expected in [
        ('zero','0\n','Total pages:\n0'),('one','1\n9\n','Pages today:\nTotal pages:\n9'),
        ('many','3\n4\n0\n7\n','Pages today:\n'*3+'Total pages:\n11'),
        ('maximum','3\n100\n100\n100\n','Pages today:\n'*3+'Total pages:\n300'),
        ('negative','-1\n','Check days'),('too-many','4\n','Check days'),
        ('trim',' +2 \n 3 \n 8 \n','Pages today:\n'*2+'Total pages:\n11')]:
        run_folder('for-reading-'+label,{'ReadingLogFor.java':reading},'ReadingLogFor','Days to record:\n'+expected+'\nLog finished',stdin=supplied)
    for label,supplied,error in [('ended','1\n','java.util.NoSuchElementException'),('text','1\nten\n','java.lang.NumberFormatException')]:
        run_folder('for-reading-'+label,{'ReadingLogFor.java':reading},'ReadingLogFor','Days to record:\nPages today:',1,error,stdin=supplied)

    fixed=source('solutions/SavingsPlan.java');starter=source('practice/SavingsPlan.java');checker=source('practice/CheckSavingsPlan.java')
    for n,(supplied,expected) in enumerate(CASES):
        run_folder(f'for-savings-{n}',{'SavingsPlan.java':fixed},'SavingsPlan',PREFIX+expected+END,stdin=supplied)
    for label,supplied,expected in [
        ('trim',' +2 \n 7 \n','Week:\n1\nSaved:\n7\nWeek:\n2\nSaved:\n14\nTotal saved:\n14'),
        ('extra','1\n25\n99\n',CASES[1][1]),
        ('max-int-weeks','2147483647\n1\n','Check weeks'),
        ('min-int-deposit','1\n-2147483648\n','Check deposit'),
        ('max-int-deposit','1\n2147483647\n','Check deposit'),
        ('both-zero','0\n0\n','Total saved:\n0')]:
        run_folder('for-savings-'+label,{'SavingsPlan.java':fixed},'SavingsPlan',PREFIX+expected+END,stdin=supplied)
    for label,supplied,expected,error in [
        ('bad-weeks','two\n10\n','Weeks to plan:','java.lang.NumberFormatException'),
        ('bad-deposit','1\n2.5\n',PREFIX.strip(),'java.lang.NumberFormatException'),
        ('ended','1\n',PREFIX.strip(),'java.util.NoSuchElementException'),
        ('invalid-still-reads','-1\n',PREFIX.strip(),'java.util.NoSuchElementException')]:
        run_folder('for-savings-'+label,{'SavingsPlan.java':fixed},'SavingsPlan',expected,1,error,stdin=supplied)
    run_folder('for-savings-checker',{'SavingsPlan.java':fixed,'CheckSavingsPlan.java':checker},'CheckSavingsPlan','PASS: all 12 savings plan cases match.\nNow explain the header order, running total and a fresh limit.')
    # Each mutation must be rejected for the expected case and complete observed output.
    reset=fixed.replace('                total = total + deposit;','                total = 0;\n                total = total + deposit;')
    double=fixed.replace('                total = total + deposit;','                week = week + 1;\n                total = total + deposit;')
    late=fixed.replace('                total = total + deposit;\n','').replace('                System.out.println(total);','                System.out.println(total);\n                total = total + deposit;')
    priority=fixed.replace('if (weeks < 0 || weeks > 5)', 'if (deposit < 0 || deposit > 100)').replace('else if (deposit < 0 || deposit > 100)', 'else if (weeks < 0 || weeks > 5)').replace('"Check weeks"','"TEMP"').replace('"Check deposit"','"Check weeks"').replace('"TEMP"','"Check deposit"')
    for label,code,n,actual in [
        ('starter',starter,0,'(no output)'),
        ('exclusive',fixed.replace('week <= weeks','week < weeks'),1,PREFIX+'Total saved:\n0'+END),
        ('double-update',double,1,PREFIX+'Week:\n2\nSaved:\n25\nTotal saved:\n25'+END),
        ('late-add',late,1,PREFIX+'Week:\n1\nSaved:\n0\nTotal saved:\n25'+END),
        ('reset-total',reset,2,PREFIX+'Week:\n1\nSaved:\n10\nWeek:\n2\nSaved:\n10\nWeek:\n3\nSaved:\n10\nTotal saved:\n10'+END),
        ('excluded-zero',fixed.replace('deposit < 0','deposit <= 0'),6,PREFIX+'Check deposit'+END),
        ('excluded-maximum',fixed.replace('deposit > 100','deposit >= 100'),3,PREFIX+'Check deposit'+END),
        ('wrong-priority',priority,10,PREFIX+'Check deposit'+END),
        ('missing-finish',fixed.replace('        System.out.println("Plan finished");',''),0,PREFIX+'Total saved:\n0'),
    ]:
        supplied,expected=CASES[n]
        report=f'NOT YET: case {n+1}\nInput lines:\n{supplied.strip()}\nExpected output:\n{PREFIX}{expected}{END}\nYour output:\n{actual}'
        run_folder('for-checker-reject-'+label,{'SavingsPlan.java':code,'CheckSavingsPlan.java':checker},'CheckSavingsPlan',report,1)
    stalled=fixed.replace('week = week + 1','week = week')
    silent=stalled.replace('                System.out.println("Week:");','').replace('                System.out.println(week);','').replace('                System.out.println("Saved:");','').replace('                System.out.println(total);','')
    timeout='NOT YET: case 2\nThe program did not finish within 10 seconds.\nCheck the loop condition, counter update and input reads.'
    for label,code in [('printing',stalled),('silent',silent)]:
        run_folder('for-checker-stall-'+label,{'SavingsPlan.java':code,'CheckSavingsPlan.java':checker},'CheckSavingsPlan',timeout,1)
    changed=fixed.replace('weeks > 5','weeks > 7')
    for label,supplied,expected in [
        ('seven','7\n3\n','Week:\n1\nSaved:\n3\nWeek:\n2\nSaved:\n6\nWeek:\n3\nSaved:\n9\nWeek:\n4\nSaved:\n12\nWeek:\n5\nSaved:\n15\nWeek:\n6\nSaved:\n18\nWeek:\n7\nSaved:\n21\nTotal saved:\n21'),
        ('eight','8\n3\n','Check weeks'),('zero','0\n3\n','Total saved:\n0')]:
        run_folder('for-new-limit-'+label,{'SavingsPlan.java':changed},'SavingsPlan',PREFIX+expected+END,stdin=supplied)
    changed_actual=PREFIX+'\n'.join(f'Week:\n{w}\nSaved:\n{w*10}' for w in range(1,7))+'\nTotal saved:\n60'+END
    run_folder('for-new-limit-old-checker',{'SavingsPlan.java':changed,'CheckSavingsPlan.java':checker},'CheckSavingsPlan','NOT YET: case 6\nInput lines:\n6\n10\nExpected output:\n'+PREFIX+'Check weeks'+END+'\nYour output:\n'+changed_actual,1)


def verify_fragments(lesson,snippet,compile_error,javac,java,qa,check):
    steps={s['id']:s for s in lesson['steps']}
    outputs={'for-purpose':'1\n2\n3','for-bounds':'0\n1\n2','for-scope':'12','for-patterns':'3\n2\n1\n2\n4\n6','for-review':'3\n9'}
    for sid,expected in outputs.items():snippet(sid,steps[sid]['code'],expected)
    for limit,expected in [(1,'1\n1'),(0,'0\n0')]:
        snippet(f'for-review-{limit}',steps['for-review']['code'].replace('limit = 5',f'limit = {limit}'),expected)
    snippet('for-zero-based-extra',steps['for-bounds']['code'].replace('position < count','position <= count'),'0\n1\n2\n3')
    snippet('for-one-based-short','for (int day = 1; day < 3; day = day + 1) { System.out.println(day); }','1\n2')
    snippet('for-even-nonendpoint','for (int even = 2; even <= 5; even = even + 2) { System.out.println(even); }','2\n4')
    snippet('for-outer-counter','int day; for (day = 1; day <= 3; day = day + 1) { } System.out.println(day);','4')
    snippet('for-empty-body','for (int n = 1; n <= 3; n = n + 1); { System.out.println("Once"); }','Once')
    compile_error('for-counter-scope','for (int n = 1; n <= 3; n = n + 1) { } System.out.println(n);','compiler.err.cant.resolve.location')
    compile_error('for-total-scope','for (int n = 1; n <= 3; n = n + 1) { int total = 0; } System.out.println(total);','compiler.err.cant.resolve.location')
    compile_error('for-nonboolean','for (int n = 0; 1; n = n + 1) { }','compiler.misc.inconvertible.types')
    compile_error('for-no-assignment','for (int n = 0; n < 3; n + 1) { }','compiler.err.not.stmt')
    compile_error('for-semicolon-counter','for (int n = 1; n <= 3; n = n + 1); { System.out.println(n); }','compiler.err.cant.resolve.location')
    # Explicit unchanged counter: bounded check prevents an accidental infinite test.
    folder=qa/'for-stall';folder.mkdir(exist_ok=True)
    (folder/'Snippet.java').write_text('public class Snippet { public static void main(String[] args) { for (int n = 1; n <= 3; n = n) { } } }',encoding='utf-8')
    result=subprocess.run([javac,'--release','21','Snippet.java'],cwd=folder,capture_output=True,text=True,timeout=30)
    check(result.returncode==0,'Intentional unchanged for counter compiles before a bounded nontermination check.')
    try:subprocess.run([java,'Snippet'],cwd=folder,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=1,check=True)
    except subprocess.TimeoutExpired:check(True,'Unchanged for counter does not finish; the test kills it without collecting output.')
    else:raise AssertionError('Unchanged for counter unexpectedly finished')
