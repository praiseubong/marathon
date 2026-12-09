"""Content consistency, link, archive, PDF and JDK 21 checks."""
from pathlib import Path
from html.parser import HTMLParser
import ast
import json
import os
import re
import shutil
import subprocess
import sys

# On a heavily loaded computer, set VERIFY_TIMEOUT_SCALE (for example 5) to stretch every time limit equally.
_TIMEOUT_SCALE=float(os.environ.get('VERIFY_TIMEOUT_SCALE','1') or 1)
if _TIMEOUT_SCALE!=1:
    _plain_run=subprocess.run
    def _scaled_run(*args,**kwargs):
        if kwargs.get('timeout'):kwargs['timeout']=kwargs['timeout']*_TIMEOUT_SCALE
        return _plain_run(*args,**kwargs)
    subprocess.run=_scaled_run
import zipfile
from pypdf import PdfReader
from build import render_page, teacher_notes

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT/'site'
QA = ROOT/'tmp/qa'
QA.mkdir(parents=True,exist_ok=True)
results=[]
tested_java=set()


def check(condition, message):
    if not condition: raise AssertionError(message)
    results.append(message)
    print('PASS:',message)


class Links(HTMLParser):
    def __init__(self): super().__init__(); self.paths=[]; self.routes=set(); self.ids=set()
    def handle_starttag(self,tag,attrs):
        attr=dict(attrs)
        if 'data-view' in attr:self.routes.add(attr['data-view'])
        if 'id' in attr:self.ids.add(attr['id'])
        if tag in ['a','script','link']:
            path=attr.get('href') or attr.get('src')
            if path:self.paths.append(path)


course=json.loads((ROOT/'content/course.json').read_text(encoding='utf-8'))
lesson=json.loads((ROOT/'content/lessons/variables.json').read_text(encoding='utf-8'))
foundation=json.loads((ROOT/'content/lessons/variables-foundation.json').read_text(encoding='utf-8'))
arithmetic_lesson=json.loads((ROOT/'content/lessons/arithmetic.json').read_text(encoding='utf-8'))
types_lesson=json.loads((ROOT/'content/lessons/types.json').read_text(encoding='utf-8'))
input_lesson=json.loads((ROOT/'content/lessons/input.json').read_text(encoding='utf-8'))
booleans_lesson=json.loads((ROOT/'content/lessons/booleans.json').read_text(encoding='utf-8'))
decisions_lesson=json.loads((ROOT/'content/lessons/decisions.json').read_text(encoding='utf-8'))
boundaries_lesson=json.loads((ROOT/'content/lessons/boundaries.json').read_text(encoding='utf-8'))
checkpoint_lesson=json.loads((ROOT/'content/lessons/checkpoint.json').read_text(encoding='utf-8'))
loops_lesson=json.loads((ROOT/'content/lessons/loops.json').read_text(encoding='utf-8'))
for_lesson=json.loads((ROOT/'content/lessons/for-loops.json').read_text(encoding='utf-8'))
input_loops_lesson=json.loads((ROOT/'content/lessons/input-loops.json').read_text(encoding='utf-8'))
nested_loops_lesson=json.loads((ROOT/'content/lessons/nested-loops.json').read_text(encoding='utf-8'))
debugger_lesson=json.loads((ROOT/'content/lessons/debugger.json').read_text(encoding='utf-8'))
check((SITE/'index.html').read_text(encoding='utf-8')==render_page(),'Published website matches the current lesson content and renderer.')
check((SITE/'downloads/curriculum-and-teacher-notes.md').read_text(encoding='utf-8')==teacher_notes(),'Published teacher notes match their source.')
for asset in ['missions.css','missions.js','theme.js','app.js','arithmetic.js','lesson-unit.js','boundaries-lab.js','loops-lab.js','for-lab.js','input-loop-lab.js','nested-lab.js','debugger-lab.js','method-lab.js','menu-lab.js','git-lab.js','choices-lab.js','primitive-lab.js','algorithm-lab.js','remote-lab.js','gate-lab.js','style.css','favicon.svg']:
    check((ROOT/'web'/asset).read_bytes()==(SITE/'assets'/asset).read_bytes(),f'Published {asset} matches the tested source.')
check(all(sum(b['hours'])==120 for b in course['blocks']) and sum(sum(b['hours']) for b in course['blocks'])==480,'Stage 1 hours reconcile to four 120-hour blocks.')
links=Links();links.feed((SITE/'index.html').read_text(encoding='utf-8'))
for link in links.paths:
    if link.startswith('https://'):continue
    if link.startswith('#'):
        parts=link[1:].split('/')
        check(parts[0] in links.routes or parts[0] in links.ids,f'Navigation target exists: {link}')
        if len(parts)>1:check(parts[1] in links.ids,f'Lesson anchor exists: {link}')
    else: check((SITE/link).is_file(),f'Download or asset exists: {link}')
check(all(u.get('route','').split('/')[0] in links.routes for u in course['units'] if u.get('route')),'Published unit links point to real course views.')
check(all(u.get('route') or u['status']=='Planned' for u in course['units']),'Undelivered units are explicitly marked planned.')

# Validate the interactive trace against the statements of its actual source file.
values={}; computed=[{'line':0,'values':{},'output':''}]
def arithmetic(node):
    if isinstance(node,ast.Expression):return arithmetic(node.body)
    if isinstance(node,ast.Constant) and isinstance(node.value,int):return node.value
    if isinstance(node,ast.Name):return values[node.id]
    if isinstance(node,ast.BinOp) and isinstance(node.op,(ast.Add,ast.Sub)):
        left,right=arithmetic(node.left),arithmetic(node.right)
        return left+right if isinstance(node.op,ast.Add) else left-right
    raise AssertionError('Unexpected expression in trace source')
