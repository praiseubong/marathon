"""Checks for Unit 01 (how Java runs), Unit 02 (IntelliJ and the debugger) and the drill bank.

Every compiler message, bytecode line and debugger value quoted in the lessons is
compared with what JDK 21 actually produces, so the text cannot drift from reality.
"""
from pathlib import Path
import json
import subprocess


def compile_errors(folder, name, content, javac):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / name).write_text(content, encoding='utf-8')
    return subprocess.run([javac, '--release', '21', name], cwd=folder, capture_output=True, text=True, timeout=30)


def verify_foundations(source, run_folder, javac, java, QA, check, ROOT):
    runtime = json.loads((ROOT / 'content/lessons/runtime.json').read_text(encoding='utf-8'))
    ide = json.loads((ROOT / 'content/lessons/ide.json').read_text(encoding='utf-8'))
    text = json.dumps(runtime, ensure_ascii=False) + json.dumps(ide, ensure_ascii=False)
    steps = {s['id']: s for s in runtime['steps'] + ide['steps']}

    # Unit 01: the worked program, its bytecode and every quoted error.
    tour = source('examples/MachineTour.java')
    run_folder('foundations-machine-tour', {'MachineTour.java': tour}, 'MachineTour', 'Source is for people.\nBytecode is for the JVM.')
    folder = QA / 'foundations-machine-tour'
    javap = str(Path(javac).with_name('javap' + Path(javac).suffix))
    listing = subprocess.run([javap, '-c', 'MachineTour'], cwd=folder, capture_output=True, text=True, timeout=30).stdout
    for instruction in ['getstatic', 'ldc', 'invokevirtual', 'String Source is for people.', 'String Bytecode is for the JVM.', 'public MachineTour();']:
        check(instruction in listing, f'javap output for MachineTour contains the lesson\'s "{instruction}".')
    wrong = subprocess.run([java, 'MachineTour.class'], cwd=folder, capture_output=True, text=True, timeout=30)
    check(wrong.returncode != 0 and 'Could not find or load main class MachineTour.class' in wrong.stderr,
          'java MachineTour.class fails with the message quoted in Unit 01.')
    check('Error: Could not find or load main class MachineTour.class' in text, 'Unit 01 quotes that launcher message.')

    semicolon = compile_errors(QA / 'foundations-semicolon', 'MachineTour.java',
                               tour.replace('System.out.println("Source is for people.");', 'System.out.println("Source is for people.")'), javac)
    check(semicolon.returncode != 0 and "MachineTour.java:3: error: ';' expected" in semicolon.stderr and '1 error' in semicolon.stderr,
          'A missing semicolon gives exactly the one error quoted in Unit 01.')
    check("MachineTour.java:3: error: ';' expected" in steps['runtime-errors']['code'], 'Unit 01 shows that real semicolon message.')

    brace = compile_errors(QA / 'foundations-brace', 'MachineTour.java', tour.replace('String[] args) {', 'String[] args)', 1), javac)
    cascade = ["MachineTour.java:2: error: ';' expected", '<identifier> expected', 'illegal start of type', 'class, interface, enum, or record expected']
    check(brace.returncode != 0 and all(m in brace.stderr for m in cascade) and '4 errors' in brace.stderr,
          'Removing main\'s brace produces the four-error cascade described in Units 01 and 02.')
    check(all(m in text for m in cascade[1:]), 'Unit 01 names every message in that cascade.')
    check(steps['ide-errors']['code'] == tour.strip().replace('String[] args) {', 'String[] args)', 1), 'Unit 02 error code is MachineTour with only main\'s brace removed.')

    # Unit 01 independent task.
    plan = source('solutions/DayOnePlan.java')
    plan_checker = source('practice/CheckDayOnePlan.java')
    expected_plan = 'Day one plan\n1. Write the source file\n2. Compile it with javac\n3. Run it with java'
    run_folder('foundations-day-one', {'DayOnePlan.java': plan}, 'DayOnePlan', expected_plan)
    run_folder('foundations-day-one-check', {'DayOnePlan.java': plan, 'CheckDayOnePlan.java': plan_checker}, 'CheckDayOnePlan',
               'PASS: all four lines match.\nNow explain every word of your main method.')
    run_folder('foundations-day-one-wrong', {'DayOnePlan.java': plan.replace('3. Run it with java', '3. Run it'), 'CheckDayOnePlan.java': plan_checker},
               'CheckDayOnePlan', None, exit_code=1, output_contains='NOT YET. Expected four lines:')
    run_folder('foundations-day-one-empty-main', {'DayOnePlan.java': 'public class DayOnePlan {\n    public static void main(String[] args) {\n    }\n}\n', 'CheckDayOnePlan.java': plan_checker},
               'CheckDayOnePlan', None, exit_code=1, output_contains='Your output:\n(no output)')
    check(all(line in steps['runtime-build']['paragraphs'][2] for line in expected_plan.split('\n')), 'Unit 01 states every required DayOnePlan line.')

    # Unit 02: the debugger example and its line-number claims.
    step = source('examples/StepThrough.java')
    run_folder('foundations-step-through', {'StepThrough.java': step}, 'StepThrough', '0\n8\n16')
    lines = step.splitlines()
    check(lines[2].strip() == 'int points = 0;' and lines[4].strip() == 'points = points + 5;' and lines[7].strip() == 'points = points * 2;',
          'StepThrough lines 3, 5 and 8 match the breakpoints and review in Unit 02.')
    check(ide['review']['answer'] == '8,16', 'Unit 02 review: paused before line 8 shows 8, then 16 after one step.')

    tool = source('solutions/ToolCheck.java')
    tool_checker = source('practice/CheckToolCheck.java')
    run_folder('foundations-tool-check', {'ToolCheck.java': tool, 'CheckToolCheck.java': tool_checker}, 'CheckToolCheck',
               'PASS: all three lines match.\nNow complete the error drill and debugger predictions in IdeRecord.md.')
    run_folder('foundations-tool-check-wrong', {'ToolCheck.java': tool.replace('Run by the JVM', 'Run by IntelliJ'), 'CheckToolCheck.java': tool_checker},
               'CheckToolCheck', None, exit_code=1, output_contains='NOT YET. Expected three lines:')
    misspelled = compile_errors(QA / 'foundations-printn', 'ToolCheck.java', tool.replace('println("Compiled', 'printn("Compiled'), javac)
    check(misspelled.returncode != 0 and 'cannot find symbol' in misspelled.stderr, 'The Unit 02 printn drill gives a cannot-find-symbol error.')
    for record in ['practice/RuntimeRecord.md', 'practice/IdeRecord.md']:
        check((ROOT / 'java' / record).exists(), f'{record} is supplied in the Java pack.')

    # Drill bank: regenerate every answer on JDK 21 and compare with the published key.
    import importlib, sys
    sys.path.insert(0, str(ROOT / 'scripts'))
    drills = importlib.import_module('drills')
    drills.run_all(Path(javac).parents[1])
    bank = json.loads((ROOT / 'content/block1-drills.json').read_text(encoding='utf-8'))
    check(len(bank['drills']) == len(drills.drills), f'Drill bank has all {len(drills.drills)} generated drills.')
    for published, fresh in zip(bank['drills'], drills.drills):
        answer = fresh['answer'] or '(nothing is printed)'
        if published['answer'] != answer or published['code'] != fresh['code']:
            check(False, f'{published["id"]} answer matches a fresh JDK 21 run.')
    check(True, f'All {len(bank["drills"])} drill answers match a fresh JDK 21 run.')
    taught = {'03', '04', '05', '07', '08', '11', '12', '13', '14', '19', '20', '21'}
    check(all(d['unit'] in taught for d in bank['drills']), 'Every drill is filed under a unit that teaches its syntax.')
    check(not any('++' in d['code'] or '--' in d['code'] or '+=' in d['code'] for d in bank['drills'] if int(d['unit']) < 19),
          'No drill before Unit 19 uses ++, -- or compound assignment.')
    check(not any('" +' in d['code'] or '+ "' in d['code'] for d in bank['drills'] if int(d['unit']) < 14),
          'No drill before Unit 14 joins text with +, which Unit 14 first explains.')
    check(not any("'" in d['code'] for d in bank['drills'] if int(d['unit']) < 20),
          'No drill before Unit 20 uses char literals, which Unit 20 first teaches.')
    check(len({d['code'] for d in bank['drills']}) == len(bank['drills']), 'No two drills show the same code.')


