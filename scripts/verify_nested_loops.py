"""Independent program, fault and fragment checks for Unit 14."""
import subprocess

PROMPTS='Rows:\nSeats per row:\nUnavailable seat (0 for none):\nMaximum per row:\n'
def plan(row_seats, counts=None, total=None):
    if row_seats is None: return PROMPTS+'Check plan\nPlan finished'
    counts = list(map(len,row_seats)) if counts is None else counts
    total = sum(map(len,row_seats)) if total is None else total
    return PROMPTS+''.join(f'Row {row}\n'+''.join(f'Seat {seat}\n' for seat in seats)+f'Assigned: {count}\n' for row,(seats,count) in enumerate(zip(row_seats,counts),1))+f'Total assigned: {total}\nPlan finished'

CASES=[
    ('2\n3\n0\n3\n',[[1,2,3],[1,2,3]]),('0\n4\n2\n2\n',[]),
    ('2\n0\n0\n3\n',[[],[]]),('2\n4\n2\n2\n',[[1,3],[1,3]]),
    ('2\n4\n2\n0\n',[[],[]]),('3\n4\n0\n4\n',[[1,2,3,4]]*3),
    ('1\n1\n1\n4\n',[[]]),('1\n3\n4\n4\n',[[1,2,3]]),
    ('1\n4\n1\n2\n',[[2,3]]),('1\n4\n4\n4\n',[[1,2,3]]),
    ('-1\n3\n0\n3\n',None),('2\n4\n0\n5\n',None)]

def verify_programs(source,run_folder):
    labels=source('examples/SeatLabels.java')
    for rows in range(4):
        for seats in range(4):
            changed=labels.replace('rows = 2',f'rows = {rows}').replace('seatsPerRow = 3',f'seatsPerRow = {seats}')
            expected=''.join(f'Row {r} seat {s}\n' for r in range(1,rows+1) for s in range(1,seats+1))+f'Labels: {rows*seats}'
            run_folder(f'nested-labels-{rows}-{seats}',{'SeatLabels.java':changed},'SeatLabels',expected)
    skip=source('examples/SkipSeat.java')
    for unavailable,seats in [(2,[1,3,4]),(1,[2,3,4]),(4,[1,2,3]),(0,[1,2,3,4])]:
        run_folder(f'nested-skip-{unavailable}',{'SkipSeat.java':skip.replace('unavailableSeat = 2',f'unavailableSeat = {unavailable}')},'SkipSeat',''.join(f'Seat {seat}\n' for seat in seats)+f'Printed: {len(seats)}')
    search=source('examples/FirstFreeSeat.java')
    for first,unavailable in [(1,[]),(2,[1]),(3,[1,2]),(4,[1,2,3])]:
        run_folder(f'nested-search-{first}',{'FirstFreeSeat.java':search.replace('firstFree = 3',f'firstFree = {first}')},'FirstFreeSeat',''.join(f'Unavailable seat {seat}\n' for seat in unavailable)+f'Choose seat {first}\nSearch finished')
    fixed=source('solutions/WorkshopSeats.java');starter=source('practice/WorkshopSeats.java');checker=source('practice/CheckWorkshopSeats.java')
    for n,(inputs,seats) in enumerate(CASES):
        run_folder(f'nested-plan-{n}',{'WorkshopSeats.java':fixed},'WorkshopSeats',plan(seats),stdin=inputs)
    for index,upper in enumerate([3,4,4,4]):
        for value in [-1,upper+1]:
            numbers=[2,3,0,3];numbers[index]=value
            run_folder(f'nested-invalid-{index}-{value}',{'WorkshopSeats.java':fixed},'WorkshopSeats',plan(None),stdin='\n'.join(map(str,numbers))+'\n')
    for name,inputs,seats in [('trim',' +2 \n 4 \n 2 \n +2 \n',[[1,3],[1,3]]),('trailing','1\n1\n0\n1\n999\n',[[1]]),('all-zero','0\n0\n0\n0\n',[]),('more-capacity','1\n4\n2\n4\n',[[1,3,4]])]:
        run_folder('nested-plan-'+name,{'WorkshopSeats.java':fixed},'WorkshopSeats',plan(seats),stdin=inputs)
    for name,inputs,expected,error in [('text','two\n','Rows:','java.lang.NumberFormatException'),('fraction','2\n3.5\n','Rows:\nSeats per row:','java.lang.NumberFormatException'),('ended','2\n3\n0\n',PROMPTS.strip(),'java.util.NoSuchElementException')]:
        run_folder('nested-plan-'+name,{'WorkshopSeats.java':fixed},'WorkshopSeats',expected,1,error,stdin=inputs)
    run_folder('nested-checker-reference',{'WorkshopSeats.java':fixed,'CheckWorkshopSeats.java':checker},'CheckWorkshopSeats','PASS: all 12 workshop seating cases match.\nNow explain both counters, inner loop control and a fresh seating rule.')
    row_count=fixed.replace('                int assignedInRow = 0;\n','').replace('            for (int row', '            int assignedInRow = 0;\n            for (int row')
    inner_start=fixed.replace('            for (int row','            int seat = 1;\n            for (int row').replace('for (int seat = 1;', 'for (;')
    reset_total=fixed.replace('                int assignedInRow = 0;','                totalAssigned = 0;\n                int assignedInRow = 0;')
    for name,code,n,actual in [
        ('starter',starter,0,'(no output)'),
        ('outer-short',fixed.replace('row <= rows','row < rows'),0,plan([[1,2,3]])),
        ('inner-short',fixed.replace('seat <= seatsPerRow','seat < seatsPerRow'),0,plan([[1,2],[1,2]])),
        ('row-not-reset',row_count,0,plan([[1,2,3],[]],[3,3],3)),
        ('inner-not-reset',inner_start,0,plan([[1,2,3],[]])),
        ('total-reset',reset_total,0,plan([[1,2,3],[1,2,3]],total=3)),
        ('break-for-skip',fixed.replace('continue;','break;'),3,plan([[1],[1]])),
        ('capacity-by-seat',fixed.replace('assignedInRow >= maximumPerRow','seat > maximumPerRow'),3,plan([[1],[1]])),
        ('late-break',fixed.replace('assignedInRow >= maximumPerRow','assignedInRow > maximumPerRow'),3,plan([[1,3,4],[1,3,4]])),
        ('zero-invalid',fixed.replace('rows < 0','rows <= 0'),1,plan(None))]:
        inputs,seats=CASES[n]
        report=f'NOT YET: case {n+1}\nInput lines:\n{inputs.strip()}\nExpected output:\n{plan(seats)}\nYour output:\n{actual}'
        run_folder('nested-checker-reject-'+name,{'WorkshopSeats.java':code,'CheckWorkshopSeats.java':checker},'CheckWorkshopSeats',report,1)
    for name,body in [('silent','while (true) { }'),('printing','while (true) { System.out.println("stuck"); }')]:
        code='public class WorkshopSeats { public static void main(String[] args) { '+body+' } }'
        run_folder('nested-checker-stall-'+name,{'WorkshopSeats.java':code,'CheckWorkshopSeats.java':checker},'CheckWorkshopSeats','NOT YET: case 1\nThe program did not finish within 10 seconds.\nCheck the loop condition, counter update and input reads.',1)
    changed=fixed.replace('seat == unavailableSeat','seat == unavailableSeat || seat == seatsPerRow')
    for name,inputs,seats in [('two-blocked','2\n4\n2\n4\n',[[1,3],[1,3]]),('only-seat','1\n1\n0\n1\n',[[]]),('same-blocked','2\n3\n3\n1\n',[[1],[1]])]:
        run_folder('nested-new-rule-'+name,{'WorkshopSeats.java':changed},'WorkshopSeats',plan(seats),stdin=inputs)
    run_folder('nested-old-checker-new-rule',{'WorkshopSeats.java':changed,'CheckWorkshopSeats.java':checker},'CheckWorkshopSeats',f'NOT YET: case 1\nInput lines:\n{CASES[0][0].strip()}\nExpected output:\n{plan(CASES[0][1])}\nYour output:\n{plan([[1,2],[1,2]])}',1)