for number,line in enumerate((ROOT/'java/examples/BookCounter.java').read_text().splitlines(),1):
    statement=line.strip()
    match=re.fullmatch(r'(?:int )?(\w+) = ([\w +\-]+);',statement)
    output=re.fullmatch(r'System.out.println\((\w+)\);',statement)
    if match:
        values[match[1]]=arithmetic(ast.parse(match[2],mode='eval'))
        computed.append({'line':number,'values':dict(values),'output':''})
    elif output:computed.append({'line':number,'values':dict(values),'output':str(values[output[1]])})
check(computed==[{k:s[k] for k in ['line','values','output']} for s in lesson['trace']],'Every interactive trace state agrees with the Java source.')

jdk=Path(os.environ.get('JAVA_HOME',''))
if not (jdk/'bin/javac.exe').exists():
    candidates=list((Path.home()/'.jdks').glob('*21*/bin/javac.exe'))
    jdk=candidates[0].parents[1] if candidates else Path('')
javac=str(jdk/'bin/javac.exe') if (jdk/'bin/javac.exe').exists() else shutil.which('javac')
java=str(jdk/'bin/java.exe') if (jdk/'bin/java.exe').exists() else shutil.which('java')
assert javac and java,'Install JDK 21 before verifying Java.'
runtime=subprocess.run([java,'-version'],capture_output=True,text=True).stderr.strip()
check('version "21.' in runtime,'Runtime is JDK 21: '+runtime.splitlines()[0])
def source(relative):
    tested_java.add(relative)
    return (ROOT/'java'/relative).read_text(encoding='utf-8')

def run_folder(label,files,main,expected,exit_code=0,error_contains=None,stdin=None,exact_output=False,output_contains=None):
    folder=QA/label;folder.mkdir(exist_ok=True)
    for name,content in files.items():(folder/name).write_text(content,encoding='utf-8')
    compiled=subprocess.run([javac,'--release','21',*files.keys()],cwd=folder,capture_output=True,text=True,timeout=120)
    check(compiled.returncode==0,f'{label} compiles for Java 21. '+compiled.stderr)
    ran=subprocess.run([java,main],cwd=folder,capture_output=True,text=True,input=stdin,timeout=60)
    output=ran.stdout if exact_output else ran.stdout.strip()
    check(ran.returncode==exit_code and (expected is None or output==expected) and (output_contains in output if output_contains else True) and (error_contains in ran.stderr if error_contains else not ran.stderr),f'{label} produces the required result and exit status.')
example=source('examples/BookCounter.java')
hello=source('examples/HelloJava.java')
solution=source('solutions/ReadingTracker.java')
helper=source('practice/CheckPractice.java')
starter=source('practice/ReadingTracker.java')
run_folder('java-example',{'BookCounter.java':example},'BookCounter','5')
run_folder('java-hello',{'HelloJava.java':hello},'HelloJava','Hello, Java!')
quiz_example=source('examples/QuizScore.java')
quiz_solution=source('solutions/QuizPractice.java')
run_folder('java-quiz-example',{'QuizScore.java':quiz_example},'QuizScore','0\n1\n2')
run_folder('java-quiz-example-change',{'QuizScore.java':quiz_example.replace('score = 0','score = 5')},'QuizScore','5\n6\n7')
run_folder('java-quiz-independent',{'QuizPractice.java':quiz_solution},'QuizPractice','5\n7')
run_folder('java-quiz-independent-change',{'QuizPractice.java':quiz_solution.replace('score = 3','score = 10')},'QuizPractice','12\n14')
run_folder('java-quiz-starter',{'QuizPractice.java':source('practice/QuizPractice.java')},'QuizPractice','')
run_folder('java-solution',{'ReadingTracker.java':solution,'CheckPractice.java':helper},'CheckPractice','PASS: all three outputs match.\nNow explain why the middle value stays 17.')
run_folder('java-variation',{'ReadingTracker.java':solution.replace('totalPages = 24','totalPages = 30')},'ReadingTracker','23\n23\n21')
run_folder('java-starter',{'ReadingTracker.java':starter,'CheckPractice.java':helper},'CheckPractice','NOT YET. Expected three lines:\n17\n17\n15\nYour output:\n(no output)\nTrace pagesLeft before and after each assignment.',1)
wrong_solution='pagesLeft = 1;'.join(solution.rsplit('pagesLeft = totalPages - pagesRead;',1))
run_folder('java-checker-wrong-result',{'ReadingTracker.java':wrong_solution,'CheckPractice.java':helper},'CheckPractice','NOT YET. Expected three lines:\n17\n17\n15\nYour output:\n17\n17\n1\nTrace pagesLeft before and after each assignment.',1)
pencils=source('examples/PencilBags.java')
bracelets=source('solutions/BraceletPlanner.java')
bracelet_starter=source('practice/BraceletPlanner.java')
bracelet_checker=source('practice/CheckBracelets.java')
for count,expected in [(17,'3\n2'),(20,'4\n0'),(3,'0\n3'),(0,'0\n0'),(22,'4\n2')]:
    run_folder(f'java-pencil-bags-{count}',{'PencilBags.java':pencils.replace('pencils = 17',f'pencils = {count}')},'PencilBags',expected)
for count,expected in [(29,'4\n5'),(30,'5\n0'),(3,'0\n3'),(0,'0\n0')]:
    run_folder(f'java-bracelets-{count}',{'BraceletPlanner.java':bracelets.replace('beads = 29',f'beads = {count}')},'BraceletPlanner',expected)