def build_commands_text(build):
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from builds_page import build_commands
    return build_commands(build)


def verify_builds(source, run_folder, javac, java, QA, check, ROOT):
    """The four Block 1 weekly builds: references pass, starters and typical mistakes fail."""
    data = json.loads((ROOT / 'content/block1-builds.json').read_text(encoding='utf-8'))
    secret = source('practice/SecretNumber.java')
    passes = {
        'UnitConverter': 'PASS: all 12 converter cases match.\nNow explain / and % for 100000 minutes, and add a third conversion of your own.',
        'GradeCalculator': 'PASS: all 13 grade cases match, including every band edge.\nNow explain why 70, 70, 69 earns a B, and test a band edge of your own.',
        'GuessingGame': 'PASS: all 12 game cases match, including the 7-guess limit.\nNow play it for real, and explain why halving always finds 1-100 within 7 guesses.',
        'TimesTable': 'PASS: all 12 table sizes match, including 0, 13 and the row edges.\nNow explain how your row avoids a trailing space, and how many products size 12 prints.',
    }
    mistakes = {
        'UnitConverter': [('remainder used for hours', 'System.out.println(amount / 60);', 'System.out.println(amount % 60);')],
        'GradeCalculator': [('> instead of >= at A', 'average >= 70', 'average > 70')],
        'GuessingGame': [('out-of-range guess counted', 'if (guess < 1 || guess > 100) {\n                System.out.println("Out of range");',
                          'if (guess < 1 || guess > 100) {\n                guessesUsed = guessesUsed + 1;\n                System.out.println("Out of range");')],
        'TimesTable': [('trailing space', 'if (column > 1) {\n                        System.out.print(" ");\n                    }\n                    System.out.print(row * column);',
                        'System.out.print(row * column);\n                    System.out.print(" ");'),
                       ('< instead of <=', 'column <= size', 'column < size')],
    }
    for build in data['builds']:
        cls = build['className']
        solution = source(f'solutions/{cls}.java')
        starter = source(f'practice/{cls}.java')
        checker = source(f'practice/Check{cls}.java')
        files = lambda code: {f'{cls}.java': code, f'Check{cls}.java': checker, **({'SecretNumber.java': secret} if cls == 'GuessingGame' else {})}
        run_folder(f'build-{cls}-reference', files(solution), f'Check{cls}', passes[cls])
        run_folder(f'build-{cls}-starter', files(starter), f'Check{cls}', None, exit_code=1, output_contains='NOT YET: case 1')
        for label, old, new in mistakes[cls]:
            assert solution.count(old) == 1, f'{cls} mutation anchor missing: {label}'
            run_folder(f'build-{cls}-mistake-{label.replace(" ", "-").replace("<", "lt").replace(">", "gt").replace("=", "eq")}',
                       files(solution.replace(old, new)), f'Check{cls}', None, exit_code=1, output_contains='NOT YET')
        check(f'Check{cls}' in build_commands_text(build), f'Build {build["number"]} shows the commands to run Check{cls}.')

    # The sample runs printed in the build room are real: replay each one, putting each
    # typed line back after the prompt that asked for it, and compare with the card.
    prompts = {'Choice:', 'Amount:', 'Score 1:', 'Score 2:', 'Score 3:', 'Guess:', 'Table size:'}
    replays = {'UnitConverter': (None, '1\n125\n'), 'GradeCalculator': (None, '70\n70\n69\n'),
               'GuessingGame': ('37', '50\n25\n37\n'), 'TimesTable': (None, '3\n')}
    for build in data['builds']:
        cls = build['className']
        secret_value, lines = replays[cls]
        command = [java] + ([f'-Dsecret={secret_value}'] if secret_value else []) + ['-cp', '.', cls]
        ran = subprocess.run(command, cwd=QA / f'build-{cls}-reference', input=lines, capture_output=True, text=True, timeout=15)
        typed, rebuilt = lines.strip().split('\n'), []
        for line in ran.stdout.replace('\r\n', '\n').strip().split('\n'):
            rebuilt.append(line)
            if line in prompts:
                rebuilt.append(typed.pop(0))
        check(rebuilt == build['transcript'].split('\n') and not typed, f'Build {build["number"]} sample run matches a real run of the reference.')

    harness = 'public class SecretRange {\n    public static void main(String[] args) {\n        int low = 1000, high = -1;\n        for (int i = 0; i < 2000; i++) {\n            int n = SecretNumber.pick();\n            low = Math.min(low, n);\n            high = Math.max(high, n);\n        }\n        System.out.println(low >= 1 && high <= 100 && high > low);\n    }\n}\n'
    run_folder('build-secret-range', {'SecretNumber.java': secret, 'SecretRange.java': harness}, 'SecretRange', 'true')
    check((ROOT / 'java/practice/BuildsRecord.md').exists(), 'BuildsRecord.md is supplied in the practice pack.')


