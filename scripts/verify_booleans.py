"""Java behaviour and misconception checks for Unit 07."""


def verify_programs(source, run_folder):
    reading = source('examples/ReadingRules.java')
    parcel = source('solutions/ParcelCheck.java')
    starter = source('practice/ParcelCheck.java')
    checker = source('practice/CheckParcel.java')
    prefix = 'Pages read:\nReading sessions:\nReading checks:\n'
    cases = [
        ('10','2','true\ntrue\ntrue\ntrue'),
        ('9','2','true\ntrue\ntrue\nfalse'),
        ('11','2','true\ntrue\ntrue\ntrue'),
        ('0','2','true\ntrue\ntrue\nfalse'),
        ('10','0','true\nfalse\nfalse\nfalse'),
        ('-1','2','false\ntrue\nfalse\nfalse'),
        ('0','0','true\nfalse\nfalse\nfalse'),
        ('10','-2','true\nfalse\nfalse\nfalse'),
        (' +10 ',' 2 ','true\ntrue\ntrue\ntrue'),
        ('2147483647','1','true\ntrue\ntrue\ntrue'),
        ('2147483647','2147483647','true\ntrue\ntrue\nfalse')
    ]
    for index,(pages,sessions,answer) in enumerate(cases):
        run_folder(f'java-reading-rules-{index}', {'ReadingRules.java':reading}, 'ReadingRules', prefix+answer, stdin=pages+'\n'+sessions+'\n')
    run_folder('java-reading-rules-unparsed', {'ReadingRules.java':reading}, 'ReadingRules', 'Pages read:', 1, 'java.lang.NumberFormatException', stdin='ten\n2\n')
    run_folder('java-reading-rules-ended', {'ReadingRules.java':reading}, 'ReadingRules', 'Pages read:\nReading sessions:', 1, 'java.util.NoSuchElementException', stdin='10\n')
    prefix = 'Weight in grams:\nDestination:\nParcel checks:\n'
    cases = [
        ('1','local','true\ntrue\ntrue\nfalse'),
        ('2000','nearby','true\ntrue\ntrue\nfalse'),
        ('0','local','false\ntrue\nfalse\ntrue'),
        ('2001','nearby','false\ntrue\nfalse\ntrue'),
        ('500','far','true\nfalse\nfalse\ntrue'),
        ('500','Local','true\nfalse\nfalse\ntrue'),
        ('-1','far','false\nfalse\nfalse\ntrue'),
        ('1999','local','true\ntrue\ntrue\nfalse'),
        ('1','nearby','true\ntrue\ntrue\nfalse'),
        ('500','','true\nfalse\nfalse\ntrue'),
        (' 500 ','local','true\ntrue\ntrue\nfalse'),
        ('500',' local ','true\nfalse\nfalse\ntrue')
    ]
    for index,(weight,destination,answer) in enumerate(cases):
        run_folder(f'java-parcel-{index}', {'ParcelCheck.java':parcel}, 'ParcelCheck', prefix+answer, stdin=weight+'\n'+destination+'\n')
    changed = parcel.replace('<= 2000', '<= 1500')
    for weight,answer in [(1499,'true\ntrue\ntrue\nfalse'),(1500,'true\ntrue\ntrue\nfalse'),(1501,'false\ntrue\nfalse\ntrue')]:
        run_folder(f'java-parcel-change-{weight}', {'ParcelCheck.java':changed}, 'ParcelCheck', prefix+answer, stdin=f'{weight}\nlocal\n')
    run_folder('java-parcel-checker', {'ParcelCheck.java':parcel,'CheckParcel.java':checker}, 'CheckParcel', 'PASS: all 7 parcel cases match.\nNow explain the boundaries and test a fresh requirement.')
    # Each mutation is a plausible beginner mistake and must be rejected.
    mutations = [
        ('starter',starter,0,'(no output)'),
        ('lower-exclusive',parcel.replace('>= 1','> 1'),0,prefix+'false\ntrue\nfalse\ntrue'),
        ('upper-exclusive',parcel.replace('<= 2000','< 2000'),1,prefix+'false\ntrue\nfalse\ntrue'),
        ('or-range',parcel.replace('>= 1 &&','>= 1 ||'),2,prefix+'true\ntrue\ntrue\nfalse'),
        ('and-destination',parcel.replace('|| destination.equals','&& destination.equals'),0,prefix+'true\nfalse\nfalse\ntrue'),
        ('text-identity',parcel.replace('destination.equals("local")','destination == "local"').replace('destination.equals("nearby")','destination == "nearby"'),0,prefix+'true\nfalse\nfalse\ntrue'),
        ('or-combination',parcel.replace('weightInRange && destinationSupported','weightInRange || destinationSupported'),2,prefix+'false\ntrue\ntrue\nfalse')
    ]
    for label,code,index,actual in mutations:
        weight,destination,answer=cases[index]
        expected=f'NOT YET: case {index+1}\nInput lines:\n{weight}\n{destination}\nExpected output:\n{prefix}{answer}\nYour output:\n{actual}'
        run_folder('java-parcel-reject-'+label, {'ParcelCheck.java':code,'CheckParcel.java':checker}, 'CheckParcel', expected, 1)


