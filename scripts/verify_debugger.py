"""Program and fragment contracts for the debugger lesson."""
def week_output(weekly):
    return ''.join(f'Week {n} minutes: {value}\n' for n,value in enumerate(weekly,1))+f'Total minutes: {sum(weekly)}\nPlan finished'

def verify_programs(source,run_folder):
    for name in ['DailyTotalBug','DailyTotalFixed']:
        code=source('examples/'+name+'.java')
        for days,minutes in [(3,10),(0,10),(1,10),(4,7),(4,60),(3,0)]:
            total=(minutes if days else 0) if name.endswith('Bug') else days*minutes
            changed=code.replace('days = 3',f'days = {days}').replace('minutesPerDay = 10',f'minutesPerDay = {minutes}')
            run_folder(f'debug-{name}-{days}-{minutes}',{name+'.java':changed},name,f'Total minutes: {total}')
    fixed=source('solutions/WeekTotals.java');bug=source('practice/WeekTotals.java');checker=source('practice/CheckWeekTotals.java')
    for weeks,sessions,minutes in [(2,3,5),(0,3,5),(2,0,5),(3,2,7),(3,4,60),(1,3,5),(3,3,0),(3,1,1)]:
        for label,code in [('fixed',fixed),('bug',bug)]:
            changed=code.replace('weeks = 2',f'weeks = {weeks}').replace('sessionsPerWeek = 3',f'sessionsPerWeek = {sessions}').replace('minutesPerSession = 5',f'minutesPerSession = {minutes}')
            weekly=sessions*minutes
            expected=week_output([weekly]*weeks)
            if label=='bug':
                expected=''.join(f'Week {n} minutes: {n*weekly}\n' for n in range(1,weeks+1))+f'Total minutes: {weeks*weekly}\nPlan finished'
            run_folder(f'debug-week-{label}-{weeks}-{sessions}-{minutes}',{'WeekTotals.java':changed},'WeekTotals',expected)
    good=week_output([15,15])
    run_folder('debug-week-checker',{'WeekTotals.java':fixed,'CheckWeekTotals.java':checker},'CheckWeekTotals','PASS: the original weekly configuration matches.\nNow show your debugger evidence and test changed configurations.')
    wrong_total=fixed.replace('            int weekMinutes = 0;','            int weekMinutes = 0;\n            totalMinutes = 0;')
    wrong_inner=fixed.replace('            int weekMinutes = 0;','            int weekMinutes = 0;').replace('                weekMinutes = weekMinutes +','                weekMinutes = 0;\n                weekMinutes = weekMinutes +')
    for name,code,actual in [('starter',bug,'Week 1 minutes: 15\nWeek 2 minutes: 30\nTotal minutes: 30\nPlan finished'),('total-reset',wrong_total,'Week 1 minutes: 15\nWeek 2 minutes: 15\nTotal minutes: 15\nPlan finished'),('per-session-reset',wrong_inner,'Week 1 minutes: 5\nWeek 2 minutes: 5\nTotal minutes: 30\nPlan finished'),('short-inner',fixed.replace('session <= sessionsPerWeek','session < sessionsPerWeek'),week_output([10,10]))]:
        run_folder('debug-checker-reject-'+name,{'WeekTotals.java':code,'CheckWeekTotals.java':checker},'CheckWeekTotals',f'NOT YET: case 1\nInput lines:\n\nExpected output:\n{good}\nYour output:\n{actual}',1)
    for label,body in [('silent','while (true) {}'),('printing','while (true) { System.out.println("stuck"); }')]:
        code='public class WeekTotals { public static void main(String[] args) { '+body+' } }'
        run_folder('debug-checker-timeout-'+label,{'WeekTotals.java':code,'CheckWeekTotals.java':checker},'CheckWeekTotals','NOT YET: case 1\nThe program did not finish within 10 seconds.\nCheck the loop condition, counter update and input reads.',1)
    changed=fixed.replace('            int weekMinutes = 0;','            int weekMinutes = 2;\n            totalMinutes = totalMinutes + 2;')
    for weeks,sessions,expected in [(2,3,[17,17]),(2,0,[2,2]),(0,3,[])]:
        code=changed.replace('weeks = 2',f'weeks = {weeks}').replace('sessionsPerWeek = 3',f'sessionsPerWeek = {sessions}')
        run_folder(f'debug-preparation-{weeks}-{sessions}',{'WeekTotals.java':code},'WeekTotals',week_output(expected))
    run_folder('debug-checker-new-rule',{'WeekTotals.java':changed,'CheckWeekTotals.java':checker},'CheckWeekTotals',f'NOT YET: case 1\nInput lines:\n\nExpected output:\n{good}\nYour output:\n{week_output([17,17])}',1)

def verify_fragments(lesson,snippet):
    fragments=[s for s in lesson['steps'] if s.get('code')]
    assert len(fragments)==1 and fragments[0]['id']=='debug-review'
    review=fragments[0]['code']
    snippet('debug-review',review,'8\n12')
    snippet('debug-review-zero',review.replace('day <= 2','day <= 0'),'0\n4')
    snippet('debug-review-contribution',review.replace('total = total + 4','total = total + 3'),'6\n10')
    snippet('debug-inspection-no-assignment','int total = 10; System.out.println(total + 10); System.out.println(total);','20\n10')