def verify_plan(check, ROOT):
    """The 120-day plan: right rhythm, every lesson step once, every link real, and up to date."""
    import re
    plan = json.loads((ROOT / 'content/block1-calendar.json').read_text(encoding='utf-8'))
    days = plan['days']
    check([d['day'] for d in days] == list(range(1, 121)), 'The plan has days 1 to 120 in order.')
    check(all(d['kind'] == ('review' if d['day'] % 7 == 6 else 'challenge' if d['day'] % 7 == 0 else 'learn') for d in days[:119]) and days[119]['kind'] == 'finish',
          'Every week is five learning days, then a revision day, then an algorithm day; day 120 is the finish line.')
    check(sum(1 for d in days for t in d['tasks'] if d['kind'] == 'learn' and not t.get('extra')) == plan['stepsScheduled'], 'Every lesson step is scheduled exactly once.')
    html = (ROOT / 'site/index.html').read_text(encoding='utf-8')
    views = set(re.findall(r'data-view="([^"]+)"', html))
    ids = set(re.findall(r'\bid="([^"]+)"', html)) | set(re.findall(r'data-foundation-step="([^"]+)"', html))
    broken = [(d['day'], t['route']) for d in days for t in d['tasks']
              if t['route'].split('/')[0] not in views or ('/' in t['route'] and t['route'].split('/', 1)[1] not in ids)]
    broken += [(d['day'], x) for d in days for x in d['drills'] if x not in ids]
    check(not broken, f'All {sum(len(d["tasks"]) + len(d["drills"]) for d in days)} plan links lead to real pages, steps and drills. Broken: {broken[:5]}')
    bank = {d['id']: d['unit'] for d in json.loads((ROOT / 'content/block1-drills.json').read_text(encoding='utf-8'))['drills']}
    seen, early = set(), []
    for d in days:
        seen |= set(d['units'])
        early += [(d['day'], x) for x in d['drills'] if bank[x] not in seen]
    check(not early, 'No plan day gives a drill before its unit has started.')
    articles = re.findall(r'data-plan-day="(\d+)" data-plan-stages="(\d+)"', html)
    check(len(articles) == 120 and all(int(s) == len(days[int(n) - 1]['tasks']) + len(days[int(n) - 1]['drills']) + 2 for n, s in articles),
          'Course navigation has a player for all 120 days: a briefing, one stage per task or drill, and a finish check.')
    stage_routes = re.findall(r'data-plan-route="([^"]+)"', html)
    check(stage_routes == [r for d in days for r in [t['route'] for t in d['tasks']] + [f'drills/{x}' for x in d['drills']]],
          'Every day shows its tasks and drills in the planned order.')
    tests = json.loads((ROOT / 'content/day-tests.json').read_text(encoding='utf-8'))['days']
    check(html.count('data-plan-finish=') == 120 and html.count('data-plan-test="') == len(tests)
          and html.count('data-plan-donewhen') == sum(len(d['doneWhen']) for d in days if str(d['day']) not in tests),
          'Every day ends with its own written test before the next day unlocks.')
    before = (ROOT / 'content/block1-calendar.json').read_text(encoding='utf-8')
    import subprocess, sys
    subprocess.run([sys.executable, str(ROOT / 'scripts/calendar_plan.py')], check=True, capture_output=True)
    check((ROOT / 'content/block1-calendar.json').read_text(encoding='utf-8') == before, 'The saved plan matches a fresh run of the plan generator.')


