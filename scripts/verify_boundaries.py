"""Unit 09: real Java failures, justified repairs and retained test cases."""

# Expected messages come from the requirement, independently of the Java/model.
READING_CASES = [
    (-1, 'Enter zero or more pages'), (0, 'Keep reading'),
    (5, 'Keep reading'), (9, 'Keep reading'), (10, 'Target met'),
    (11, 'Target met'), (15, 'Target met'), (19, 'Target met'),
    (20, 'Stretch target met'), (21, 'Stretch target met'),
    (25, 'Stretch target met'),
]
BOOKING_CASES = [
    (6, 0, 'Check request'), (6, 1, 'Booked\n5'),
    (6, 4, 'Booked\n2'), (6, 5, 'Check request'),
    (1, 2, 'Not enough seats'), (2, 2, 'Booked\n0'),
    (3, 2, 'Booked\n1'), (-1, 1, 'Check availability'),
    (0, 1, 'Not enough seats'), (1, 1, 'Booked\n0'),
    (-1, 0, 'Check availability'), (0, 0, 'Check request'),
]
PREFIX = 'Seats available:\nSeats requested:\n'


def verify_programs(source, run_folder, lesson, check):
    check([(c['value'], c['expected']) for c in lesson['labCases']] == READING_CASES,
          'Debugging model expectations agree with the independently specified reading cases.')
    for filename in ['ReadingBoundaryBug', 'ReadingBoundaryFixed']:
        code = source('examples/' + filename + '.java')
        for index, (count, expected) in enumerate(READING_CASES):
            actual = 'Keep reading' if filename.endswith('Bug') and count == 10 else expected
            run_folder(f'java-{filename}-{index}', {filename + '.java': code}, filename,
                       'Pages read:\n' + actual + '\nCheck finished', stdin=str(count) + '\n')
        for label, supplied, output, error in [
            ('trimmed', '  +10  \n', 'Keep reading' if filename.endswith('Bug') else 'Target met', None),
            ('bad-text', 'ten\n', None, 'java.lang.NumberFormatException'),
            ('ended', '', None, 'java.util.NoSuchElementException'),
        ]:
            run_folder(f'java-{filename}-{label}', {filename + '.java': code}, filename,
                       'Pages read:' + ('\n' + output + '\nCheck finished' if output else ''),
                       1 if error else 0, error, stdin=supplied)

    fixed = source('solutions/WorkshopBooking.java')
    starter = source('practice/WorkshopBooking.java')
    checker = source('practice/CheckWorkshopBooking.java')
    extras = [(6, -1, 'Check request'), (-1, 5, 'Check availability'),
              (4, 4, 'Booked\n0'), (2147483647, 4, 'Booked\n2147483643'),
              (-2147483648, 1, 'Check availability'), (6, 2147483647, 'Check request')]
    for index, (available, requested, expected) in enumerate(BOOKING_CASES + extras):
        run_folder(f'java-workshop-{index}', {'WorkshopBooking.java': fixed}, 'WorkshopBooking',
                   PREFIX + expected + '\nCheck finished', stdin=f'{available}\n{requested}\n')
    run_folder('java-workshop-trim', {'WorkshopBooking.java': fixed}, 'WorkshopBooking',
               PREFIX + 'Booked\n2\nCheck finished', stdin=' +6 \n 4 \n')
    for label, supplied, output, error in [
        ('bad-availability', 'six\n1\n', 'Seats available:', 'java.lang.NumberFormatException'),
        ('bad-request', '6\n1.5\n', PREFIX.strip(), 'java.lang.NumberFormatException'),
        ('out-of-int', '2147483648\n1\n', 'Seats available:', 'java.lang.NumberFormatException'),
        ('ended', '6\n', PREFIX.strip(), 'java.util.NoSuchElementException'),
    ]:
        run_folder('java-workshop-' + label, {'WorkshopBooking.java': fixed}, 'WorkshopBooking',
                   output, 1, error, stdin=supplied)

    # Observe the same starter at representative failure and priority cases.
    for index, (available, requested, actual) in enumerate([
        (6, 0, 'Booked\n6'), (6, 1, 'Booked\n7'), (6, 5, 'Booked\n11'),
        (2, 2, 'Not enough seats'), (-1, 0, 'Check availability'),
    ]):
        run_folder(f'java-workshop-starter-observed-{index}', {'WorkshopBooking.java': starter},
                   'WorkshopBooking', PREFIX + actual + '\nCheck finished', stdin=f'{available}\n{requested}\n')

    passed = 'PASS: all 12 workshop cases match.\nNow explain each repair and test a fresh requirement.'
    run_folder('java-workshop-checker', {'WorkshopBooking.java': fixed, 'CheckWorkshopBooking.java': checker},
               'CheckWorkshopBooking', passed)
    range_repair = starter.replace('seatsRequested < 1 && seatsRequested > 4',
                                   'seatsRequested < 1 || seatsRequested > 4')
    subtraction_repair = range_repair.replace('seatsAvailable + seatsRequested',
                                             'seatsAvailable - seatsRequested')
    complete_repair = subtraction_repair.replace('seatsRequested >= seatsAvailable',
                                                 'seatsRequested > seatsAvailable')
    run_folder('java-workshop-three-repairs', {'WorkshopBooking.java': complete_repair,
               'CheckWorkshopBooking.java': checker}, 'CheckWorkshopBooking', passed)

    # Each real defect must be rejected on its own, as well as in the starter.
    mutations = [
        ('starter', starter, 0, 'Booked\n6\nCheck finished'),
        ('range-repaired', range_repair, 1, 'Booked\n7\nCheck finished'),
        ('subtraction-repaired', subtraction_repair, 5, 'Not enough seats\nCheck finished'),
        ('and', fixed.replace('seatsRequested < 1 ||', 'seatsRequested < 1 &&'), 0, 'Booked\n6\nCheck finished'),
        ('capacity', fixed.replace('seatsRequested > seatsAvailable', 'seatsRequested >= seatsAvailable'), 5, 'Not enough seats\nCheck finished'),
        ('addition', fixed.replace('seatsAvailable - seatsRequested', 'seatsAvailable + seatsRequested'), 1, 'Booked\n7\nCheck finished'),
        ('exclusive-max', fixed.replace('seatsRequested > 4', 'seatsRequested >= 4'), 2, 'Check request\nCheck finished'),
        ('missing-continuation', fixed.replace('        System.out.println("Check finished");', ''), 0, 'Check request'),
    ]
    for label, code, index, actual in mutations:
        available, requested, expected = BOOKING_CASES[index]
        report = (f'NOT YET: case {index + 1}\nInput lines:\n{available}\n{requested}\n'
                  f'Expected output:\n{PREFIX}{expected}\nCheck finished\nYour output:\n{PREFIX}{actual}')
        run_folder('java-workshop-reject-' + label, {'WorkshopBooking.java': code,
                   'CheckWorkshopBooking.java': checker}, 'CheckWorkshopBooking', report, 1)

    changed = fixed.replace('seatsRequested > 4', 'seatsRequested > 6')
    for index, (available, requested, expected) in enumerate([
        (8, 5, 'Booked\n3'), (6, 6, 'Booked\n0'), (8, 7, 'Check request'),
        (6, 0, 'Check request'), (4, 4, 'Booked\n0'), (-1, 0, 'Check availability'),
    ]):
        run_folder(f'java-workshop-new-limit-{index}', {'WorkshopBooking.java': changed},
                   'WorkshopBooking', PREFIX + expected + '\nCheck finished', stdin=f'{available}\n{requested}\n')
    report = ('NOT YET: case 4\nInput lines:\n6\n5\nExpected output:\n' + PREFIX
              + 'Check request\nCheck finished\nYour output:\n' + PREFIX + 'Booked\n1\nCheck finished')
    run_folder('java-workshop-old-checker-new-rule', {'WorkshopBooking.java': changed,
               'CheckWorkshopBooking.java': checker}, 'CheckWorkshopBooking', report, 1)


def verify_fragments(lesson, snippet):
    steps = {s['id']: s for s in lesson['steps']}
    expected = {'boundaries-trace': 'false\nfalse\nfalse', 'boundaries-review': 'false\ntrue'}
    for sid, step in steps.items():
        if step.get('code'):
            snippet(sid, step['code'], expected[sid])
    for value, output in [(0, 'false\nfalse'), (1, 'false\ntrue'), (2, 'true\ntrue'), (5, 'false\nfalse')]:
        snippet('boundary-review-' + str(value), steps['boundaries-review']['code'].replace('requested = 4', f'requested = {value}'), output)