run_folder('java-bracelets-changed-size',{'BraceletPlanner.java':bracelets.replace('beadsPerBracelet = 6','beadsPerBracelet = 4')},'BraceletPlanner','7\n1')
run_folder('java-bracelets-checker',{'BraceletPlanner.java':bracelets,'CheckBracelets.java':bracelet_checker},'CheckBracelets','PASS: 4 complete bracelets and 5 beads left.\nNow change the counts and explain both operators.')
run_folder('java-bracelets-starter',{'BraceletPlanner.java':bracelet_starter,'CheckBracelets.java':bracelet_checker},'CheckBracelets','NOT YET. Expected two lines:\n4\n5\nYour output:\n(no output)\nUse / for full groups and % for leftovers. Restore inputs to 29 and 6.',1)
run_folder('java-bracelets-wrong-operation',{'BraceletPlanner.java':bracelets.replace('beads / beadsPerBracelet','beads % beadsPerBracelet'),'CheckBracelets.java':bracelet_checker},'CheckBracelets','NOT YET. Expected two lines:\n4\n5\nYour output:\n5\n5\nUse / for full groups and % for leftovers. Restore inputs to 29 and 6.',1)
learning_summary=source('examples/LearningSummary.java')
reading_summary=source('solutions/ReadingSummary.java')
summary_starter=source('practice/ReadingSummary.java')
summary_checker=source('practice/CheckReadingSummary.java')
run_folder('java-learning-summary',{'LearningSummary.java':learning_summary},'LearningSummary','Ada\n3.5\ntrue')
run_folder('java-learning-summary-whole',{'LearningSummary.java':learning_summary.replace('totalPoints = 7','totalPoints = 8')},'LearningSummary','Ada\n4.0\ntrue')
run_folder('java-learning-summary-boolean',{'LearningSummary.java':learning_summary.replace('practiceComplete = true','practiceComplete = false')},'LearningSummary','Ada\n3.5\nfalse')
for pages,sessions,average in [(11,2,'5.5'),(12,2,'6.0'),(11,4,'2.75'),(0,2,'0.0')]:
    variant=reading_summary.replace('pagesRead = 11',f'pagesRead = {pages}').replace('readingSessions = 2',f'readingSessions = {sessions}')
    run_folder(f'java-reading-summary-{pages}-{sessions}',{'ReadingSummary.java':variant},'ReadingSummary',f'Mina\n{average}\nfalse')
run_folder('java-reading-summary-text-fact',{'ReadingSummary.java':reading_summary.replace('"Mina"','"Tobi"').replace('logComplete = false','logComplete = true')},'ReadingSummary','Tobi\n5.5\ntrue')
run_folder('java-summary-checker',{'ReadingSummary.java':reading_summary,'CheckReadingSummary.java':summary_checker},'CheckReadingSummary','PASS: name, fractional average and completion fact match.\nNow change the data and explain your types and conversion.')
run_folder('java-summary-starter',{'ReadingSummary.java':summary_starter,'CheckReadingSummary.java':summary_checker},'CheckReadingSummary','NOT YET. Expected three lines:\nMina\n5.5\nfalse\nYour output:\n(no output)\nCheck the types, conversion before division and output order.',1)
run_folder('java-summary-late-cast',{'ReadingSummary.java':reading_summary.replace('(double) pagesRead / readingSessions','(double) (pagesRead / readingSessions)'),'CheckReadingSummary.java':summary_checker},'CheckReadingSummary','NOT YET. Expected three lines:\nMina\n5.5\nfalse\nYour output:\nMina\n5.0\nfalse\nCheck the types, conversion before division and output order.',1)
name_echo=source('examples/NameEcho.java')
interactive_summary=source('examples/InteractiveReadingSummary.java')
basket=source('solutions/BasketPlanner.java')
basket_starter=source('practice/BasketPlanner.java')
basket_checker=source('practice/CheckBasketPlanner.java')
run_folder('java-name-echo',{'NameEcho.java':name_echo},'NameEcho','Reader name:\nAda Okafor\n',stdin='Ada Okafor\n',exact_output=True)
run_folder('java-name-echo-empty',{'NameEcho.java':name_echo},'NameEcho','Reader name:\n\n',stdin='\n',exact_output=True)
run_folder('java-name-echo-spaces',{'NameEcho.java':name_echo},'NameEcho','Reader name:\n  Tobi Ade  \n',stdin='  Tobi Ade  \n',exact_output=True)
summary_prompts='Reader name:\nPages read:\nReading sessions:\nReading summary:\n'
for label,name,pages,sessions,average in [('normal','Ada Okafor','11','2','5.5'),('whole','Tobi','12','2','6.0'),('changed','Mina','11','4','2.75'),('zero-pages','Mina','0','2','0.0'),('trim','Ada','  +11  ',' 2 ','5.5'),('zero-sessions','Ada','11','0','Infinity'),('zero-both','Ada','0','0','NaN'),('negative-pages','Ada','-3','2','-1.5')]:
    run_folder('java-input-summary-'+label,{'InteractiveReadingSummary.java':interactive_summary},'InteractiveReadingSummary',summary_prompts+name+'\n'+average,stdin=name+'\n'+pages+'\n'+sessions+'\n')
for label,bad_number in [('word','seven'),('fraction','7.5'),('blank',''),('internal-space','1 1'),('range','2147483648')]:
    run_folder('java-input-bad-'+label,{'InteractiveReadingSummary.java':interactive_summary},'InteractiveReadingSummary','Reader name:\nPages read:',1,'java.lang.NumberFormatException',stdin='Ada\n'+bad_number+'\n2\n')
run_folder('java-input-ended',{'InteractiveReadingSummary.java':interactive_summary},'InteractiveReadingSummary','Reader name:\nPages read:\nReading sessions:',1,'java.util.NoSuchElementException',stdin='Ada\n11\n')
basket_prompts='Fruit label:\nNumber of fruit:\nFruit per basket:\nBasket plan:\n'
for label,name,count,size,expected in [('normal','Red apples','17','5','3\n2'),('exact','Green pears','20','5','4\n0'),('small','Plums','3','5','0\n3'),('zero','Oranges','0','5','0\n0'),('changed','Mangoes','29','4','7\n1'),('trim','Red apples',' 17 ',' 5 ','3\n2')]:
    run_folder('java-basket-'+label,{'BasketPlanner.java':basket},'BasketPlanner',basket_prompts+name+'\n'+expected,stdin=name+'\n'+count+'\n'+size+'\n')