def verify_depth(check, ROOT, javac, java, QA):
    """Every 'same idea elsewhere' program runs in Java, Python and Node.js with exactly its stated output."""
    import shutil, subprocess, sys
    depth = json.loads((ROOT / 'content/block1-depth.json').read_text(encoding='utf-8'))
    course = json.loads((ROOT / 'content/course.json').read_text(encoding='utf-8'))
    check({u['route'] for u in course['units']} == set(depth['units']), 'Every Block 1 unit has a Go deeper section.')
    node = shutil.which('node')
    for route, entry in depth['units'].items():
        check(len(entry['underTheHood']) >= 2, f'{route}: Under the hood has at least two paragraphs.')
        e = entry.get('elsewhere')
        if not e:
            check(bool(entry.get('same')) and bool(entry.get('different')), f'{route}: a no-code unit still says what is universal and what differs.')
            continue
        stdin = e.get('stdin', '')
        folder = QA / f'depth-{route}'
        folder.mkdir(parents=True, exist_ok=True)
        body = '\n'.join('        ' + line for line in e['java'].splitlines())
        methods = '\n'.join('    ' + line for line in e.get('javaMethods', '').splitlines())
        source = (e.get('javaImports', '') + '\n' if e.get('javaImports') else '') + f'public class Depth {{\n{methods}\n    public static void main(String[] args) {{\n{body}\n    }}\n}}\n'
        (folder / 'Depth.java').write_text(source, encoding='utf-8')
        compiled = subprocess.run([javac, '--release', '21', 'Depth.java'], cwd=folder, capture_output=True, text=True, timeout=60)
        check(compiled.returncode == 0, f'{route}: the Java example compiles. {compiled.stderr}')
        runs = {'java': subprocess.run([java, 'Depth'], cwd=folder, input=stdin, capture_output=True, text=True, timeout=60),
                'python': subprocess.run([sys.executable, '-I', '-c', e['python']], input=stdin, capture_output=True, text=True, timeout=60)}
        if node:
            runs['javascript'] = subprocess.run([node, '-e', e['javascript']], input=stdin, capture_output=True, text=True, timeout=60)
        for language, ran in runs.items():
            actual = ran.stdout.replace('\r\n', '\n').strip()
            check(ran.returncode == 0 and actual == e['outputs'][language],
                  f'{route}: the {language} example prints exactly its stated output. Got {actual!r}, stated {e["outputs"][language]!r}. {ran.stderr[:200]}')


def verify_practice(check, ROOT):
    """Fill-the-gaps and Prove-it content is exactly what a fresh JDK 21 run produces, and is on every unit."""
    import subprocess, sys
    path = ROOT / 'content/block1-practice.json'
    before = path.read_text(encoding='utf-8')
    subprocess.run([sys.executable, str(ROOT / 'scripts/practice_ladder.py')], check=True, capture_output=True)
    check(path.read_text(encoding='utf-8') == before, 'Fill-the-gaps and Prove-it outputs match a fresh JDK 21 run.')
    units = json.loads(before)['units']
    check(len(units) == 20 and all('faded' in u and 'prove' in u for u in units.values()), 'All 20 Java units have both a fill-the-gaps step and a Prove-it task.')
    check(all(1 <= len(u['faded']['blanks']) <= 3 for u in units.values()), 'Each fill-the-gaps program has one to three blanks.')
    html = (ROOT / 'site/index.html').read_text(encoding='utf-8')
    check(html.count('practice-ladder faded-step') == 20 and html.count('practice-ladder prove-step') == 20, 'Every Java unit page shows both practice blocks.')