def verify_fragments(lesson,snippet,compile_error,javac,java,qa,check):
    fragments={s['id']:s['code'] for s in lesson['steps'] if s.get('code')}
    assert set(fragments)=={'nested-scope','nested-nearest','nested-review'}
    snippet('nested-scope',fragments['nested-scope'],'3\n3\n6')
    snippet('nested-scope-empty-inner',fragments['nested-scope'].replace('seat <= 3','seat <= 0'),'0\n0\n0')
    snippet('nested-break',fragments['nested-nearest'],'Row finished\nRow finished\n2')
    snippet('nested-continue',fragments['nested-nearest'].replace('break;','continue;'),'Row finished\nRow finished\n4')
    review=fragments['nested-review']
    for name,code,expected in [('original',review,'4\n2'),('break',review.replace('continue;','break;'),'2\n2'),('zero-rows',review.replace('row <= 2','row <= 0'),'0\n0'),('zero-seats',review.replace('seat <= 3','seat <= 0'),'0\n2')]:
        snippet('nested-review-'+name,code,expected)
    snippet('nested-while-repaired','int seat = 1; while (seat <= 3) { if (seat == 2) { seat = seat + 1; continue; } System.out.println(seat); seat = seat + 1; }','1\n3')
    snippet('nested-do-continue','int value = 0; do { value = value + 1; if (value == 2) { continue; } System.out.println(value); } while (value < 2);','1')
    for name,code,error in [
        ('inner-scope','for (int row = 1; row <= 2; row = row + 1) { for (int seat = 1; seat <= 3; seat = seat + 1) { } System.out.println(seat); }','compiler.err.cant.resolve.location'),
        ('row-count-scope','for (int row = 1; row <= 2; row = row + 1) { int inRow = 0; } System.out.println(inRow);','compiler.err.cant.resolve.location'),
        ('same-counter','for (int row = 1; row <= 2; row = row + 1) { for (int row = 1; row <= 3; row = row + 1) { } }','compiler.err.already.defined'),
        ('break-outside','break;','compiler.err.break.outside.switch.loop'),
        ('continue-outside','continue;','compiler.err.cont.outside.loop')]: compile_error('nested-'+name,code,error)
    folder=qa/'nested-while-stall';folder.mkdir(exist_ok=True)
    (folder/'Snippet.java').write_text('public class Snippet { public static void main(String[] args) { int seat = 1; while (seat <= 3) { if (seat == 2) { continue; } seat = seat + 1; } } }',encoding='utf-8')
    compiled=subprocess.run([javac,'--release','21','Snippet.java'],cwd=folder,capture_output=True,text=True,timeout=30)
    check(compiled.returncode==0,'The while-continue hazard compiles before its bounded failure demonstration.')
    try: subprocess.run([java,'Snippet'],cwd=folder,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=1,check=True)
    except subprocess.TimeoutExpired: check(True,'continue skips the while update at seat 2; the verifier stops the stalled example.')
    else: raise AssertionError('The unchanged while value unexpectedly progressed.')