run_folder('java-basket-zero-size',{'BasketPlanner.java':basket},'BasketPlanner','Fruit label:\nNumber of fruit:\nFruit per basket:',1,'java.lang.ArithmeticException: / by zero',stdin='Apples\n17\n0\n')
run_folder('java-basket-checker',{'BasketPlanner.java':basket,'CheckBasketPlanner.java':basket_checker},'CheckBasketPlanner','PASS: prompts, label and basket results match.\nNow run fresh inputs and explain each read and parse.')
basket_mismatch='NOT YET. Expected output:\n'+basket_prompts+'Red apples\n3\n2\nYour output:\n'
run_folder('java-basket-starter',{'BasketPlanner.java':basket_starter,'CheckBasketPlanner.java':basket_checker},'CheckBasketPlanner',basket_mismatch+'(no output)\nCheck prompt order, parsing and the two calculations.',1)
run_folder('java-basket-wrong',{'BasketPlanner.java':basket.replace('fruitCount / fruitPerBasket','fruitCount % fruitPerBasket'),'CheckBasketPlanner.java':basket_checker},'CheckBasketPlanner',basket_mismatch+basket_prompts+'Red apples\n2\n2\nCheck prompt order, parsing and the two calculations.',1)
from verify_booleans import verify_programs, verify_fragments
verify_programs(source, run_folder)
from verify_decisions import verify_programs as verify_decision_programs, verify_fragments as verify_decision_fragments
verify_decision_programs(source, run_folder)
from verify_boundaries import verify_programs as verify_boundary_programs, verify_fragments as verify_boundary_fragments
verify_boundary_programs(source, run_folder, boundaries_lesson, check)
from verify_checkpoint import verify_programs as verify_checkpoint_programs, verify_fragments as verify_checkpoint_fragments
verify_checkpoint_programs(source, run_folder)
from verify_loops import verify_programs as verify_loop_programs, verify_fragments as verify_loop_fragments
verify_loop_programs(source, run_folder)
from verify_for import verify_programs as verify_for_programs, verify_fragments as verify_for_fragments
verify_for_programs(source, run_folder)
from verify_input_loops import verify_programs as verify_input_loop_programs, verify_fragments as verify_input_loop_fragments
verify_input_loop_programs(source, run_folder)
from verify_nested_loops import verify_programs as verify_nested_programs, verify_fragments as verify_nested_fragments
verify_nested_programs(source, run_folder)
from verify_debugger import verify_programs as verify_debugger_programs, verify_fragments as verify_debugger_fragments
verify_debugger_programs(source, run_folder)
from verify_methods import verify_programs as verify_methods_programs, verify_fragments as verify_methods_fragments
verify_methods_programs(source, run_folder)
from verify_console import verify_programs as verify_console_programs, verify_fragments as verify_console_fragments
verify_console_programs(source, run_folder)
from verify_git import verify_git
verify_git(source,run_folder,javac,java,QA,check)
from verify_choices import verify_choices
verify_choices(source,run_folder,javac,java,QA,check)
from verify_primitive_output import verify_primitive_output
verify_primitive_output(source,run_folder,javac,java,QA,check)
from verify_algorithms import verify_algorithms
verify_algorithms(source,run_folder,javac,java,QA,check)
from verify_sharing import verify_sharing
verify_sharing(source,run_folder,javac,java,QA,check)
from verify_gate import verify_gate
verify_gate(source,run_folder,javac,java,QA,check)
from verify_foundations import verify_foundations, verify_builds, verify_plan, verify_depth, verify_practice
verify_foundations(source,run_folder,javac,java,QA,check,ROOT)
_day_tests=subprocess.run([sys.executable,str(ROOT/'scripts/verify_day_tests.py')],capture_output=True,text=True,timeout=1800)
for _line in _day_tests.stdout.splitlines():
    if _line.startswith(('PASS: ','FAIL: ')):check(_line.startswith('PASS: '),'Day tests: '+_line[6:])
if _day_tests.returncode:print(_day_tests.stderr[-3000:])
check(_day_tests.returncode==0,'Every end-of-day written test is complete and its Java answers are correct.')
verify_builds(source,run_folder,javac,java,QA,check,ROOT)
verify_plan(check,ROOT)
verify_depth(check,ROOT,javac,java,QA)
verify_practice(check,ROOT)
from verify_missions import verify_missions
verify_missions(source,javac,java,QA,check,ROOT)
actual_java={p.relative_to(ROOT/'java').as_posix() for p in (ROOT/'java').rglob('*.java')}
check(actual_java==tested_java,f'Every standalone Java source is exercised: {len(tested_java)} of {len(actual_java)} files. Untested: {sorted(actual_java-tested_java)}')

# Compile short lesson fragments inside main, including intentional compiler errors.
def wrapped(body):
    return 'public class Snippet { public static void main(String[] args) {\n'+body+'\n} }'

def snippet(label,body,expected,stdin=None):
    run_folder('snippet-'+label,{'Snippet.java':wrapped(body)},'Snippet',expected,stdin=stdin)

