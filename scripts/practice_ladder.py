"""Generate each unit's 'Fill the gaps' and 'Prove it' practice, with every output taken from a real JDK 21 run.

Fill the gaps: a VARIANT of the unit's worked example (new names and numbers, same shape) with its
key lines blanked. The blanked lines are the answer key, so the completed program is known to work.
Prove it: the unit's independent task with a changed rule, written from an empty file with
everything closed. Expected outputs come from running the reference solution with exactly that
change applied, so the published table cannot be wrong.

Usage:  py -3.14 scripts/practice_ladder.py   (writes content/block1-practice.json)
"""
from pathlib import Path
import json
import os
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'content/block1-practice.json'

FADED = {
    'runtime': {'source': 'examples/MachineTour.java', 'rename': ('MachineTour', 'LaunchCheck'),
                'replace': [('"Source is for people."', '"Engines ready."'), ('"Bytecode is for the JVM."', '"Launch in 3."')],
                'blanks': [(2, 'The entry point the JVM looks for. Every word matters.'), (4, 'Print the line Launch in 3.')]},
    'ide': {'source': 'examples/StepThrough.java', 'rename': ('StepThrough', 'CoinCount'),
            'replace': [('points', 'coins'), ('coins = 0', 'coins = 2'), ('coins + 5', 'coins + 4'), ('coins + 3', 'coins + 1'), ('coins * 2', 'coins * 3')],
            'blanks': [(5, 'Add 4 coins to the stored total.'), (8, 'Triple the coins.')]},
    'lesson': {'source': 'examples/QuizScore.java', 'rename': ('QuizScore', 'LivesLeft'),
               'replace': [('score', 'lives'), ('lives = 0', 'lives = 3'), ('lives + 1', 'lives - 1')],
               'blanks': [(3, 'Create the variable lives, holding 3.'), (5, 'Lose one life: use the old value to calculate the new one.')]},
    'arithmetic': {'source': 'examples/PencilBags.java', 'rename': ('PencilBags', 'EggBoxes'),
                   'replace': [('pencilsPerBag', 'eggsPerBox'), ('leftoverPencils', 'leftoverEggs'), ('fullBags', 'fullBoxes'), ('pencils', 'eggs'), ('eggs = 17', 'eggs = 23'), ('eggsPerBox = 5', 'eggsPerBox = 6')],
                   'blanks': [(5, 'How many FULL boxes can be filled?'), (6, 'How many eggs are left over?')]},
    'types': {'source': 'examples/LearningSummary.java', 'rename': ('LearningSummary', 'RunSummary'),
              'replace': [('"Ada"', '"Kemi"'), ('totalPoints = 7', 'totalPoints = 9'), ('completedSessions = 2', 'completedSessions = 4'), ('practiceComplete = true', 'practiceComplete = false')],
              'blanks': [(6, 'A true/false fact: this practice is not complete.'), (7, 'The average, keeping its fraction. Convert BEFORE dividing.')]},
    'input': {'source': 'examples/InteractiveReadingSummary.java', 'stdin': 'Tobi\n13\n2\n', 'rename': ('InteractiveReadingSummary', 'RunnerSummary'),
              'replace': [('"Reader name:"', '"Runner name:"'), ('"Pages read:"', '"Kilometres run:"'), ('"Reading sessions:"', '"Runs:"'), ('"Reading summary:"', '"Running summary:"'),
                          ('readerName', 'runnerName'), ('pagesText', 'kmText'), ('pagesRead', 'kilometres'), ('sessionsText', 'runsText'), ('readingSessions', 'runs'), ('averagePages', 'averageKm')],
              'blanks': [(10, 'Turn the pages text into a whole number.'), (14, 'The average pages per session, keeping the fraction.')]},
    'booleans': {'source': 'examples/ReadingRules.java', 'stdin': '13\n2\n', 'rename': ('ReadingRules', 'ReadingRulesTwo'), 'replace': [('>= 5;', '>= 6;')],
                 'blanks': [(14, 'Sessions are valid only when there is at least one.'), (16, 'Target met: inputs valid AND (continues on the next line) ...'), (17, '... the fractional average is at least 6.')]},
    'decisions': {'source': 'examples/ReadingAdvice.java', 'stdin': '15\n',
                  'replace': [('pagesRead >= 20', 'pagesRead >= 30'), ('pagesRead >= 10', 'pagesRead >= 15')],
                  'blanks': [(12, '30 or more pages: the stretch target.'), (14, '15 or more pages: the target.')]},
    'boundaries': {'source': 'examples/ReadingBoundaryFixed.java', 'stdin': '25\n', 'rename': ('ReadingBoundaryFixed', 'ReadingBoundaryTwo'),
                   'replace': [('pagesRead >= 20', 'pagesRead >= 25'), ('pagesRead >= 10', 'pagesRead >= 12')],
                   'blanks': [(11, 'Exactly 25 must count as the stretch target.'), (13, 'Exactly 12 must count as the target.')]},
    'checkpoint': {'source': 'examples/KitTrace.java', 'rename': ('KitTrace', 'KitTraceTwo'),
                   'replace': [('supplies = 14', 'supplies = 22'), ('itemsPerKit = 4', 'itemsPerKit = 5')],
                   'blanks': [(6, 'Items left over after the full kits.'), (8, 'True only when nothing is left over.')]},
    'loops': {'source': 'examples/CountRounds.java', 'rename': ('CountRounds', 'CountLaps'), 'replace': [('limit = 3', 'limit = 4')],
              'blanks': [(5, 'Repeat while the current round has not passed the limit.'), (7, 'Make progress: move to the next round.')]},
    'for-loops': {'source': 'examples/CountRoundsFor.java', 'rename': ('CountRoundsFor', 'CountLapsFor'), 'replace': [('limit = 3', 'limit = 5')],
                  'blanks': [(4, 'One header: start at 1, include the limit, add 1 each time.')]},
    'input-loops': {'source': 'examples/PagesUntilStop.java', 'stdin': '12\n0\n7\n-9\n', 'rename': ('PagesUntilStop', 'PagesUntilNine'),
                    'replace': [('pages != -1', 'pages != -9'), ('"Pages (-1 to finish):"', '"Pages (-9 to finish):"')],
                    'blanks': [(10, 'Keep going until the stop value -9 arrives.'), (14, 'Read the NEXT value inside the loop, or it never ends.')]},
    'nested-loops': {'source': 'examples/SeatLabels.java', 'rename': ('SeatLabels', 'SeatLabelsTwo'),
                     'replace': [('rows = 2', 'rows = 3'), ('seatsPerRow = 3', 'seatsPerRow = 2')],
                     'blanks': [(7, 'The inner loop: every seat in this row.'), (9, 'Count one more label.')]},
    'debugger': {'source': 'examples/DailyTotalFixed.java', 'rename': ('DailyTotalFixed', 'DailyTotalTwo'),
                 'replace': [('days = 3', 'days = 4'), ('minutesPerDay = 10', 'minutesPerDay = 15')],
                 'blanks': [(5, 'Start the total ONCE, before the loop.'), (8, 'Add today\'s minutes to the running total.')]},
    'methods': {'source': 'examples/ReadingMethods.java', 'rename': ('ReadingMethods', 'ReadingMethodsTwo'),
                'replace': [('totalPages(3, 5)', 'totalPages(4, 6)')],
                'blanks': [(13, 'Send the result back to the caller.'), (17, 'Print the reader and their pages, e.g. Ada pages: 24')]},
    'console-integration': {'source': 'examples/ReadingClub.java', 'stdin': '1\n20\n1\n45\n2\n0\n', 'rename': ('ReadingClub', 'ReadingClubTwo'),
                            'replace': [('pages <= 50', 'pages <= 40'), ('"Pages must be 0 to 50"', '"Pages must be 0 to 40"')],
                            'blanks': [(15, 'Only save the entry when the helper says the pages are valid.'), (42, 'Valid means 0 to 40 inclusive.')]},
    'choices': {'source': 'examples/SwitchPaths.java', 'rename': ('SwitchPaths', 'SwitchPathsTwo'), 'replace': [('choice = 1', 'choice = 2')],
                'blanks': [(10, 'Stop here, so the default case does not run as well.'), (16, 'Arrow case for 2, printing Second only.')]},
    'primitive-output': {'source': 'examples/WideTotals.java', 'rename': ('WideTotals', 'WideTotalsTwo'),
                         'blanks': [(6, 'Make the multiplication happen in long BEFORE it can overflow.'), (8, 'Add 1 to the byte with a compound update.')]},
    'algorithm-practice': {'source': 'examples/DigitWalk.java', 'rename': ('DigitWalk', 'DigitWalkTwo'), 'replace': [('original = 9070', 'original = 4825')],
                           'blanks': [(8, 'The last digit of what remains.'), (12, 'Remove that last digit.')]},
}

