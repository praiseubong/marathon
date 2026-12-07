"""Unit 19: real Java contracts, diagnostic failures and distribution checks."""
from pathlib import Path
import json
import re
import subprocess
import zipfile
from pypdf import PdfReader

PROMPT='Choice (1=standard, 2=student, 3=summary, 0=finish):'
PASS='PASS: helpers and all 12 ticket sequences match.\nNow explain your choices and test a fresh price rule.'

def expected(sequence, standard=6, student=4):
    output=[PROMPT]; tickets=credits=0
    for choice in sequence:
        if choice==0:
            output.append('Finished'); break
        if choice in (1,2):
            tickets+=1; credits+=standard if choice==1 else student
            output.append('First ticket' if tickets==1 else 'Another ticket')
        elif choice==3:
            output.extend([f'Tickets: {tickets}',f'Credits: {credits}'])
        else: output.append('Check choice')
        output.append(PROMPT)
    return '\n'.join(output)

def verify_choices(source, run_folder, javac, java, qa, check):
    root=Path(__file__).resolve().parents[1]
    data=json.loads((root/'content/lessons/choices.json').read_text(encoding='utf-8'))
    trace=source('examples/UpdateTrace.java')
    for start in range(11):
        run_folder('choices-update-'+str(start),{'UpdateTrace.java':trace.replace('count = 3',f'count = {start}')},'UpdateTrace',f'{start}\n{start+2}\n{start}')
    paths=source('examples/SwitchPaths.java')
    for choice, result in [(1,'First\nSecond\nFirst only'),(2,'Second\nSecond only'),(9,'Other\nOther only')]:
        run_folder('choices-path-'+str(choice),{'SwitchPaths.java':paths.replace('choice = 1',f'choice = {choice}')},'SwitchPaths',result+'\nAfter both choices')
    reading=source('examples/ReadingActions.java')
    read_prompt='Choice (1=5 pages, 2=2 pages, 3=summary, 0=finish):'
    run_folder('choices-reading',{'ReadingActions.java':reading},'ReadingActions','\n'.join([read_prompt,'Sessions: 0','Pages: 0',read_prompt,'First session',read_prompt,'Another session',read_prompt,'Sessions: 2','Pages: 7',read_prompt,'Finished']),stdin='3\n1\n2\n3\n0\n')
    fixed=source('solutions/TicketMenu.java'); starter=source('practice/TicketMenu.java')
    checker=source('practice/CheckTicketMenu.java')
    run_folder('choices-starter',{'TicketMenu.java':starter},'TicketMenu','')
    run_folder('choices-checker',{'TicketMenu.java':fixed,'CheckTicketMenu.java':checker},'CheckTicketMenu',PASS)
    for name,seq in [('zero',[0]),('summary',[3,3,0]),('standard',[1,3,0]),('student',[2,3,0]),('mixed',[1,2,3,0]),('rejection',[-1,9,3,1,2,3,0]),('extremes',[-2147483648,2147483647,1,3,0]),('cap',[1]*100+[3,0])]:
        run_folder('choices-menu-'+name,{'TicketMenu.java':fixed},'TicketMenu',expected(seq),stdin=''.join(str(c)+'\n' for c in seq))
    run_folder('choices-whitespace',{'TicketMenu.java':fixed},'TicketMenu',expected([2,3,0]),stdin=' +2 \n 3 \n 0 \n')
    run_folder('choices-no-read-past-stop',{'TicketMenu.java':fixed},'TicketMenu',expected([0]),stdin='0\nunread trailing text\n')
    changed=fixed.replace('case 1 -> 6;', 'case 1 -> 7;')
    for name,seq in [('standard',[1,3,0]),('student',[2,3,0]),('mixed',[1,2,3,0])]:
        run_folder('choices-change-'+name,{'TicketMenu.java':changed},'TicketMenu',expected(seq,7,4),stdin=''.join(str(c)+'\n' for c in seq))
    for name,inputs,error in [('text','one\n','java.lang.NumberFormatException'),('eof','','java.util.NoSuchElementException')]:
        run_folder('choices-'+name,{'TicketMenu.java':fixed},'TicketMenu',PROMPT,1,error,stdin=inputs)
    # Wrong helper results fail before the console checks.
    for name,code,message in [('price',fixed.replace('case 1 -> 6;','case 1 -> 7;'),'NOT YET: ticketPrice for 1'),('label',fixed.replace('tickets == 1','tickets == 0'),'NOT YET: ticketLabel for 0')]:
        run_folder('choices-reject-'+name,{'TicketMenu.java':code,'CheckTicketMenu.java':checker},'CheckTicketMenu',message,1)
    # Correct helpers cannot hide a faulty caller or a stalled input path.
    folder=qa/'choices-checker-mutations'; folder.mkdir(exist_ok=True)
    for name,code,diagnostic in [
        ('caller',fixed.replace('totalCredits += ticketPrice(choice);','totalCredits += 1;'),'NOT YET: case 3'),
        ('reset',fixed.replace('        while (choice != 0) {','        while (choice != 0) {\n            totalCredits = 0;'),'NOT YET: case 3'),
        ('stalled',fixed.replace('            choice = Integer.parseInt(input.nextLine().trim());',''),'did not finish within 10 seconds')]:
        (folder/'TicketMenu.java').write_text(code,encoding='utf-8');(folder/'CheckTicketMenu.java').write_text(checker,encoding='utf-8')
        result=subprocess.run([javac,'--release','21','TicketMenu.java','CheckTicketMenu.java'],cwd=folder,capture_output=True,text=True,timeout=30)
        check(result.returncode==0,'Ticket checker mutation compiles: '+name)
        result=subprocess.run([java,'CheckTicketMenu'],cwd=folder,capture_output=True,text=True,timeout=20)
        check(result.returncode==1 and diagnostic in result.stdout and not result.stderr,'Ticket checker rejects faulty '+name)
    snippets=[s['code'] for s in data['steps'] if s.get('code')]
    expected_fragments=['','7','0','Record one entry\nRead next choice','2','4\n4']
    for i,(code,result) in enumerate(zip(snippets,expected_fragments)):
        run_folder('choices-fragment-'+str(i),{'Snippet.java':'public class Snippet { public static void main(String[] args) {\n'+code+'\n} }'},'Snippet',result)
    folder=qa/'choices-compiler-errors';folder.mkdir(exist_ok=True)
    errors=[('final','final int price = 6; price = 7;'),
            ('missing-default','int choice=9; int value=switch(choice) { case 1 -> 6; };'),
            ('missing-yield','int choice=2; int value=switch(choice) { case 2 -> { int x=4; } default -> 0; };'),
            ('arm-scope','int choice=2; int value=switch(choice) { case 2 -> { int x=4; yield x; } default -> 0; }; System.out.println(x);'),
            ('boolean-selector','boolean choice=true; switch(choice) { case true -> System.out.println(1); default -> System.out.println(0); }'),
            ('dangling-use','int count=1; if(count>0) if(count>2) System.out.println(1); else System.out.println(2);')]
    for name,code in errors:
        (folder/'Snippet.java').write_text('public class Snippet { public static void main(String[] args) { '+code+' } }',encoding='utf-8')
        result=subprocess.run([javac,'--release','21','Snippet.java'],cwd=folder,capture_output=True,text=True,timeout=30)
        if name=='dangling-use':
            check(result.returncode==0,'Unbraced nested decision compiles, so indentation cannot establish its meaning.')
            ran=subprocess.run([java,'Snippet'],cwd=folder,capture_output=True,text=True,timeout=10)
            check(ran.stdout.strip()=='2','The dangling else belongs to the nearest unmatched if.')
        else: check(result.returncode!=0,'Compiler rejects unsupported or incomplete construct: '+name)
    record=(root/'java/practice/ChoicesRecord.md').read_text(encoding='utf-8')
    check('7 and 4' in record and 'first failing' in record,'Written evidence asks for a failing case, fresh rule and ownership.')
    pdf=PdfReader(root/'output/pdf'/data['pdf'])
    pdf_text=' '.join(p.extract_text() or '' for p in pdf.pages)
    check(all(len((p.extract_text() or '').strip())>200 for p in pdf.pages),'Choices PDF has no near-empty pages.')
    check(all(word in pdf_text for word in ['UpdateTrace','SwitchPaths','ReadingActions','TicketMenu','CheckTicketMenu','ChoicesRecord','yield','Teacher evidence']),'Choices PDF includes runnable examples, practice, reference and teacher evidence.')
    check((root/'output/pdf'/data['pdf']).read_bytes()==(root/'site/downloads'/data['pdf']).read_bytes(),'Choices PDF download is current.')
    check('window.CHOICES_DATA=' in (root/'site/index.html').read_text(encoding='utf-8'),'Choices content is present in the built website.')
    for archive_path in ['java-practice.zip','java-marathon-offline.zip']:
        with zipfile.ZipFile(root/'site/downloads'/archive_path) as archive:
            if archive_path=='java-practice.zip':
                for name in ['examples/UpdateTrace.java','examples/SwitchPaths.java','examples/ReadingActions.java','practice/TicketMenu.java','practice/CheckTicketMenu.java','solutions/TicketMenu.java','practice/ChoicesRecord.md']:
                    check(archive.read(name)==(root/'java'/name).read_bytes(),'Java pack contains current '+name)
            else:
                check(archive.read('assets/choices-lab.js')==(root/'web/choices-lab.js').read_bytes(),'Offline choices model is current.')
                check(archive.read('downloads/'+data['pdf'])==(root/'output/pdf'/data['pdf']).read_bytes(),'Offline choices PDF is current.')