steps={s['id']:s for s in foundation['steps']}
snippet('declare',steps['create']['code'],'')
snippet('read-value',steps['read-value']['code'],'0')
snippet('print-name',steps['read-value']['code'].replace('println(score)','println("score")'),'score')
snippet('replace',steps['replace']['code'],'2')
snippet('increase','int score = 4;\n'+steps['increase']['code']+'\nSystem.out.println(score);','5')
snippet('reset-versus-increase','int score = 8; score = 1; System.out.println(score);\nscore = 8; '+steps['increase']['code']+' System.out.println(score);','1\n9')
snippet('guided','int totalPages = 12; int pagesRead = 4; int pagesLeft = totalPages - pagesRead; System.out.println(pagesLeft);','8')
snippet('copy-value',lesson['questions'][1]['prompt'].split(' What value')[0]+' System.out.println(b);','4')
snippet('review',lesson['review']['code'],lesson['review']['answer'].replace(',','\n'))
arithmetic_outputs={'arithmetic-purpose':'12','arithmetic-order':'14','arithmetic-divide':'3','arithmetic-remainder':'2','arithmetic-review':'6\n2'}
for step in arithmetic_lesson['steps']:
    if step.get('code'):snippet(step['id'],step['code'],arithmetic_outputs[step['id']])
snippet('precedence-variations','System.out.println((2 + 3) * 4); System.out.println(20 - 6 - 2); System.out.println(18 / 4 * 2); System.out.println(18 / (4 * 2));','20\n12\n8\n2')
snippet('integer-truncation','System.out.println(19 / 5); System.out.println(-17 / 5);','3\n-3')
types_outputs={'types-values':'2\n3.5','types-text':'Ada\ntrue','types-names':'7','types-division':'3.0\n3.5','types-casts':'7\n-7\n7.9','types-limits':'-2147483648\n0.30000000000000004','types-review':'4.0\n4.5'}
for step in types_lesson['steps']:
    if step.get('code'):snippet(step['id'],step['code'],types_outputs[step['id']])
snippet('widening-and-cast-position','int count = 7; double copiedCount = count; System.out.println(copiedCount); System.out.println((double) (7 / 2)); System.out.println((double) 7 / 2); System.out.println(7 / 2.0); System.out.println(count);','7.0\n3.0\n3.5\n3.5\n7')
input_examples={'input-lines':('Ada Okafor\n','Reader name:\nAda Okafor'),'input-numbers':(' 11 \n','Pages read:\n11'),'input-review':('9\n2\n','4\n4.5')}
for step in input_lesson['steps']:
    if step.get('code'):
        supplied,expected=input_examples[step['id']]
        snippet(step['id'],'java.util.Scanner input = new java.util.Scanner(System.in);\n'+step['code'],expected,stdin=supplied)
for operation in ['/', '%']:
    run_folder('runtime-zero-'+('division' if operation=='/' else 'remainder'),{'Snippet.java':wrapped(f'int items = 17; int groupSize = 0; System.out.println(items {operation} groupSize);')},'Snippet','',1,'java.lang.ArithmeticException: / by zero')

def compile_error(label,body,diagnostic):
    folder=QA/('invalid-'+label);folder.mkdir(exist_ok=True)
    (folder/'Snippet.java').write_text(wrapped(body),encoding='utf-8')
    compiled=subprocess.run([javac,'-XDrawDiagnostics','--release','21','Snippet.java'],cwd=folder,capture_output=True,text=True,timeout=120)
    check(compiled.returncode!=0 and diagnostic in compiled.stderr,f'Intentional {label} example is rejected for the expected reason: {diagnostic}.')

uninitialised=lesson['questions'][2]['prompt'].removeprefix('Inside main: ').split(' What happens?')[0]
compile_error('uninitialised-read',uninitialised,'compiler.err.var.might.not.have.been.initialized')
compile_error('duplicate-declaration',steps['create']['code']+'\nint score = 2;','compiler.err.already.defined')
compile_error('literal-assignment','int score = 0;\n'+lesson['questions'][0]['options'][2],'compiler.err.unexpected.type')
compile_error('missing-semicolon','int score = 0\nSystem.out.println(score);','compiler.err.expected')
compile_error('fraction-to-int','int averagePoints = 3.5;','compiler.misc.possible.loss.of.precision')
compile_error('narrow-without-cast','double averagePoints = 7.9; int wholePoints = averagePoints;','compiler.misc.possible.loss.of.precision')
compile_error('text-to-boolean','boolean submitted = "true";','compiler.misc.inconvertible.types')
compile_error('text-to-int','int count = "7";','compiler.misc.inconvertible.types')
compile_error('name-case','int totalPoints = 7; System.out.println(totalpoints);','compiler.err.cant.resolve.location')
compile_error('lowercase-string','string learnerName = "Ada";','compiler.err.cant.resolve.location')
compile_error('missing-scanner-import','Scanner input = new Scanner(System.in);','compiler.err.cant.resolve.location')
verify_fragments(booleans_lesson, snippet, run_folder, wrapped, compile_error)
verify_decision_fragments(decisions_lesson, snippet, compile_error)
verify_boundary_fragments(boundaries_lesson, snippet)
verify_checkpoint_fragments(checkpoint_lesson, snippet)
verify_loop_fragments(loops_lesson,snippet,compile_error,javac,java,QA,check)
verify_for_fragments(for_lesson,snippet,compile_error,javac,java,QA,check)
verify_input_loop_fragments(input_loops_lesson,snippet,compile_error,javac,java,QA,check)
verify_nested_fragments(nested_loops_lesson,snippet,compile_error,javac,java,QA,check)
verify_debugger_fragments(debugger_lesson,snippet)
methods_lesson=json.loads((ROOT/'content/lessons/methods.json').read_text(encoding='utf-8'))
verify_methods_fragments(methods_lesson,run_folder,javac,QA,check)
console_lesson=json.loads((ROOT/'content/lessons/console-integration.json').read_text(encoding='utf-8'))
verify_console_fragments(console_lesson,run_folder,javac,java,QA,check)
from verify_debugger_session import verify_sessions
verify_sessions(javac,java,QA,check,debugger_lesson)