PROVE = {
    'runtime': {'reference': 'solutions/DayOnePlan.java', 'rename': ('DayOnePlan', 'MorningPlan'),
                'replace': [('"Day one plan"', '"Morning plan"'), ('"1. Write the source file"', '"1. Wake up"'), ('"2. Compile it with javac"', '"2. Eat breakfast"'), ('"3. Run it with java"', '"3. Start coding"')],
                'change': 'From an empty file, write MorningPlan.java that prints exactly the four lines below. Compile and run it from the command line, with nothing open to copy from.',
                'cases': ['']},
    'ide': {'reference': 'solutions/ToolCheck.java', 'rename': ('ToolCheck', 'SpeedCheck'),
            'replace': [('"Built by IntelliJ"', '"Editor: IntelliJ"'), ('"Compiled by javac"', '"Compiler: javac"'), ('"Run by the JVM"', '"Runner: JVM"')],
            'change': 'In a brand-new IntelliJ project, create SpeedCheck from nothing, check its SDK and run configuration, and make it print the lines below. Then set a breakpoint on its second println and explain what has and has not printed when it pauses.',
            'cases': ['']},
    'lesson': {'reference': 'solutions/QuizPractice.java', 'replace': [('score = 3', 'score = 10'), ('score + 2', 'score + 5')],
               'change': 'The quiz now starts at 10 points and each correct answer is worth 5. Write it from an empty file.', 'cases': ['']},
    'arithmetic': {'reference': 'solutions/BraceletPlanner.java', 'replace': [('beads = 29', 'beads = 47'), ('beadsPerBracelet = 6', 'beadsPerBracelet = 8')],
                   'change': 'Now there are 47 beads and each bracelet needs 8. Print full bracelets, then leftover beads.', 'cases': ['']},
    'types': {'reference': 'solutions/ReadingSummary.java', 'replace': [('"Mina"', '"Femi"'), ('pagesRead = 11', 'pagesRead = 17'), ('readingSessions = 2', 'readingSessions = 4')],
              'change': 'Femi read 17 pages over 4 sessions. Print the name, the exact fractional average and the completion fact (still false).', 'cases': ['']},
    'input': {'reference': 'solutions/BasketPlanner.java', 'replace': [],
              'change': 'Write BasketPlanner again from an empty file, then run it with each input below without editing the code between runs.',
              'cases': ['Mango\n31\n4\n', 'Kiwi\n6\n6\n', 'Plum\n3\n10\n']},
    'booleans': {'reference': 'solutions/ParcelCheck.java', 'replace': [('weightGrams <= 2000', 'weightGrams <= 1500'), ('"nearby"', '"regional"')],
                 'change': 'New rules: the maximum weight is now 1500 grams, and the second accepted destination is regional instead of nearby.',
                 'cases': ['1500\nlocal\n', '1501\nlocal\n', '700\nregional\n', '700\nnearby\n', '0\nlocal\n']},
    'decisions': {'reference': 'solutions/ParcelDecision.java', 'replace': [('weightGrams <= 2000', 'weightGrams <= 1500'), ('"nearby"', '"regional"')],
                  'change': 'Same new rules as Unit 07: maximum 1500 grams, destinations local or regional. Keep the weight-first priority.',
                  'cases': ['1500\nregional\n', '1501\nlocal\n', '2000\nfar\n', '10\nnearby\n']},
    'boundaries': {'reference': 'solutions/WorkshopBooking.java', 'replace': [('seatsRequested > 4', 'seatsRequested > 6')],
                   'change': 'Bookings may now be from 1 to 6 seats. Write the boundary tests first: just below, at and just above every edge.',
                   'cases': ['10\n6\n', '10\n7\n', '5\n6\n', '6\n6\n', '10\n0\n', '-1\n2\n']},
    'checkpoint': {'reference': 'solutions/PracticePlanner.java', 'replace': [('questions <= 60', 'questions <= 80'), ('sessions <= 6', 'sessions <= 8')],
                   'change': 'Questions may now be 0 to 80 and sessions 1 to 8.',
                   'cases': ['Ada\n80\n8\n', 'Ada\n81\n2\n', 'Ada\n30\n9\n', 'Ada\n0\n1\n']},
    'loops': {'reference': 'solutions/PracticeMinutes.java', 'replace': [('sessions > 5', 'sessions > 7'), ('minutes <= 120', 'minutes <= 90')],
              'change': 'Up to 7 sessions may be recorded now, and a valid session is 0 to 90 minutes.',
              'cases': ['7\n90\n91\n0\n10\n10\n10\n10\n', '8\n', '0\n', '2\n-1\n45\n']},
    'for-loops': {'reference': 'solutions/SavingsPlan.java', 'replace': [('weeks > 5', 'weeks > 8'), ('deposit > 100', 'deposit > 50')],
                  'change': 'Plans may now cover up to 8 weeks, and the weekly deposit is at most 50.',
                  'cases': ['8\n50\n', '9\n10\n', '3\n51\n', '0\n20\n']},
    'input-loops': {'reference': 'solutions/PracticeLog.java', 'replace': [('minutes != -1', 'minutes != -9'), ('"Minutes (-1 to finish):"', '"Minutes (-9 to finish):"')],
                    'change': 'The stop value is now -9. That means -1 is no longer special: it is just an invalid entry.',
                    'cases': ['30\n-1\n45\n-9\n', '-9\n', '121\n0\n-9\n']},
    'nested-loops': {'reference': 'solutions/WorkshopSeats.java', 'replace': [('rows > 3', 'rows > 4')],
                     'change': 'The room can now have up to 4 rows.',
                     'cases': ['4\n2\n0\n2\n', '5\n2\n0\n2\n', '2\n3\n2\n1\n']},
    'debugger': {'reference': 'solutions/WeekTotals.java', 'replace': [('weeks = 2', 'weeks = 3'), ('sessionsPerWeek = 3', 'sessionsPerWeek = 2'), ('minutesPerSession = 5', 'minutesPerSession = 10')],
                 'change': 'Plan 3 weeks of 2 sessions, 10 minutes each. Before running, set a breakpoint inside the inner loop and predict each week total.', 'cases': ['']},
    'methods': {'reference': 'solutions/WorkshopCost.java', 'replace': [('seats <= 6', 'seats <= 8'), ('"Seats must be 0 to 6"', '"Seats must be 0 to 8"')],
                'change': 'Bookings may now be 0 to 8 seats. Change only the helper and its message, and keep main using the helper.',
                'cases': ['Ada\n8\n5\n', 'Ada\n9\n5\n', 'Ben\n0\n20\n']},
    'console-integration': {'reference': 'solutions/WorkshopSales.java', 'replace': [('quantity <= 5', 'quantity <= 3'), ('"Quantity must be 0 to 5"', '"Quantity must be 0 to 3"'), ('quantity * 7', 'quantity * 9')],
                            'change': 'Each sale is now at most 3 tickets, and every ticket earns 9 credits.',
                            'cases': ['1\n3\n2\n0\n', '1\n4\n1\n1\n0\n', '3\n0\n']},
    'choices': {'reference': 'solutions/TicketMenu.java', 'replace': [('case 1 -> 6;', 'case 1 -> 7;'), ('int standardPrice = 6;', 'int standardPrice = 7;'), ('standardPrice - 2', 'standardPrice - 3')],
                'change': 'A standard ticket now costs 7 credits, and a student ticket is 3 less than standard.',
                'cases': ['1\n2\n3\n0\n', '2\n2\n9\n3\n0\n']},
    'primitive-output': {'reference': 'solutions/StockReport.java', 'replace': [('lots > 2000', 'lots > 3000'), ('"Lots must be 0 to 2000"', '"Lots must be 0 to 3000"')],
                         'change': 'Up to 3000 lots are now allowed. Check that your total still cannot overflow.',
                         'cases': ['Bolts\n3000\n2000000\n0.5\n3\n', 'Bolts\n3001\n10\n1\n0\n']},
    'algorithm-practice': {'reference': 'solutions/AlgorithmTasks.java', 'replace': [('value % 4 == 0 && value % 6 == 0', 'value % 5 == 0 && value % 7 == 0'), ('return "FourSix"', 'return "FiveSeven"'), ('value % 4 == 0) return "Four"', 'value % 5 == 0) return "Five"'), ('value % 6 == 0) return "Six"', 'value % 7 == 0) return "Seven"')],
                           'change': 'Write eventLabel again with divisors 5 and 7: FiveSeven for multiples of both, Five, Seven, or the number itself. The output shows its labels for 1, 5, 7, 10, 14, 35 and 70, in that order.',
                           'harness': ' '.join(f'System.out.println(AlgorithmTasks.eventLabel({v}));' for v in (1, 5, 7, 10, 14, 35, 70)), 'cases': ['']},
}


