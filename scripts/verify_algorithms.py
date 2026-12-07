"""Unit 21: independently derived bounded contracts and delivery checks."""
from pathlib import Path
import json
import math
import subprocess
import zipfile
from pypdf import PdfReader

PASS='PASS: all 12 bounded algorithm groups match.\nNow explain your state, loops, exits and a fresh rule.'

def expanded_probe():
    primes=[True]*10001;primes[0]=primes[1]=False
    for factor in range(2,101):
        if primes[factor]:
            for value in range(factor*factor,10001,factor):primes[value]=False
    prime_bits=''.join('1' if p else '0' for p in primes)
    pairs=[]
    for rows in range(7):
        for seats in range(7):
            for target in range(1,37):
                candidates=[(row,target//row) for row in range(1,rows+1) if target%row==0 and 1<=target//row<=seats]
                pairs.append('none' if not candidates else ','.join(map(str,candidates[0])))
    gcds=','.join(str(math.gcd(a,b)) for a in range(41) for b in range(41))
    factorials=','.join(str(math.factorial(v)) for v in range(13))
    return '''public class ExpandedAlgorithms {
    static void expect(Object actual,Object expected,String label) {
        if (!expected.equals(actual)) throw new AssertionError(label+": "+actual+" != "+expected);
    }
    public static void main(String[] args) {
        for(int n=0;n<=1000;n++) expect(AlgorithmTasks.sumThrough(n),n*(n+1)/2,"sum "+n);
        int[] values={-1000,-3,0,7,1000};
        for(int a:values)for(int b:values)for(int c:values) {
            expect(AlgorithmTasks.minimumOfThree(a,b,c),Math.min(a,Math.min(b,c)),"minimum");
            expect(AlgorithmTasks.maximumOfThree(a,b,c),Math.max(a,Math.max(b,c)),"maximum");
        }
        for(int n=1;n<=60;n++) {
            String label=n%12==0?"FourSix":n%4==0?"Four":n%6==0?"Six":Integer.toString(n);
            expect(AlgorithmTasks.eventLabel(n),label,"label "+n);
        }
        // The oracle uses decimal text; student methods remove digits arithmetically.
        for(int n=0;n<=999999;n++) {
            String decimal=Integer.toString(n); int sum=0;
            for(int i=0;i<decimal.length();i++) sum+=decimal.charAt(i)-'0';
            expect(AlgorithmTasks.digitSum(n),sum,"digit sum "+n);
            expect(AlgorithmTasks.digitCount(n),decimal.length(),"digit count "+n);
        }
        int[] factorials={FACT};
        for(int n=0;n<=12;n++) expect(AlgorithmTasks.factorial(n),factorials[n],"factorial "+n);
        String primes="PRIMES";
        for(int n=0;n<=10000;n++) expect(AlgorithmTasks.isPrime(n),primes.charAt(n)=='1',"prime "+n);
        String[] gcds="GCDS".split(","); int at=0;
        for(int a=0;a<=40;a++)for(int b=0;b<=40;b++)
            expect(AlgorithmTasks.gcd(a,b),Integer.parseInt(gcds[at++]),"gcd "+a+","+b);
        String[] pairs="PAIRS".split(";",-1); at=0;
        for(int rows=0;rows<=6;rows++)for(int seats=0;seats<=6;seats++)for(int target=1;target<=36;target++)
            expect(AlgorithmTasks.firstPair(rows,seats,target),pairs[at++],"pair "+rows+","+seats+","+target);
        for(int n=0;n<=20;n++) {
            expect(AlgorithmTasks.bodyVisits(n,false),2*n,"sequential");
            expect(AlgorithmTasks.bodyVisits(n,true),n*n,"nested");
        }
        System.out.println("PASS: expanded bounded contracts match.");
    }
}'''.replace('FACT',factorials).replace('PRIMES',prime_bits).replace('GCDS',gcds).replace('PAIRS',';'.join(pairs))

def verify_algorithms(source,run_folder,javac,java,qa,check):
    root=Path(__file__).resolve().parents[1]
    data=json.loads((root/'content/lessons/algorithm-practice.json').read_text(encoding='utf-8'))
    files={name:source('examples/'+name+'.java') for name in ['ScanSummary','CompareValues','RuleLabels','DigitWalk','FactorialSteps','PrimeSteps','GcdSteps','StairPattern','PairSearch','BreakTargets','SequentialWork','NestedWork']}
    examples=[('CompareValues','Minimum: -8\nMaximum: -2\nAfter swap: -2,-8'),('RuleLabels','\n'.join('FizzBuzz' if n%15==0 else 'Fizz' if n%3==0 else 'Buzz' if n%5==0 else str(n) for n in range(1,16))),('DigitWalk','Digit: 0\nDigit: 7\nDigit: 0\nDigit: 9\nOriginal: 9070\nSum: 16\nDigits: 4'),('FactorialSteps','1\n120\n479001600'),('PrimeSteps','false\ntrue\nfalse\ntrue'),('GcdSteps','6\n12\n1\n0'),('StairPattern','#\n##\n###\n####'),('PairSearch','2,3\nnone\nAfter search'),('BreakTargets','Switch at 1,1\nAfter switch\nSearch stops at 1,2\nAfter search')]
    for name,expected in examples:run_folder('algorithm-example-'+name,{name+'.java':files[name]},name,expected)
    for name in ['SequentialWork','NestedWork']:
        for n in [0,1,3,6,10,20]:
            visits=2*n if name=='SequentialWork' else n*n
            tests=2*(n+1) if name=='SequentialWork' else (n+1)**2
            run_folder('algorithm-count-'+name+'-'+str(n),{name+'.java':files[name].replace('limit = 3','limit = '+str(n))},name,f'Body visits: {visits}\nCondition tests: {tests}')
    run_folder('algorithm-digit-zero',{'DigitWalk.java':files['DigitWalk'].replace('original = 9070','original = 0')},'DigitWalk','Digit: 0\nOriginal: 0\nSum: 0\nDigits: 1')
    run_folder('algorithm-unlabelled',{'PairSearch.java':files['PairSearch'].replace('break search;','break;')},'PairSearch','3,2\nnone\nAfter search')
    for name,stdin,expected in [
        ('fraction','3\n250\n500\n751\n','Records (1-5):\n'+'Points (0-1000):\n'*3+'Total: 1501\nAt least 500: 2\nAverage: 500.33'),
        ('zero','1\n0\n','Records (1-5):\nPoints (0-1000):\nTotal: 0\nAt least 500: 0\nAverage: 0.00'),
        ('cap','5\n1000\n1000\n1000\n1000\n1000\n','Records (1-5):\n'+'Points (0-1000):\n'*5+'Total: 5000\nAt least 500: 5\nAverage: 1000.00'),
        ('records-low','0\n','Records (1-5):\nRecords must be 1 to 5'),
        ('records-high','6\n','Records (1-5):\nRecords must be 1 to 5'),
        ('points-low','2\n-1\nunread\n','Records (1-5):\nPoints (0-1000):\nPoints must be 0 to 1000'),
        ('points-high','1\n1001\n','Records (1-5):\nPoints (0-1000):\nPoints must be 0 to 1000')]:
        run_folder('algorithm-stream-'+name,{'ScanSummary.java':files['ScanSummary']},'ScanSummary',expected,stdin=stdin)
    fixed=source('solutions/AlgorithmTasks.java');starter=source('practice/AlgorithmTasks.java');checker=source('practice/CheckAlgorithms.java')
    run_folder('algorithm-checker',{'AlgorithmTasks.java':fixed,'CheckAlgorithms.java':checker},'CheckAlgorithms',PASS)
    folder=qa/'algorithm-starter';folder.mkdir(exist_ok=True)
    (folder/'AlgorithmTasks.java').write_text(starter,encoding='utf-8')
    result=subprocess.run([javac,'--release','21','AlgorithmTasks.java'],cwd=folder,capture_output=True,text=True,timeout=30)
    check(result.returncode==0,'The method-only starter compiles without pretending it has a main program.')
    run_folder('algorithm-expanded',{'AlgorithmTasks.java':fixed,'ExpandedAlgorithms.java':expanded_probe()},'ExpandedAlgorithms','PASS: expanded bounded contracts match.')
    folder=qa/'algorithm-mutations';folder.mkdir(exist_ok=True)
    mutations=[('sum-bound',fixed.replace('value <= limit','value < limit'),1,'sumThrough'),
        ('maximum-seed',fixed.replace('int largest = first;','int largest = 0;'),3,'extreme'),
        ('overlap',fixed.replace('value % 4 == 0 && value % 6 == 0','value % 24 == 0'),4,'eventLabel'),
        ('zero-digits',fixed.replace('int count = 0;\n        do { count++; value /= 10; } while (value > 0);','int count = 0;\n        while (value > 0) { count++; value /= 10; }'),6,'digits'),
        ('product-seed',fixed.replace('int product = 1;','int product = 0;'),7,'factorial'),
        ('square',fixed.replace('divisor * divisor <= value','divisor * divisor < value'),8,'isPrime'),
        ('gcd-order',fixed.replace('int remainder = first % second;','int remainder = second % second;'),9,'gcd'),
        ('first-match',fixed.replace('break search;','break;'),10,'firstPair'),
        ('pattern-spaces',fixed.replace('System.out.print(digit);','System.out.print(digit + " ");'),11,'printStairs'),
        ('visits',fixed.replace('visits++;','visits += 2;'),12,'visits'),
        ('extra-output',fixed.replace('int total = 0;','System.out.println("extra");\n        int total = 0;'),1,'extra'),
        ('blank-output',fixed.replace('int total = 0;','System.out.println();\n        int total = 0;'),1,'GROUP PASS'),
        ('stalled',fixed.replace('int total = 0;','while (Boolean.parseBoolean("true")) {}\n        int total = 0;'),1,'did not finish within 10 seconds')]
    for label,code,group,diagnostic in mutations:
        check(code!=fixed,'Mutation changes its intended student behavior: '+label)
        (folder/'AlgorithmTasks.java').write_text(code,encoding='utf-8');(folder/'CheckAlgorithms.java').write_text(checker,encoding='utf-8')
        result=subprocess.run([javac,'--release','21','AlgorithmTasks.java','CheckAlgorithms.java'],cwd=folder,capture_output=True,text=True,timeout=30)
        check(result.returncode==0,'Algorithm checker mutation compiles: '+label)
        result=subprocess.run([java,'CheckAlgorithms'],cwd=folder,capture_output=True,text=True,timeout=15)
        check(result.returncode==1 and f'NOT YET: group {group}' in result.stdout and diagnostic in result.stdout and not result.stderr,'Checker rejects faulty '+label+' in its bounded group.')
    review=data['steps'][-1]['code']
    run_folder('algorithm-review',{'Snippet.java':'public class Snippet {public static void main(String[] args) {\n'+review+'\n}}'},'Snippet','10,6')
    changed_factor=files['FactorialSteps'].replace('static int factorial','static long factorial').replace('int product = 1','long product = 1').replace('factorial(12)','factorial(13)')
    run_folder('algorithm-long-factorial',{'FactorialSteps.java':changed_factor},'FactorialSteps','1\n120\n6227020800')
    # Start from eventLabel's original 4/6 contract to keep substitutions independent.
    changed=fixed.replace('value % 4','value % 5').replace('value % 6','value % 7').replace('FourSix','FiveSeven').replace('"Four"','"Five"').replace('"Six"','"Seven"')
    probe='public class NewLabels {public static void main(String[] args) {for(int value : new int[]{5,7,35,60,8}) System.out.println(AlgorithmTasks.eventLabel(value));}}'
    run_folder('algorithm-new-labels',{'AlgorithmTasks.java':changed,'NewLabels.java':probe},'NewLabels','Five\nSeven\nFiveSeven\nFive\n8')
    errors=[('missing-label','for(int n=0;n<2;n++) {break search;}'),('non-enclosing','search: {System.out.println(1);} for(int n=0;n<2;n++){break search;}'),('outside-loop','if(true){break;}')]
    for label,code in errors:
        (folder/'Snippet.java').write_text('public class Snippet {public static void main(String[] args) {'+code+'}}',encoding='utf-8')
        result=subprocess.run([javac,'--release','21','Snippet.java'],cwd=folder,capture_output=True,text=True,timeout=30)
        check(result.returncode!=0,'Compiler rejects invalid break target: '+label)
    record=(root/'java/practice/AlgorithmsRecord.md').read_text(encoding='utf-8')
    check(all(word in record for word in ['pseudocode','first divergent','13!','labelled','Git','help']),'Written evidence includes planning, debugging, fresh type/exit work, Git and assistance.')
    check('break search;' in fixed and 'search:' in fixed and 'for (int item' in fixed,'Reference visibly uses the required labelled search and counted loops.')
    pdf=PdfReader(root/'output/pdf'/data['pdf']);text=' '.join(p.extract_text() or '' for p in pdf.pages)
    check(all(len((p.extract_text() or '').strip())>200 for p in pdf.pages),'Algorithm notes have no near-empty spillover pages.')
    check(all(name in text for name in files) and all(word in text for word in ['AlgorithmTasks','CheckAlgorithms','AlgorithmsRecord','Teacher evidence']),'Notes include all worked sources, independent contracts and teacher evidence.')
    check(text.count('public class BreakTargets')==1,'The additional break-target source renders exactly once in the PDF.')
    check((root/'output/pdf'/data['pdf']).read_bytes()==(root/'site/downloads'/data['pdf']).read_bytes(),'Algorithm PDF download is current.')
    site=(root/'site/index.html').read_text(encoding='utf-8')
    check('window.ALGORITHMS_DATA=' in site and site.count('public class BreakTargets')==1,'Built lesson data and additional source are present once.')
    with zipfile.ZipFile(root/'site/downloads/java-practice.zip') as archive:
        for name in ['examples/'+name+'.java' for name in files]+['practice/AlgorithmTasks.java','practice/CheckAlgorithms.java','solutions/AlgorithmTasks.java','practice/AlgorithmsRecord.md']:
            check(archive.read(name)==(root/'java'/name).read_bytes(),'Java pack contains current '+name)
    with zipfile.ZipFile(root/'site/downloads/java-marathon-offline.zip') as archive:
        check(archive.read('assets/algorithm-lab.js')==(root/'web/algorithm-lab.js').read_bytes(),'Offline work-count model is current.')
        check(archive.read('downloads/'+data['pdf'])==(root/'output/pdf'/data['pdf']).read_bytes(),'Offline algorithm PDF is current.')

if __name__=='__main__':
    root=Path(__file__).resolve().parents[1];qa=root/'tmp/qa';qa.mkdir(exist_ok=True)
    javac='C:/Users/DELL/.jdks/temurin-21.0.12.1/bin/javac.exe';java='C:/Users/DELL/.jdks/temurin-21.0.12.1/bin/java.exe';checks=[]
    def check(value,message):
        assert value,message
        checks.append(message);print('PASS:',message,flush=True)
    def source(name):return (root/'java'/name).read_text(encoding='utf-8')
    def run_folder(label,files,main,expected,exit_code=0,error_contains=None,stdin=None,exact_output=False):
        folder=qa/label;folder.mkdir(exist_ok=True)
        for name,code in files.items():(folder/name).write_text(code,encoding='utf-8')
        result=subprocess.run([javac,'--release','21',*files],cwd=folder,capture_output=True,text=True,timeout=30)
        check(result.returncode==0,label+' compiles. '+result.stderr)
        result=subprocess.run([java,main],cwd=folder,capture_output=True,text=True,input=stdin,timeout=15)
        output=result.stdout if exact_output else result.stdout.strip()
        check(result.returncode==exit_code and output==expected and (error_contains in result.stderr if error_contains else not result.stderr),label+' matches output/status. '+repr(output))
    verify_algorithms(source,run_folder,javac,java,qa,check)
    print(f'PASS: {len(checks)} focused Unit 21 checks.')