reader=PdfReader(ROOT/'output/pdf/variables-and-assignment-revised.pdf')
texts=[p.extract_text() or '' for p in reader.pages]
check(all(len(t.strip())>100 for t in texts),'PDF has no empty or near-empty pages.')
check('BookCounter' in '\n'.join(texts) and 'Hints and reference notes' in '\n'.join(texts),'PDF includes runnable example and reference notes.')
pdf_text=re.sub(r'\s+',' ','\n'.join(texts))
check('QuizScore' in pdf_text and 'Why does a program need a variable?' in pdf_text,'PDF includes the purpose-first introduction and one-variable program.')
arithmetic_pdf=PdfReader(ROOT/'output/pdf/arithmetic-and-integer-division.pdf')
arithmetic_text=' '.join(page.extract_text() or '' for page in arithmetic_pdf.pages)
types_pdf=PdfReader(ROOT/'output/pdf'/types_lesson['pdf'])
types_text=re.sub(r'\s+',' ',' '.join(page.extract_text() or '' for page in types_pdf.pages))
input_pdf=PdfReader(ROOT/'output/pdf'/input_lesson['pdf'])
input_text=re.sub(r'\s+',' ',' '.join(page.extract_text() or '' for page in input_pdf.pages))
booleans_pdf=PdfReader(ROOT/'output/pdf'/booleans_lesson['pdf'])
booleans_text=re.sub(r'\s+',' ',' '.join(page.extract_text() or '' for page in booleans_pdf.pages))
check(all(len((page.extract_text() or '').strip())>200 for page in booleans_pdf.pages),'Comparisons PDF has no empty or near-empty pages.')
check(all(text in booleans_text for text in ['ReadingRules','ParcelCheck','short-circuit','equals','Teacher evidence and recovery']),'Comparisons PDF includes its programs, evaluation rules and teacher guidance.')
decisions_pdf=PdfReader(ROOT/'output/pdf'/decisions_lesson['pdf'])
decisions_text=re.sub(r'\s+',' ',' '.join(page.extract_text() or '' for page in decisions_pdf.pages))
check(all(len((page.extract_text() or '').strip())>200 for page in decisions_pdf.pages),'Decisions PDF has no empty or near-empty pages.')
check(all(text in decisions_text for text in ['ReadingDecision','ReadingAdvice','ParcelDecision','scope','empty statement','Teacher evidence and recovery']),'Decisions PDF includes its runnable programs, structural pitfalls and teacher guidance.')
boundaries_pdf=PdfReader(ROOT/'output/pdf'/boundaries_lesson['pdf'])
boundaries_text=re.sub(r'\s+',' ',' '.join(page.extract_text() or '' for page in boundaries_pdf.pages))
check(all(len((page.extract_text() or '').strip())>200 for page in boundaries_pdf.pages),'Debugging PDF has no empty or near-empty pages.')
check(all(text in boundaries_text for text in ['ReadingBoundaryBug','ReadingBoundaryFixed','WorkshopBooking','CheckWorkshopBooking','DebuggingNotes.md','regression testing','maximum of 4','Teacher evidence and recovery']),'Debugging PDF includes the fault, repair instructions, independent task, checker, evidence record and teacher guidance.')
checkpoint_pdf=PdfReader(ROOT/'output/pdf'/checkpoint_lesson['pdf'])
checkpoint_text=re.sub(r'\s+',' ',' '.join(page.extract_text() or '' for page in checkpoint_pdf.pages))
check(all(len((page.extract_text() or '').strip())>200 for page in checkpoint_pdf.pages),'Checkpoint PDF has no empty or near-empty pages.')
check(all(text in checkpoint_text for text in ['KitTrace','PracticePlanner','AccessDecision','CheckpointRecord.md','Not yet','With support','Independent','Retained','maximum number of practice sessions from 6 to 8','does not unlock advanced material']),'Checkpoint PDF contains all tasks, evidence levels, changed requirements and completion limits.')
check(all(len((page.extract_text() or '').strip())>200 for page in input_pdf.pages),'Input PDF has no empty or near-empty pages.')
check(all(text in input_text for text in ['NameEcho','InteractiveReadingSummary','BasketPlanner','NumberFormatException','NoSuchElementException','Infinity','Teacher evidence and recovery']),'Input PDF includes its programs, input failure explanations and teacher guidance.')
check(all(len((page.extract_text() or '').strip())>200 for page in types_pdf.pages),'Types PDF has no empty or near-empty pages.')
check(all(text in types_text for text in ['LearningSummary','ReadingSummary','Independent-task hints and reference','floating-point','Teacher evidence and recovery']),'Types PDF includes its complete programs, precision explanation and teacher/reference material.')
check(all(len((page.extract_text() or '').strip())>100 for page in arithmetic_pdf.pages),'Arithmetic PDF has no empty or near-empty pages.')
check(all(text in arithmetic_text for text in ['BraceletPlanner','PencilBags','Independent-task hints and reference','runtime error']),'Arithmetic PDF includes the worked program, independent reference and error explanation.')
loops_pdf=PdfReader(ROOT/'output/pdf'/loops_lesson['pdf'])
loops_text=re.sub(r'\s+',' ',' '.join(page.extract_text() or '' for page in loops_pdf.pages))
check(all(len((page.extract_text() or '').strip())>200 for page in loops_pdf.pages),'While PDF has no empty or near-empty pages.')
check(all(t in loops_text for t in ['CountRounds','ReadingLog','PracticeMinutes','CheckPracticeMinutes','ten seconds','accumulator','zero times','Teacher evidence and recovery']),'While PDF includes complete programs, loop reasoning, checker instructions and teacher guidance.')
check((ROOT/'output/pdf'/loops_lesson['pdf']).read_bytes()==(SITE/'downloads'/loops_lesson['pdf']).read_bytes(),'Published while PDF matches its output file.')
for_pdf=PdfReader(ROOT/'output/pdf'/for_lesson['pdf'])
for_text=re.sub(r'\s+',' ',' '.join(page.extract_text() or '' for page in for_pdf.pages))
check(all(len((page.extract_text() or '').strip())>200 for page in for_pdf.pages),'For PDF has no empty or near-empty pages.')
check(all(t in for_text for t in ['CountRoundsFor','ReadingLogFor','SavingsPlan','CheckSavingsPlan','ten-second','scope','Teacher evidence and recovery']),'For PDF includes complete programs, scope reasoning, checker instructions and teacher guidance.')
check((ROOT/'output/pdf'/for_lesson['pdf']).read_bytes()==(SITE/'downloads'/for_lesson['pdf']).read_bytes(),'Published for PDF matches its output file.')
input_loops_pdf=PdfReader(ROOT/'output/pdf'/input_loops_lesson['pdf'])
input_loops_text=re.sub(r'\s+',' ',' '.join(page.extract_text() or '' for page in input_loops_pdf.pages))
check(all(len((page.extract_text() or '').strip())>200 for page in input_loops_pdf.pages),'Input-loops PDF has no empty or near-empty pages.')
check(all(t in input_loops_text for t in ['PagesUntilStop','ChooseTargetDo','PracticeLog','CheckPracticeLog','sentinel','do/while','Teacher evidence and recovery']),'Input-loops PDF contains full examples, stop/retry reasoning, checker instructions and teacher guidance.')
check((ROOT/'output/pdf'/input_loops_lesson['pdf']).read_bytes()==(SITE/'downloads'/input_loops_lesson['pdf']).read_bytes(),'Published input-loops PDF matches its output file.')
nested_pdf=PdfReader(ROOT/'output/pdf'/nested_loops_lesson['pdf'])
nested_text=re.sub(r'\s+',' ',' '.join(page.extract_text() or '' for page in nested_pdf.pages))
check(all(len((page.extract_text() or '').strip())>200 for page in nested_pdf.pages),'Nested-loops PDF has no empty or near-empty pages.')
check(all(t in nested_text for t in ['SeatLabels','SkipSeat','FirstFreeSeat','WorkshopSeats','CheckWorkshopSeats','continue','break','Teacher evidence and recovery']),'Nested-loops PDF contains complete examples, loop-control reasoning, the independent task and teacher guidance.')
check((ROOT/'output/pdf'/nested_loops_lesson['pdf']).read_bytes()==(SITE/'downloads'/nested_loops_lesson['pdf']).read_bytes(),'Published nested-loops PDF matches its output file.')
debugger_pdf=PdfReader(ROOT/'output/pdf'/debugger_lesson['pdf'])
debugger_text=re.sub(r'\s+',' ',' '.join(page.extract_text() or '' for page in debugger_pdf.pages))
check(all(len((page.extract_text() or '').strip())>200 for page in debugger_pdf.pages),'Debugger PDF has no empty or near-empty pages.')
check(all(t in debugger_text for t in ['DailyTotalBug','DailyTotalFixed','WeekTotals','CheckWeekTotals','DebuggerRecord','jdb','locals','Teacher evidence and recovery']),'Debugger PDF contains complete programs, real commands, independent evidence and teacher guidance.')
check((ROOT/'output/pdf'/debugger_lesson['pdf']).read_bytes()==(SITE/'downloads'/debugger_lesson['pdf']).read_bytes(),'Published debugger PDF matches its output file.')
methods_pdf=PdfReader(ROOT/'output/pdf'/methods_lesson['pdf'])
methods_text=re.sub(r'\s+',' ',' '.join(page.extract_text() or '' for page in methods_pdf.pages))
check(all(len((page.extract_text() or '').strip())>200 for page in methods_pdf.pages),'Methods PDF has no empty or near-empty pages.')
check(all(t in methods_text for t in ['MethodGreeting','MethodCopies','ReadingMethods','WorkshopCost','CheckWorkshopCost','MethodsRecord','return','Teacher evidence and recovery']),'Methods PDF contains complete examples, helper rules, independent practice and teacher guidance.')
check((ROOT/'output/pdf'/methods_lesson['pdf']).read_bytes()==(SITE/'downloads'/methods_lesson['pdf']).read_bytes(),'Published methods PDF matches its output file.')
console_pdf=PdfReader(ROOT/'output/pdf'/console_lesson['pdf'])
console_text=re.sub(r'\s+',' ',' '.join(page.extract_text() or '' for page in console_pdf.pages))
check(all(len((page.extract_text() or '').strip())>200 for page in console_pdf.pages),'Console PDF has no empty or near-empty pages.')
check(all(t in console_text for t in ['ReadingClub','WorkshopSales','CheckWorkshopSales','ConsoleProjectRecord','DebugWorkshopSales','milestone','Teacher evidence and recovery']),'Console PDF includes complete programs, milestones, the independent task, debugger commands and teacher guidance.')
check((ROOT/'output/pdf'/console_lesson['pdf']).read_bytes()==(SITE/'downloads'/console_lesson['pdf']).read_bytes(),'Published console PDF matches its output file.')
for zipname in ['java-practice.zip','java-marathon-offline.zip']:
    with zipfile.ZipFile(SITE/'downloads'/zipname) as archive:
        check(archive.testzip() is None,f'{zipname} archive integrity verified.')
        check(all(not n.startswith(('/','\\')) and '..' not in Path(n).parts for n in archive.namelist()),f'{zipname} contains safe relative paths.')
        if zipname=='java-practice.zip':
            archived_java={n for n in archive.namelist() if n.endswith('.java')}
            check(archived_java==actual_java and all(archive.read(n)==(ROOT/'java'/n).read_bytes() for n in actual_java),f'Java download contains exactly the {len(actual_java)} tested source files, with matching contents.')
            for name in ['README.md','practice/DebuggingNotes.md','practice/CheckpointRecord.md','practice/DebuggerRecord.md','practice/MethodsRecord.md','practice/ConsoleProjectRecord.md']:
                check(archive.read(name)==(ROOT/'java'/name).read_bytes(),f'Java pack includes current learner instructions: {name}.')
        if zipname.startswith('java-marathon'):
            expected_files={p.relative_to(SITE).as_posix() for p in SITE.rglob('*') if p.is_file() and p.name not in ['java-marathon-offline.zip','variables-and-assignment.pdf']}
            check(set(archive.namelist())==expected_files|{'READ-ME.txt'},'Offline pack includes every current website asset and download.')
            check(all(archive.read(n)==(SITE/n).read_bytes() for n in expected_files if n!='index.html'),'Offline assets and downloads match the current published files.')
            output=QA/'offline';output.mkdir(exist_ok=True)
            archive.extractall(output)
            offline_links=Links();offline_links.feed((output/'index.html').read_text(encoding='utf-8'))
            check(all(p.startswith(('#','https://')) or (output/p).is_file() for p in offline_links.paths),'Extracted offline pack has all local assets and download targets.')
