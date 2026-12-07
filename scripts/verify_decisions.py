"""Execution paths, scope diagnostics and plausible mistakes for Unit 08."""


def verify_programs(source, run_folder):
    decision=source('examples/ReadingDecision.java')
    advice=source('examples/ReadingAdvice.java')
    parcel=source('solutions/ParcelDecision.java')
    starter=source('practice/ParcelDecision.java')
    checker=source('practice/CheckParcelDecision.java')
    for count,message in [(0,'Keep reading'),(9,'Keep reading'),(10,'Target met'),(20,'Target met'),(30,'Target met')]:
        run_folder(f'java-reading-decision-{count}',{'ReadingDecision.java':decision},'ReadingDecision',f'Pages read:\n{message}\nCheck finished',stdin=f'{count}\n')
    advice_cases=[(-1,'Enter zero or more pages'),(0,'Keep reading'),(9,'Keep reading'),(10,'Target met'),(19,'Target met'),(20,'Stretch target met'),(21,'Stretch target met'),(-2147483648,'Enter zero or more pages'),(2147483647,'Stretch target met')]
    for count,message in advice_cases:
        run_folder(f'java-reading-advice-{count}',{'ReadingAdvice.java':advice},'ReadingAdvice',f'Pages read:\n{message}\nCheck finished',stdin=f'{count}\n')
    run_folder('java-reading-advice-trim',{'ReadingAdvice.java':advice},'ReadingAdvice','Pages read:\nTarget met\nCheck finished',stdin=' +10 \n')
    for label,text in [('word','ten'),('range','2147483648')]:
        run_folder('java-reading-advice-'+label,{'ReadingAdvice.java':advice},'ReadingAdvice','Pages read:',1,'java.lang.NumberFormatException',stdin=text+'\n')
    run_folder('java-reading-advice-ended',{'ReadingAdvice.java':advice},'ReadingAdvice','Pages read:',1,'java.util.NoSuchElementException',stdin='')
    prefix='Weight in grams:\nDestination:\n'
    cases=[('1','local','Ready to send'),('2000','nearby','Ready to send'),('0','local','Check the weight'),('2001','nearby','Check the weight'),('500','far','Destination unavailable'),('500','Local','Destination unavailable'),('-1','far','Check the weight'),('1999','local','Ready to send'),('1','nearby','Ready to send'),('500','','Destination unavailable'),('0','far','Check the weight'),(' 500 ','local','Ready to send'),('500',' local ','Destination unavailable')]
    for index,(weight,destination,message) in enumerate(cases):
        run_folder(f'java-parcel-decision-{index}',{'ParcelDecision.java':parcel},'ParcelDecision',prefix+message+'\nCheck finished',stdin=weight+'\n'+destination+'\n')
    # Swapping the two failure branches implements the requested priority change.
    old='''if (!weightInRange) {
            System.out.println("Check the weight");
        } else if (!destinationSupported) {
            System.out.println("Destination unavailable");'''
    new='''if (!destinationSupported) {
            System.out.println("Destination unavailable");
        } else if (!weightInRange) {
            System.out.println("Check the weight");'''
    assert old in parcel
    reversed_priority=parcel.replace(old,new)
    for index,(weight,destination,message) in enumerate([('-1','far','Destination unavailable'),('0','local','Check the weight'),('1','nearby','Ready to send')]):
        run_folder(f'java-parcel-priority-change-{index}',{'ParcelDecision.java':reversed_priority},'ParcelDecision',prefix+message+'\nCheck finished',stdin=weight+'\n'+destination+'\n')
    run_folder('java-parcel-decision-checker',{'ParcelDecision.java':parcel,'CheckParcelDecision.java':checker},'CheckParcelDecision','PASS: all 7 parcel decision cases match.\nNow explain branch priority and test a fresh change.')
    moved_final=parcel.replace('System.out.println("Ready to send");','System.out.println("Ready to send");\n            System.out.println("Check finished");').replace('        System.out.println("Check finished");\n    }','    }')
    mutations=[
        ('starter',starter,0,'(no output)'),
        ('lower-exclusive',parcel.replace('>= 1','> 1'),0,prefix+'Check the weight\nCheck finished'),
        ('upper-exclusive',parcel.replace('<= 2000','< 2000'),1,prefix+'Check the weight\nCheck finished'),
        ('wrong-priority',reversed_priority,6,prefix+'Destination unavailable\nCheck finished'),
        ('independent-if',parcel.replace('} else if (!destinationSupported)', '}\n        if (!destinationSupported)'),2,prefix+'Check the weight\nReady to send\nCheck finished'),
        ('final-inside-else',moved_final,2,prefix+'Check the weight'),
        ('wrong-negation',parcel.replace('if (!weightInRange)','if (weightInRange)'),0,prefix+'Check the weight\nCheck finished')
    ]
    for label,code,index,actual in mutations:
        weight,destination,message=cases[index]
        expected=f'NOT YET: case {index+1}\nInput lines:\n{weight}\n{destination}\nExpected output:\n{prefix}{message}\nCheck finished\nYour output:\n{actual}'
        run_folder('java-decision-reject-'+label,{'ParcelDecision.java':code,'CheckParcelDecision.java':checker},'CheckParcelDecision',expected,1)


