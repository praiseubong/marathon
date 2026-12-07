"""Independent output, input-path and real-debugger contracts for Unit 17."""
import subprocess,re
from pathlib import Path
from verify_debugger_session import Jdb

SALES_MENU='1 - Record sale\n2 - Show totals\n0 - Finish\nChoice:\n'
READ_MENU='1 - Add pages\n2 - Show summary\n0 - Finish\nChoice:\n'
CASES=[[0],[2,2,0],[1,0,0],[1,5,0],[1,2,2,0],[1,2,1,3,0],[1,-1,1,6,1,3,0],[9,2,0],[-1,1,1,0],[1,5,1,0,2,1,1,0],[1,1,2,2,1,4,0],[1,6,9,1,5,0]]
PASS='PASS: all 12 original sales sequences match.\nNow explain your helpers, show debugger evidence and test a fresh fee rule.'

def transcript(lines,sales=True,rate=7,fee=0):
    values=iter(lines);count=total=credits=0
    menu=SALES_MENU if sales else READ_MENU;out=menu
    def summary():return f'Transactions: {count}\nTickets: {total}\nCredits: {credits}\n' if sales else f'Entries: {count}\nTotal pages: {total}\n'
    for choice in values:
        if choice==0:return out+summary()+('Sales finished' if sales else 'Log finished')
        if choice==1:
            amount=next(values);out+='Quantity:\n' if sales else 'Pages:\n'
            if 0<=amount<=(5 if sales else 50):
                count+=1;total+=amount;credits+=amount*rate+fee;out+='Sale saved\n' if sales else 'Entry saved\n'
            else:out+='Quantity must be 0 to 5\n' if sales else 'Pages must be 0 to 50\n'
        elif choice==2:out+=summary()
        else:out+='Choose 0, 1 or 2\n'
        out+=menu
    raise ValueError('No eventual menu stop')

def verify_programs(source,run_folder):
    reading=source('examples/ReadingClub.java')
    read_cases=[[0],[1,7,2,0],[1,7,2,1,0,1,51,0],[1,-1,1,50,0],[2,2,0],[9,-1,2,0],[1,50,1,50,0]]
    for i,case in enumerate(read_cases):
        run_folder(f'console-reading-{i}',{'ReadingClub.java':reading},'ReadingClub',transcript(case,False),stdin=''.join(str(n)+'\n' for n in case))
    fixed=source('solutions/WorkshopSales.java');starter=source('practice/WorkshopSales.java');checker=source('practice/CheckWorkshopSales.java');launcher=source('practice/DebugWorkshopSales.java')
    fresh=[[1,3,1,4,2,1,0,0],[1,-2147483648,1,2147483647,0],[2147483647,-2147483648,0],[1,5]*100+[0]]
    for i,case in enumerate(CASES+fresh):
        run_folder(f'console-sales-{i}',{'WorkshopSales.java':fixed},'WorkshopSales',transcript(case),stdin=''.join(str(n)+'\n' for n in case))
    run_folder('console-sales-trimmed',{'WorkshopSales.java':fixed},'WorkshopSales',transcript([1,2,0]),stdin=' +1 \n 2 \n 0 \nextra unused\n')
    run_folder('console-sales-starter',{'WorkshopSales.java':starter},'WorkshopSales','')
    run_folder('console-sales-checker',{'WorkshopSales.java':fixed,'CheckWorkshopSales.java':checker},'CheckWorkshopSales',PASS)
    run_folder('console-debug-launcher',{'WorkshopSales.java':fixed,'DebugWorkshopSales.java':launcher},'DebugWorkshopSales',transcript([1,2,1,3,0]))
    mutations=[('starter',starter,0,''),('excluded-zero',fixed.replace('quantity >= 0','quantity > 0'),2,transcript([1,-1,0]).replace('Quantity must be 0 to 5','Quantity must be 0 to 5')),
      ('reset-credits',fixed.replace('credits = credits + saleCredits(quantity);','credits = saleCredits(quantity);'),5,transcript(CASES[5]).replace('Credits: 35','Credits: 21')),
      ('wrong-rate',fixed.replace('return quantity * 7;','return quantity * 8;'),3,transcript(CASES[3],rate=8)),
      ('swapped-total-arguments',fixed.replace('printTotals(transactions, tickets, credits)','printTotals(tickets, transactions, credits)'),2,transcript(CASES[2]).replace('Transactions: 1\nTickets: 0','Transactions: 0\nTickets: 1')),
      ('rejects-negative-choice-as-stop',fixed.replace('while (choice != 0)','while (choice > 0)'),8,SALES_MENU+'Transactions: 0\nTickets: 0\nCredits: 0\nSales finished'),
      ('fee-old-checker',fixed.replace('return quantity * 7;','return quantity * 7 + 2;'),2,transcript(CASES[2],fee=2))]
    # Zero wrongly rejected: keep its menu visits while preserving all three zero totals.
    mutations[1]=(mutations[1][0],mutations[1][1],2,SALES_MENU+'Quantity:\nQuantity must be 0 to 5\n'+SALES_MENU+'Transactions: 0\nTickets: 0\nCredits: 0\nSales finished')
    for label,wrong,index,actual in mutations:
        inputs=''.join(str(n)+'\n' for n in CASES[index]).strip()
        expected=f'NOT YET: case {index+1}\nInput lines:\n{inputs}\nExpected output:\n{transcript(CASES[index])}\nYour output:\n'+(actual or '(no output)')
        run_folder('console-checker-reject-'+label,{'WorkshopSales.java':wrong,'CheckWorkshopSales.java':checker},'CheckWorkshopSales',expected,1)
    for label,wrong in [('stale-choice',fixed.replace('            choice = Integer.parseInt(input.nextLine().trim());','            // Missing fresh choice read.')),('silent-loop',fixed.replace('        while (choice != 0) {','        while (choice != 0) { while (choice == 2) {}'))]:
        expected='NOT YET: case 2\nThe program did not finish within 10 seconds.\nCheck the loop condition, counter update and input reads.'
        run_folder('console-checker-timeout-'+label,{'WorkshopSales.java':wrong,'CheckWorkshopSales.java':checker},'CheckWorkshopSales',expected,1)
    for i,case in enumerate([[1,0,1,2,1,3,0],[1,-1,1,0,0],[0]]):
        fee=fixed.replace('return quantity * 7;','return quantity * 7 + 2;')
        run_folder(f'console-fee-{i}',{'WorkshopSales.java':fee},'WorkshopSales',transcript(case,fee=2),stdin=''.join(str(n)+'\n' for n in case))
    for label,lines,printed,error in [('word','word\n',SALES_MENU,'NumberFormatException'),('missing-quantity','1\n',SALES_MENU+'Quantity:\n','NoSuchElementException'),('missing-stop','2\n',SALES_MENU+'Transactions: 0\nTickets: 0\nCredits: 0\n'+SALES_MENU,'NoSuchElementException')]:
        run_folder('console-input-'+label,{'WorkshopSales.java':fixed},'WorkshopSales',printed.rstrip(),1,error_contains=error,stdin=lines)
    harness='''public class SalesContract {
    public static void main(String[] args) {
        for (int q = 0; q <= 5; q++) {
            if (!WorkshopSales.isValidQuantity(q) || WorkshopSales.saleCredits(q) != q * 7)
                throw new AssertionError("valid quantity");
        }
        if (WorkshopSales.isValidQuantity(-1) || WorkshopSales.isValidQuantity(6))
            throw new AssertionError("invalid quantity");
        System.out.println("Helper contracts passed");
    }
}'''
    run_folder('console-helper-contracts',{'WorkshopSales.java':fixed,'SalesContract.java':harness},'SalesContract','Helper contracts passed')

