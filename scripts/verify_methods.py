"""Independent contracts for methods, helper behavior and console integration."""
from pathlib import Path
import json
import subprocess

PROMPTS='Name:\nSeats:\nPrice per seat:\n'
PASS='PASS: helper checks and all 12 booking cases match.\nNow explain the calls and test a fresh fee rule.'

def expected(name,seats,price,fee=0,maximum=6):
    body='Seats must be 0 to 6' if not 0<=seats<=maximum else 'Price must be 1 to 20' if not 1<=price<=20 else f'Booking for: {name}\nCost: {seats*price+fee}'
    return PROMPTS+body+'\nBooking finished'

def verify_programs(source,run_folder):
    greeting=source('examples/MethodGreeting.java')
    run_folder('methods-greeting',{'MethodGreeting.java':greeting},'MethodGreeting','Welcome, reader\nWelcome, reader\nReady to learn')
    run_folder('methods-declaration-only',{'MethodGreeting.java':greeting.replace('        printWelcome();\n','')},'MethodGreeting','Ready to learn')
    copies=source('examples/MethodCopies.java')
    for main,second in [(4,7),(0,3),(10,0),(1,10)]:
        changed=copies.replace('points = 4',f'points = {main}').replace('addBonus(7)',f'addBonus({second})')
        run_folder(f'methods-copy-{main}-{second}',{'MethodCopies.java':changed},'MethodCopies',f'Method points: {main+2}\nMain points: {main}\nMethod points: {second+2}\nFinished')
    reading=source('examples/ReadingMethods.java')
    for days,each in [(3,5),(0,5),(1,0),(4,20),(2,4)]:
        changed=reading.replace('totalPages(3, 5)',f'totalPages({days}, {each})')
        run_folder(f'methods-reading-{days}-{each}',{'ReadingMethods.java':changed},'ReadingMethods',f'Ada pages: {days*each}\nBen pages: 8')
    solution=source('solutions/WorkshopCost.java');starter=source('practice/WorkshopCost.java');checker=source('practice/CheckWorkshopCost.java')
    cases=[('Ada',2,5),('Ben',0,20),('Ada',6,20),('Ada',1,1),('Ada',-1,5),('Ada',7,5),('Ada',2,0),('Ada',2,21),('Ada',7,0),('',3,4),(' Ada ',2,5),('Ada',0,1),('Nneka',5,19),('Ada',2147483647,1),('Ada',1,-2147483648)]
    for i,(name,seats,price) in enumerate(cases):
        run_folder(f'methods-booking-{i}',{'WorkshopCost.java':solution},'WorkshopCost',expected(name,seats,price),stdin=f'{name}\n{seats}\n{price}\n')
    run_folder('methods-trimmed-numbers',{'WorkshopCost.java':solution},'WorkshopCost',expected('Ada',2,5),stdin='Ada\n +2 \n 5 \nextra unread\n')
    run_folder('methods-starter',{'WorkshopCost.java':starter},'WorkshopCost','')
    run_folder('methods-checker',{'WorkshopCost.java':solution,'CheckWorkshopCost.java':checker},'CheckWorkshopCost',PASS)
    for label,wrong,result in [
        ('starter',starter,'NOT YET: isValidSeats for 0'),
        ('exclude-zero',solution.replace('seats >= 0','seats > 0'),'NOT YET: isValidSeats for 0'),
        ('exclude-six',solution.replace('seats <= 6','seats < 6'),'NOT YET: isValidSeats for 6'),
        ('or-range',solution.replace('seats >= 0 && seats <= 6','seats >= 0 || seats <= 6'),'NOT YET: isValidSeats for -1'),
        ('add-cost',solution.replace('return seats * pricePerSeat;','return seats + pricePerSeat;'),'NOT YET: totalCost for 0, 20'),
        ('fixed-cost',solution.replace('return seats * pricePerSeat;','return 10;'),'NOT YET: totalCost for 0, 20'),
        ('fee-original-checker',solution.replace('return seats * pricePerSeat;','return seats * pricePerSeat + 3;'),'NOT YET: totalCost for 0, 20')]:
        run_folder('methods-checker-reject-'+label,{'WorkshopCost.java':wrong,'CheckWorkshopCost.java':checker},'CheckWorkshopCost',result,1)
    mutations=[('wrong-output',solution.replace('"Cost: "','"Total: "'),0),('unused-helper',solution.replace('int cost = totalCost(seats, pricePerSeat);','int cost = seats + pricePerSeat;'),0),('trim-name',solution.replace('String name = input.nextLine();','String name = input.nextLine().trim();'),10),('late-continue',solution.replace('        System.out.println("Booking finished");',''),0)]
    for label,wrong,index in mutations:
        name,seats,price=cases[index]
        actual=expected(name,seats,price)
        if label=='wrong-output':actual=actual.replace('Cost:','Total:')
        elif label=='unused-helper':actual=actual.replace('Cost: 10','Cost: 7')
        elif label=='trim-name':actual=expected(name.strip(),seats,price)
        else:actual=actual.replace('\nBooking finished','')
        output=f'NOT YET: case {index+1}\nInput lines:\n{(name+chr(10)+str(seats)+chr(10)+str(price)).strip()}\nExpected output:\n{expected(name,seats,price)}\nYour output:\n{actual}'
        run_folder('methods-checker-reject-'+label,{'WorkshopCost.java':wrong,'CheckWorkshopCost.java':checker},'CheckWorkshopCost',output,1)
    for seats,price in [(0,20),(2,5),(6,20),(-1,5)]:
        fee=solution.replace('return seats * pricePerSeat;','return seats * pricePerSeat + 3;')
        run_folder(f'methods-fee-{seats}',{'WorkshopCost.java':fee},'WorkshopCost',expected('Ada',seats,price,3),stdin=f'Ada\n{seats}\n{price}\n')
    for label,stdin,error in [('word','Ada\nword\n5\n','NumberFormatException'),('ended','Ada\n2\n','NoSuchElementException')]:
        run_folder('methods-'+label,{'WorkshopCost.java':solution},'WorkshopCost',PROMPTS.rstrip() if label=='ended' else 'Name:\nSeats:',1,error_contains=error,stdin=stdin)
    # Direct contract tests also ensure calculation helpers print nothing.
    harness='''public class MethodContract {
    public static void main(String[] args) {
        for (int seats = 0; seats <= 6; seats++) {
            for (int price = 1; price <= 20; price++) {
                if (WorkshopCost.totalCost(seats, price) != seats * price)
                    throw new AssertionError("cost");
            }
        }
        System.out.println("140 costs checked");
    }
}'''
    run_folder('methods-all-valid-costs',{'WorkshopCost.java':solution,'MethodContract.java':harness},'MethodContract','140 costs checked')