check((ROOT/'output/pdf/variables-and-assignment-revised.pdf').read_bytes()==(SITE/'downloads/variables-and-assignment-revised.pdf').read_bytes(),'Published PDF matches the reviewed output PDF.')
check((ROOT/'output/pdf/arithmetic-and-integer-division.pdf').read_bytes()==(SITE/'downloads/arithmetic-and-integer-division.pdf').read_bytes(),'Published arithmetic PDF matches its output file.')
check((ROOT/'output/pdf'/types_lesson['pdf']).read_bytes()==(SITE/'downloads'/types_lesson['pdf']).read_bytes(),'Published types PDF matches its output file.')
check((ROOT/'output/pdf'/input_lesson['pdf']).read_bytes()==(SITE/'downloads'/input_lesson['pdf']).read_bytes(),'Published input PDF matches its output file.')
check((ROOT/'output/pdf'/booleans_lesson['pdf']).read_bytes()==(SITE/'downloads'/booleans_lesson['pdf']).read_bytes(),'Published comparisons PDF matches its output file.')
check((ROOT/'output/pdf'/decisions_lesson['pdf']).read_bytes()==(SITE/'downloads'/decisions_lesson['pdf']).read_bytes(),'Published decisions PDF matches its output file.')
check((ROOT/'output/pdf'/boundaries_lesson['pdf']).read_bytes()==(SITE/'downloads'/boundaries_lesson['pdf']).read_bytes(),'Published debugging PDF matches its output file.')
check((ROOT/'output/pdf'/checkpoint_lesson['pdf']).read_bytes()==(SITE/'downloads'/checkpoint_lesson['pdf']).read_bytes(),'Published checkpoint PDF matches its output file.')