def jdk():
    candidates = [Path(os.environ.get('JAVA_HOME', ''))] + sorted((Path.home() / '.jdks').glob('*21*'))
    home = next(c for c in candidates if (c / 'release').exists() and 'JAVA_VERSION="21.' in (c / 'release').read_text(errors='ignore'))
    return str(home / 'bin/javac.exe'), str(home / 'bin/java.exe')


def apply(text, spec):
    for old, new in ([spec['rename']] if spec.get('rename') else []) + spec.get('replace', []):
        assert old in text, f'replacement anchor missing: {old}'
        text = text.replace(old, new)
    return text


def run(files, main, stdin, javac, java):
    with tempfile.TemporaryDirectory() as tmp:
        for name, content in files.items():
            (Path(tmp) / name).write_text(content, encoding='utf-8')
        c = subprocess.run([javac, '--release', '21', *files], cwd=tmp, capture_output=True, text=True, timeout=60)
        assert c.returncode == 0, c.stderr
        r = subprocess.run([java, main], cwd=tmp, input=stdin, capture_output=True, text=True, timeout=60)
        assert r.returncode == 0 and not r.stderr, r.stderr
        return r.stdout.replace('\r\n', '\n').rstrip('\n')


def build():
    javac, java = jdk()
    result = {}
    for route, spec in FADED.items():
        source = apply((ROOT / 'java' / spec['source']).read_text(encoding='utf-8'), spec)
        cls = spec['rename'][1] if spec.get('rename') else Path(spec['source']).stem
        output = run({f'{cls}.java': source}, cls, spec.get('stdin', ''), javac, java)
        lines = source.rstrip('\n').split('\n')
        blanks = []
        for number, (line_no, clue) in enumerate(spec['blanks'], 1):
            original = lines[line_no - 1]
            assert original.strip(), f'{route}: blank line {line_no} is empty'
            indent = original[:len(original) - len(original.lstrip())]
            blanks.append({'n': number, 'clue': clue, 'answer': original.strip()})
            lines[line_no - 1] = f'{indent}/* ({number}) ____________________ */'
        result[route] = {'faded': {'className': cls, 'code': '\n'.join(lines), 'blanks': blanks, 'stdin': spec.get('stdin', ''), 'output': output}}
    for route, spec in PROVE.items():
        reference = (ROOT / 'java' / spec['reference']).read_text(encoding='utf-8')
        changed = apply(reference, spec)
        cls = spec['rename'][1] if spec.get('rename') else Path(spec['reference']).stem
        files = {f'{cls}.java': changed}
        main = cls
        if spec.get('harness'):
            files['ProveHarness.java'] = 'public class ProveHarness {\n    public static void main(String[] args) {\n        ' + spec['harness'] + '\n    }\n}\n'
            main = 'ProveHarness'
        cases = [{'input': stdin, 'output': run(files, main, stdin, javac, java)} for stdin in spec['cases']]
        unchanged = run({f'{Path(spec["reference"]).stem}.java': reference} | ({'ProveHarness.java': files['ProveHarness.java']} if spec.get('harness') else {}),
                        main if spec.get('harness') else Path(spec['reference']).stem, spec['cases'][0], javac, java)
        assert spec['replace'] == [] or unchanged != cases[0]['output'] or len(cases) > 1, f'{route}: the change must be visible in the outputs'
        result.setdefault(route, {})['prove'] = {'className': cls, 'change': spec['change'], 'cases': cases}
    OUT.write_text(json.dumps({'note': 'Generated by scripts/practice_ladder.py from real JDK 21 runs.', 'units': result}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(result)} units written to {OUT.relative_to(ROOT)}')


if __name__ == '__main__':
    build()