def verify_fragments(lesson,run_folder,javac,java,qa,check):
    steps={s['id']:s for s in lesson['steps']}
    code='public class Snippet { public static void main(String[] args) {'+steps['console-state']['code']+'}}'
    run_folder('console-state-fragment',{'Snippet.java':code},'Snippet','2\n7')
    helper=steps['console-helpers']['code']
    code='public class Snippet { public static void main(String[] args) { System.out.println(isValidPages(0)); System.out.println(isValidPages(50)); System.out.println(isValidPages(51)); printSummary(2,7); }'+helper+'}'
    run_folder('console-helper-fragment',{'Snippet.java':code},'Snippet','true\ntrue\nfalse\nEntries: 2\nTotal pages: 7')
    body,helper=steps['console-review']['code'].split('// Beside main, inside the class:')
    for label,changed_body,changed_helper,expected in [('original',body,helper,'14\n35'),('zero',body.replace('saleCredits(2)','saleCredits(0)'),helper,'0\n21'),('rate',body,helper.replace('* 7','* 4'),'8\n20')]:
        code='public class Snippet { public static void main(String[] args) {'+changed_body+'}'+changed_helper+'}'
        run_folder('console-review-'+label,{'Snippet.java':code},'Snippet',expected)
    root=Path(__file__).resolve().parents[1];fixed=(root/'java/solutions/WorkshopSales.java').read_text();launcher=(root/'java/practice/DebugWorkshopSales.java').read_text()
    jdb=Path(java).with_name('jdb.exe' if Path(java).suffix=='.exe' else 'jdb')
    for mode,code,result in [('bug',fixed.replace('credits = credits + saleCredits(quantity);','credits = saleCredits(quantity);'),21),('fixed',fixed,35)]:
        folder=qa/('console-jdb-'+mode);folder.mkdir(exist_ok=True)
        (folder/'WorkshopSales.java').write_text(code);(folder/'DebugWorkshopSales.java').write_text(launcher)
        compiled=subprocess.run([javac,'--release','21','-g','WorkshopSales.java','DebugWorkshopSales.java'],cwd=folder,capture_output=True,text=True,timeout=30)
        check(compiled.returncode==0,'Console '+mode+' debugger files compile with locals.')
        line=next(n for n,text in enumerate(code.splitlines(),1) if 'credits = ' in text and 'saleCredits(quantity)' in text)
        debugger=Jdb(jdb,folder,'DebugWorkshopSales')
        try:
            debugger.command(f'stop at WorkshopSales:{line}',r'> ');first=debugger.command('run');before=debugger.command('locals')
            check(re.search(r'^quantity = 2\s*$',before,re.M) and re.search(r'^credits = 0\s*$',before,re.M),'Console '+mode+' first sale receives scripted input at the real breakpoint.')
            debugger.command('cont');before=debugger.command('locals')
            check(re.search(r'^quantity = 3\s*$',before,re.M) and re.search(r'^credits = 14\s*$',before,re.M),'Console '+mode+' second sale preserves the first contribution before the assignment.')
            debugger.command('next');after=debugger.command('locals')
            check(re.search(rf'^credits = {result}\s*$',after,re.M) is not None,'Console '+mode+' step exposes the predicted credit transition.')
            debugger.command(f'clear WorkshopSales:{line}');debugger.command('cont',r'The application exited')
            check(f'Credits: {result}' in debugger.transcript,'Console '+mode+' debugger run finishes with the predicted full total.')
        finally:
            debugger.close();(qa/f'console-jdb-{mode}.txt').write_text(debugger.transcript,encoding='utf-8')