def verify_fragments(lesson,run_folder,javac,qa,check):
    step={s['id']:s for s in lesson['steps']}
    run_folder('methods-placement',{'SmallJob.java':step['methods-place']['code']},'SmallJob','Done')
    helpers=step['methods-arguments']['code']+'\n'+step['methods-scope']['code']+'\n'+step['methods-return']['code']
    for today in [7,0]:
        body=f'int today = {today}; printPages(today); printPages(today + 2); printReading("Ada", today); int updated = withBonus(today); System.out.println(today); System.out.println(updated); System.out.println(isValidSeats(0));'
        code='public class Snippet { public static void main(String[] args) {'+body+'}\n'+helpers+'\n}'
        run_folder(f'methods-guided-{today}',{'Snippet.java':code},'Snippet',f'{today}\n{today+2}\nAda pages: {today}\n{today}\n{today+2}\ntrue')
    fragment=step['methods-review']['code'];body,helper=fragment.split('// Beside main, inside the class:')
    for number in [3,0,5]:
        changed=body.replace('number = 3',f'number = {number}')
        code='public class Snippet { public static void main(String[] args) {'+changed+'}\n'+helper+'\n}'
        run_folder(f'methods-review-{number}',{'Snippet.java':code},'Snippet',f'{number}\n{number*2}')
    errors=[('wrong-type','static void take(int n) {}','take("5");','compiler.err'),('wrong-count','static void take(int n) {}','take();','compiler.err'),('caller-scope','static int take() { return today; }','int today = 5;','compiler.err.cant.resolve'),('void-result','static void take() {}','int n = take();','compiler.err.prob.found.req'),('missing-return','static int take(int n) { if(n > 0) return n; }','','compiler.err.missing.ret.stmt'),('return-type','static int take() { return true; }','','compiler.err.prob.found.req'),('nested-method','','static void take() {}','compiler.err.illegal.start')]
    for label,helper,body,diagnostic in errors:
        folder=qa/('methods-error-'+label);folder.mkdir(exist_ok=True)
        (folder/'Snippet.java').write_text('public class Snippet { public static void main(String[] args) {'+body+'}'+helper+'}',encoding='utf-8')
        result=subprocess.run([javac,'--release','21','-XDrawDiagnostics','Snippet.java'],cwd=folder,capture_output=True,text=True,timeout=30)
        check(result.returncode!=0 and diagnostic in result.stderr,f'Methods compiler diagnosis: {label}.')
