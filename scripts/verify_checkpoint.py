"""Real execution of checkpoint tasks, references and misleading repairs."""
PREFIX = 'Learner name:\nQuestions available:\nPractice sessions:\n'
CASES = [
    ('Ada Okafor',11,2,'Practice plan:\nAda Okafor\n5\n1\n5.5'),
    ('Mina',12,3,'Practice plan:\nMina\n4\n0\n4.0'),
    ('Tobi',0,2,'Practice plan:\nTobi\n0\n0\n0.0'),
    ('Ada',60,6,'Practice plan:\nAda\n10\n0\n10.0'),
    ('Ada',60,1,'Practice plan:\nAda\n60\n0\n60.0'),
    ('Ada',61,2,'Check questions'), ('Ada',-1,2,'Check questions'),
    ('Ada',12,0,'Check sessions'), ('Ada',12,7,'Check sessions'),
    ('Ada',-1,0,'Check questions'),
    ('Mina',1,6,'Practice plan:\nMina\n0\n1\n0.16666666666666666'),
    ('  Tobi Ade  ',11,2,'Practice plan:\n  Tobi Ade  \n5\n1\n5.5'),
]


def verify_programs(source, run_folder):
    trace = source('examples/KitTrace.java')
    for start, output in [(14,'3\n2\n3.5\nPack extras\n16'),
                          (16,'4\n0\n4.0\nExact fit\n18'),
                          (0,'0\n0\n0.0\nExact fit\n2')]:
        run_folder('checkpoint-trace-'+str(start), {'KitTrace.java':trace.replace('supplies = 14',f'supplies = {start}')}, 'KitTrace', output)
    planner = source('solutions/PracticePlanner.java')
    starter = source('practice/PracticePlanner.java')
    checker = source('practice/CheckPracticePlanner.java')
    extras = [('Ada',59,6,'Practice plan:\nAda\n9\n5\n9.833333333333334'),
              ('',11,2,'Practice plan:\n\n5\n1\n5.5'),
              ('Ada',2147483647,2,'Check questions'),
              ('Ada',12,-2147483648,'Check sessions')]
    for index,(name,q,s,expected) in enumerate(CASES+extras):
        run_folder(f'checkpoint-planner-{index}', {'PracticePlanner.java':planner}, 'PracticePlanner',
                   PREFIX+expected+'\nPlan finished', stdin=f'{name}\n{q}\n{s}\n')
    run_folder('checkpoint-planner-trim', {'PracticePlanner.java':planner}, 'PracticePlanner',
               PREFIX+'Practice plan:\nAda\n5\n1\n5.5\nPlan finished', stdin='Ada\n +11 \n 2 \n')
    for label, supplied, expected, error in [
        ('bad-questions','Ada\neleven\n2\n','Learner name:\nQuestions available:','java.lang.NumberFormatException'),
        ('bad-sessions','Ada\n11\n2.5\n',PREFIX.strip(),'java.lang.NumberFormatException'),
        ('out-of-int','Ada\n2147483648\n2\n','Learner name:\nQuestions available:','java.lang.NumberFormatException'),
        ('ended','Ada\n11\n',PREFIX.strip(),'java.util.NoSuchElementException')]:
        run_folder('checkpoint-planner-'+label, {'PracticePlanner.java':planner}, 'PracticePlanner',expected,1,error,stdin=supplied)
    passed='PASS: all 12 practice planner cases match.\nNow explain your decisions, calculations and a fresh requirement.'
    run_folder('checkpoint-planner-checker', {'PracticePlanner.java':planner,'CheckPracticePlanner.java':checker},'CheckPracticePlanner',passed)
    reversed_priority=planner.replace('if (!questionsValid) {\n            System.out.println("Check questions");\n        } else if (!sessionsValid) {\n            System.out.println("Check sessions");', 'if (!sessionsValid) {\n            System.out.println("Check sessions");\n        } else if (!questionsValid) {\n            System.out.println("Check questions");')
    assert reversed_priority != planner
    original=CASES[0][3]
    mutations=[
        ('starter',starter,0,'(no output)'),
        ('late-cast',planner.replace('(double) questions / sessions','(double) (questions / sessions)'),0,PREFIX+original.replace('5.5','5.0')+'\nPlan finished'),
        ('wrong-remainder',planner.replace('questions % sessions','questions / sessions'),0,PREFIX+original.replace('\n5\n1\n','\n5\n5\n')+'\nPlan finished'),
        ('excluded-zero',planner.replace('questions >= 0','questions > 0'),2,PREFIX+'Check questions\nPlan finished'),
        ('excluded-sixty',planner.replace('questions <= 60','questions < 60'),3,PREFIX+'Check questions\nPlan finished'),
        ('excluded-six',planner.replace('sessions <= 6','sessions < 6'),3,PREFIX+'Check sessions\nPlan finished'),
        ('or-range',planner.replace('questions >= 0 &&','questions >= 0 ||'),5,PREFIX+'Practice plan:\nAda\n30\n1\n30.5\nPlan finished'),
        ('priority',reversed_priority,9,PREFIX+'Check sessions\nPlan finished'),
        ('missing-final',planner.replace('        System.out.println("Plan finished");',''),0,PREFIX+original),
        ('trimmed-name',planner.replace('learnerName = input.nextLine();','learnerName = input.nextLine().trim();'),11,PREFIX+'Practice plan:\nTobi Ade\n5\n1\n5.5\nPlan finished')
    ]
    for label,code,index,actual in mutations:
        name,q,s,expected=CASES[index]
        report=f'NOT YET: case {index+1}\nInput lines:\n{name}\n{q}\n{s}\nExpected output:\n{PREFIX}{expected}\nPlan finished\nYour output:\n{actual}'
        # The checker trims the display of input lines, not the name in output.
        report=report.replace('Input lines:\n  Tobi Ade  ', 'Input lines:\nTobi Ade  ')
        run_folder('checkpoint-reject-'+label, {'PracticePlanner.java':code,'CheckPracticePlanner.java':checker},'CheckPracticePlanner',report,1)
    division='            int questionsPerSession = questions / sessions;\n'
    unsafe=planner.replace(division,'').replace('        boolean questionsValid', '        int questionsPerSession = questions / sessions;\n        boolean questionsValid')
    run_folder('checkpoint-unguarded-division',{'PracticePlanner.java':unsafe,'CheckPracticePlanner.java':checker},'CheckPracticePlanner','',1,'java.lang.ArithmeticException')

    changed=planner.replace('sessions <= 6','sessions <= 8')
    for index,(q,s,expected) in enumerate([(16,8,'Practice plan:\nAda\n2\n0\n2.0'),(17,8,'Practice plan:\nAda\n2\n1\n2.125'),(18,9,'Check sessions'),(0,8,'Practice plan:\nAda\n0\n0\n0.0'),(-1,9,'Check questions')]):
        run_folder('checkpoint-new-limit-'+str(index),{'PracticePlanner.java':changed},'PracticePlanner',PREFIX+expected+'\nPlan finished',stdin=f'Ada\n{q}\n{s}\n')
    report='NOT YET: case 9\nInput lines:\nAda\n12\n7\nExpected output:\n'+PREFIX+'Check sessions\nPlan finished\nYour output:\n'+PREFIX+'Practice plan:\nAda\n1\n5\n1.7142857142857142\nPlan finished'
    run_folder('checkpoint-new-limit-old-checker',{'PracticePlanner.java':changed,'CheckPracticePlanner.java':checker},'CheckPracticePlanner',report,1)

    bug=source('practice/AccessDecision.java');fixed=source('solutions/AccessDecision.java')
    for version,code in [('bug',bug),('fixed',fixed)]:
        for count,expected in [(-1,'Check count'),(0,'Keep practising'),(4,'Keep practising'),(5,'Ready for review'),(6,'Ready for review'),(2147483647,'Ready for review')]:
            actual='Keep practising' if version=='bug' and count>=5 else expected
            run_folder(f'checkpoint-access-{version}-{count}',{'AccessDecision.java':code},'AccessDecision','Exercises completed:\n'+actual+'\nCheck finished',stdin=f'{count}\n')
    alternative=bug.replace('completed >= 0','completed < 5')
    for count,expected in [(4,'Keep practising'),(5,'Ready for review'),(-1,'Check count')]:
        run_folder('checkpoint-access-alternative-'+str(count),{'AccessDecision.java':alternative},'AccessDecision','Exercises completed:\n'+expected+'\nCheck finished',stdin=f'{count}\n')
    for count,expected in [(7,'Keep practising'),(8,'Ready for review'),(9,'Ready for review'),(-1,'Check count'),(0,'Keep practising')]:
        run_folder('checkpoint-access-new-limit-'+str(count),{'AccessDecision.java':fixed.replace('completed >= 5','completed >= 8')},'AccessDecision','Exercises completed:\n'+expected+'\nCheck finished',stdin=f'{count}\n')
    run_folder('checkpoint-access-wrong-fix',{'AccessDecision.java':bug.replace('completed >= 5','completed > 5')},'AccessDecision','Exercises completed:\nKeep practising\nCheck finished',stdin='6\n')
    for label,supplied,error in [('malformed','five\n','java.lang.NumberFormatException'),('ended','','java.util.NoSuchElementException')]:
        run_folder('checkpoint-access-'+label,{'AccessDecision.java':fixed},'AccessDecision','Exercises completed:',1,error,stdin=supplied)


def verify_fragments(lesson, snippet):
    review=next(s for s in lesson['steps'] if s['id']=='checkpoint-review')['code']
    snippet('checkpoint-review',review,'1\n16')
    snippet('checkpoint-review-new-data',review.replace('questions = 13','questions = 16'),'0\n19')