report='# Verification\n\n'+runtime+'\n\n'+'\n'.join('- PASS: '+r for r in results)+f'\n\nPDF pages: variables {len(reader.pages)}, arithmetic {len(arithmetic_pdf.pages)}, types {len(types_pdf.pages)}, input {len(input_pdf.pages)}, comparisons {len(booleans_pdf.pages)}, decisions {len(decisions_pdf.pages)}, debugging {len(boundaries_pdf.pages)}, checkpoint {len(checkpoint_pdf.pages)}, while {len(loops_pdf.pages)}, for {len(for_pdf.pages)}, input loops {len(input_loops_pdf.pages)}, nested loops {len(nested_pdf.pages)}, debugger {len(debugger_pdf.pages)}, methods {len(methods_pdf.pages)}, console {len(console_pdf.pages)}. Browser and visual checks are recorded separately in tmp/qa/browser-results.json and TESTING.md.\n'
report=report.replace('# Verification\n\n',f'# Verification\n\nPassed {len(results)} Java/content/download checks across {len(tested_java)} standalone Java sources. Browser results are recorded separately.\n\n',1)
report += f'\nUnit 18 Git PDF pages: {len(PdfReader(ROOT/"output/pdf/save-meaningful-versions-with-git.pdf").pages)}. Unit 19 updates and choices PDF pages: {len(PdfReader(ROOT/"output/pdf/readable-updates-and-menu-choices.pdf").pages)}.\n'
(ROOT/'VERIFICATION.md').write_text(report,encoding='utf-8')
with (ROOT/'VERIFICATION.md').open('a',encoding='utf-8') as output:
    output.write(f'\nUnit 20 primitive/output PDF pages: {len(PdfReader(ROOT/"output/pdf/primitive-details-and-output-reference.pdf").pages)}.\n')
with (ROOT/'VERIFICATION.md').open('a',encoding='utf-8') as output:
    output.write(f'\nUnit 21 algorithm PDF pages: {len(PdfReader(ROOT/"output/pdf/algorithm-design-and-bounded-practice.pdf").pages)}.\n')
print(f'\n{len(results)} checks passed. PDF has {len(reader.pages)} pages.')

with (ROOT/"VERIFICATION.md").open("a",encoding="utf-8") as output:
    output.write(f"\nUnit 22 remote sharing PDF pages: {len(PdfReader(ROOT/'output/pdf/share-a-repository-with-git-remotes.pdf').pages)}.\n")
    output.write(f"\nUnit 23 learner gate PDF pages: {len(PdfReader(ROOT/'output/pdf/block-1-independent-gate.pdf').pages)}; assessor guide pages: {len(PdfReader(ROOT/'output/pdf/block-1-assessor-guide.pdf').pages)}.\n")