def verify_fragments(lesson, snippet, run_folder, wrapped, compile_error):
    outputs = {'booleans-purpose':'true','booleans-boundaries':'false\ntrue\ntrue','booleans-store':'true\nfalse','booleans-and':'true','booleans-or-not':'true\nfalse','booleans-short-circuit':'false\ntrue','booleans-text':'true\nfalse','booleans-review':'true\nfalse'}
    for step in lesson['steps']:
        if not step.get('code'): continue
        code=step['code']
        text_case=step['id']=='booleans-text'
        if text_case:code='java.util.Scanner input = new java.util.Scanner(System.in);\n'+code
        snippet(step['id'],code,outputs[step['id']],stdin='local\n' if text_case else None)
        if text_case:
            for label,value in [('case','Local'),('space',' local'),('empty','')]:
                snippet('text-equals-'+label,code,'false\ntrue',stdin=value+'\n')
        if step['id']=='booleans-short-circuit':
            for count,answer in [(4,'true\nfalse'),(5,'false\ntrue')]:
                snippet('short-circuit-'+str(count),code.replace('baskets = 0',f'baskets = {count}'),answer)
    # Verify complete operator truth tables and all six boundary comparisons.
    for left,right in [('true','true'),('true','false'),('false','true'),('false','false')]:
        a,b=left=='true',right=='true'
        answer='\n'.join(str(v).lower() for v in [a and b,a or b,not a,a==b,a!=b])
        snippet(f'boolean-pair-{left}-{right}',f'boolean a = {left}; boolean b = {right}; System.out.println(a && b); System.out.println(a || b); System.out.println(!a); System.out.println(a == b); System.out.println(a != b);',answer)
    for count in [9,10,11]:
        answer='\n'.join(str(v).lower() for v in [count>10,count>=10,count<10,count<=10,count==10,count!=10])
        snippet(f'six-comparisons-{count}',f'int pages = {count}; System.out.println(pages > 10); System.out.println(pages >= 10); System.out.println(pages < 10); System.out.println(pages <= 10); System.out.println(pages == 10); System.out.println(pages != 10);',answer)
    for count in [-5,9,10,15,20,21,30]:
        lower,upper=count>=10,count<=20
        answer='\n'.join(str(v).lower() for v in [lower,upper,lower and upper,count<10 or count>20,not(lower and upper)])
        snippet(f'conditions-model-{count}',f'int p = {count}; boolean inRange = p >= 10 && p <= 20; System.out.println(p >= 10); System.out.println(p <= 20); System.out.println(inRange); System.out.println(p < 10 || p > 20); System.out.println(!inRange);',answer)
    snippet('boolean-grouping','boolean hasPrintedGuide = true; boolean hasOfflineCopy = false; boolean hasTime = false; System.out.println((hasPrintedGuide || hasOfflineCopy) && hasTime); System.out.println(hasPrintedGuide || hasOfflineCopy && hasTime);','false\ntrue')
    snippet('boolean-assignment-compiles','boolean accepted = true; System.out.println(accepted = false); System.out.println(accepted);','false\nfalse')
    for label,expression in [('guard-reversed','12 / baskets >= 3 && baskets > 0'),('single-and','baskets > 0 & 12 / baskets >= 3'),('single-or','baskets == 0 | 12 / baskets < 3')]:
        run_folder('runtime-'+label,{'Snippet.java':wrapped('int baskets = 0; System.out.println('+expression+');')},'Snippet','',1,'java.lang.ArithmeticException: / by zero')
    compile_error('chained-range','int p = 15; boolean valid = 10 <= p <= 20;','compiler.err.operator.cant.be.applied')
    compile_error('assignment-for-equality','int p = 10; boolean same = p = 10;','compiler.misc.inconvertible.types')
    compile_error('numeric-as-boolean','boolean valid = 1;','compiler.misc.inconvertible.types')
    compile_error('not-an-int','int p = 10; boolean valid = !p;','compiler.err.operator.cant.be.applied')