def verify_fragments(lesson, snippet, compile_error):
    expected={'decisions-if':'Target met\nCheck finished','decisions-values':'Keep reading','decisions-chain':'Stretch target met','decisions-independent':'Target met\nStretch target met','decisions-debug':'Target met\nCheck finished','decisions-review':'Booked\n0'}
    steps={s['id']:s for s in lesson['steps']}
    for sid,step in steps.items():
        if step.get('code'):snippet(sid,step['code'],expected[sid])
    snippet('if-false-continues',steps['decisions-if']['code'].replace('pagesRead = 10','pagesRead = 9'),'Check finished')
    snippet('both-paths-assign',steps['decisions-values']['code'].replace('pagesRead = 9','pagesRead = 10'),'Target met')
    for count,message in [(9,'Keep reading'),(10,'Target met'),(19,'Target met'),(20,'Stretch target met')]:
        snippet('chain-'+str(count),steps['decisions-chain']['code'].replace('pagesRead = 25',f'pagesRead = {count}'),message)
    for count,message in [(9,''),(10,'Target met'),(20,'Target met\nStretch target met')]:
        snippet('independent-'+str(count),steps['decisions-independent']['code'].replace('pagesRead = 25',f'pagesRead = {count}'),message)
    fixed=steps['decisions-debug']['code'].replace('>= 10);','>= 10)')
    snippet('empty-if-repaired-false',fixed,'Check finished')
    snippet('empty-if-repaired-true',fixed.replace('pagesRead = 9','pagesRead = 10'),'Target met\nCheck finished')
    for count,output in [(0,'Full\n0'),(2,'Booked\n1')]:
        snippet('seat-review-'+str(count),steps['decisions-review']['code'].replace('seats = 1',f'seats = {count}'),output)
    snippet('later-if-sees-update','int seats = 1; if (seats > 0) { seats = seats - 1; System.out.println("Booked"); } if (seats == 0) { System.out.println("Full"); }','Booked\nFull')
    snippet('broad-condition-first','int pagesRead = 25; if (pagesRead >= 10) { System.out.println("Target met"); } else if (pagesRead >= 20) { System.out.println("Stretch target met"); }','Target met')
    compile_error('if-needs-boolean','if (1) { System.out.println("yes"); }','compiler.misc.inconvertible.types')
    compile_error('branch-local-scope','if (true) { String message = "yes"; } System.out.println(message);','compiler.err.cant.resolve.location')
    compile_error('unassigned-false-path','int pages = 9; String message; if (pages >= 10) { message = "yes"; } System.out.println(message);','compiler.err.var.might.not.have.been.initialized')
    compile_error('redeclare-shared-result','String message; if (true) { String message = "yes"; }','compiler.err.already.defined')
    compile_error('disconnected-else','int pages = 9; if (pages >= 10); { System.out.println("yes"); } else { System.out.println("no"); }','compiler.err.else.without.if')
