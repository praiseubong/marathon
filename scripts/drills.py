"""Generate the Block 1 micro-drill bank and derive every answer by running JDK 21.

Each drill shows a short Java fragment. Its answer is never typed by hand: the
fragment (or an instrumented copy that counts loop work) is compiled and run, and
the real output becomes the key. Drills are tagged with the unit that teaches all
the syntax they use, so a learner meets a drill only after its prerequisites.

Usage:  py -3.14 scripts/drills.py          (writes content/block1-drills.json)
"""
from pathlib import Path
import json
import os
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'content/block1-drills.json'

UNITS = {
    '03': 'Variables & assignment', '04': 'Arithmetic & integer division', '05': 'Types & conversions',
    '07': 'Comparisons & booleans', '08': 'Decisions with if/else', '11': 'Repetition with while',
    '12': 'Counted loops with for', '13': 'Input loops & do/while', '14': 'Nested loops & loop control',
    '19': 'Updates, ++ and switch', '20': 'Primitives, chars & bits', '21': 'Algorithm traces',
}
KINDS = {
    'predict': 'Predict the output', 'count': 'Count the work', 'bug': 'Find the off-by-one',
}

drills = []


def add(unit, kind, code, prompt, explanation, run=None, answer_prefix=''):
    """run: Java statements whose output is the answer; defaults to the shown code."""
    drills.append({'unit': unit, 'kind': kind, 'code': code.strip('\n'), 'prompt': prompt,
                   'explanation': explanation, 'run': (run or code).strip('\n'), 'answerPrefix': answer_prefix})


PRINT = 'What does this print? Write every line before you check.'

# ---- Unit 03: values are copied, assignments run in order -------------------------------
for a, k in [(3, 4), (5, 2), (7, 10), (0, 6), (12, 1)]:
    add('03', 'predict', f'''int a = {a};
int b = a;
a = a + {k};
b = b * 2;
System.out.println(a);
System.out.println(b);''', PRINT,
        f'b received a copy of {a} when it was declared. Changing a later does not change b, so b doubles the copy.')
for x, y in [(4, 9), (1, 2), (8, 3)]:
    add('03', 'predict', f'''int x = {x};
int y = {y};
x = y;
y = x;
System.out.println(x);
System.out.println(y);''', PRINT,
        f'x = y replaces {x} with {y}, so the original {x} is gone before y = x runs. Both end as {y}. A swap needs a third variable to keep the old value.')
for start, steps in [(10, (3, -5, 2)), (0, (7, 7, -1)), (4, (-4, 10, 1))]:
    lines = [f'int total = {start};'] + [f'total = total + ({s});' for s in steps] + ['System.out.println(total);']
    add('03', 'predict', '\n'.join(lines), PRINT,
        'Each assignment reads the current total, adds, and stores the result. Trace it in a value table one line at a time.')

# ---- Unit 04: integer division, remainder, precedence -----------------------------------
for expr, why in [
    ('17 / 5', 'Both operands are int, so the fraction is discarded: 17 / 5 is 3.'),
    ('17 % 5', 'Remainder: 5 fits 3 times into 17 (15), leaving 2.'),
    ('5 / 2', 'int division discards the .5.'),
    ('2 / 5', '5 does not fit into 2 at all, so int division gives 0.'),
    ('20 % 4', 'An exact fit leaves remainder 0.'),
    ('3 % 7', 'When the left value is smaller, the remainder is the left value itself.'),
    ('2 + 3 * 4', '* is done before +: 3 * 4 is 12, then 2 + 12.'),
    ('(2 + 3) * 4', 'Parentheses first: 5 * 4.'),
    ('10 - 4 - 3', 'Same-level operators run left to right: (10 - 4) - 3.'),
    ('20 / 2 * 5', '/ and * share a level and run left to right: (20 / 2) * 5.'),
    ('20 / (2 * 5)', 'Parentheses first: 20 / 10.'),
    ('29 / 4 * 4', '29 / 4 is 7 (int), then 7 * 4 is 28, not 29.'),
    ('29 - 29 / 4 * 4', 'This rebuilds the remainder by hand: 29 - 28.'),
    ('(29 + 4 - 1) / 4', 'Adding (divisor - 1) before int division rounds up: full groups needed for 29 items is 8.'),
    ('7 + 8 / 2', '/ before +: 8 / 2 is 4, then 7 + 4.'),
    ('(7 + 8) / 2', 'Parentheses first: 15 / 2 in int division is 7.'),
    ('100 % 10 + 100 / 10', '100 % 10 is 0 and 100 / 10 is 10.'),
    ('365 / 7', '52 full weeks in 365 days.'),
    ('365 % 7', '365 days is 52 weeks and 1 extra day.'),
    ('-7 / 2', 'Java int division truncates toward zero, so -3.5 becomes -3.'),
]:
    add('04', 'predict', f'System.out.println({expr});', 'What does this print?', why)
for items, size in [(29, 6), (24, 6), (5, 6), (0, 6)]:
    add('04', 'predict', f'''int beads = {items};
int perBracelet = {size};
System.out.println(beads / perBracelet);
System.out.println(beads % perBracelet);''', PRINT,
        f'/ gives the number of full bracelets and % the beads left over. Check: full * {size} + leftover = {items}.')

# ---- Unit 05: types, casts, precision, overflow -----------------------------------------
for code, why in [
    ('double average = 7 / 2;\nSystem.out.println(average);', '7 / 2 is int division (3) BEFORE the result is stored, then widened to 3.0.'),
    ('double average = (double) 7 / 2;\nSystem.out.println(average);', 'The cast converts 7 first, so the division is done in double: 3.5.'),
    ('double average = (double) (7 / 2);\nSystem.out.println(average);', 'The parentheses force int division first (3); the cast only widens 3 to 3.0.'),
    ('double average = 7.0 / 2;\nSystem.out.println(average);', '7.0 is a double literal, so the division keeps the fraction.'),
    ('int whole = (int) 3.99;\nSystem.out.println(whole);', 'A cast to int truncates; it does not round.'),
    ('int whole = (int) -3.99;\nSystem.out.println(whole);', 'Truncation goes toward zero, so -3.99 becomes -3.'),
    ('System.out.println(0.1 + 0.2);', 'Most decimal fractions cannot be stored exactly in binary, so the sum is very slightly off.'),
    ('System.out.println(0.1 + 0.2 == 0.3);', 'Because of the tiny representation error, == on doubles is unreliable. Compare with a tolerance instead.'),
    ('int big = 2147483647;\nbig = big + 1;\nSystem.out.println(big);', 'int cannot hold more than 2147483647. Adding 1 wraps around to the most negative int, silently.'),
    ('int area = 50000 * 50000;\nSystem.out.println(area);', 'The true answer, 2,500,000,000, is larger than int allows, so it overflows and wraps.'),
    ('long area = 50000 * 50000;\nSystem.out.println(area);', 'Storing into long is too late: the multiplication was already done in int and overflowed.'),
    ('long area = 50000L * 50000;\nSystem.out.println(area);', 'The L makes one operand long, so the multiplication is done in long and fits.'),
]:
    add('05', 'predict', code, PRINT, why)
# Joining text with + is first explained in Unit 14, so these String drills are filed there.
for code, why in [
    ('String text = "11";\nint number = 11;\nSystem.out.println(text + 1);\nSystem.out.println(number + 1);', 'With a String, + joins text ("111"). With an int, + adds (12).'),
    ('System.out.println(1 + 2 + "3");\nSystem.out.println("1" + 2 + 3);', '+ runs left to right. 1 + 2 is 3, then joins "3". In the second line text comes first, so everything after it is joined.'),
]:
    add('14', 'predict', code, PRINT, why)

# ---- Unit 07: comparisons, &&, ||, !, short circuit --------------------------------------
for p in [9, 10, 20, 21]:
    add('07', 'predict', f'''int pages = {p};
boolean inRange = pages >= 10 && pages <= 20;
System.out.println(inRange);
System.out.println(!inRange);''', PRINT,
        'Both limits are inclusive (>= and <=). Test the values just below, at and just above each limit.')
for w, d in [(500, 'local'), (2500, 'local'), (500, 'far')]:
    add('07', 'predict', f'''int weight = {w};
String place = "{d}";
boolean accepted = weight <= 2000 && place.equals("local");
boolean flagged = weight > 2000 || place.equals("far");
System.out.println(accepted);
System.out.println(flagged);''', PRINT,
        '&& is true only when both sides are true; || is true when at least one side is true. Use equals, not ==, to compare String contents.')
add('07', 'predict', '''int sessions = 0;
boolean good = sessions > 0 && 30 / sessions >= 5;
System.out.println(good);''', PRINT,
    '&& stops as soon as the left side is false, so 30 / sessions is never evaluated and no division by zero happens. This is short-circuit evaluation.')
add('07', 'predict', '''int sessions = 0;
boolean good = 30 / sessions >= 5 && sessions > 0;
System.out.println(good);''', 'What happens when this runs?',
    'Order matters. The division is on the left, so it runs first and divides by zero before the guard is checked. Put the guard first.',
    run='''int sessions = 0;
try {
    boolean good = 30 / sessions >= 5 && sessions > 0;
    System.out.println(good);
} catch (ArithmeticException e) {
    System.out.println("It stops with ArithmeticException: " + e.getMessage());
}''')
for a, b in [(5, 5), (5, 6)]:
    add('07', 'predict', f'''int a = {a};
int b = {b};
System.out.println(a == b);
System.out.println(a != b);
System.out.println(a < b || a > b);''', PRINT,
        '== compares values; != is its opposite. a < b || a > b means "different", so it always matches !=.')

# ---- Unit 08: chains, independent ifs, braces, stray semicolons --------------------------
for s in [80, 79, 60, 59, 100]:
    add('08', 'predict', f'''int score = {s};
if (score >= 80) {{
    System.out.println("A");
}} else if (score >= 60) {{
    System.out.println("B");
}} else {{
    System.out.println("C");
}}
System.out.println("done");''', PRINT,
        'An else-if chain runs only the FIRST true branch, then continues after the whole chain. "done" always prints.')
for s in [85, 65, 40]:
    add('08', 'predict', f'''int score = {s};
if (score >= 80) {{
    System.out.println("A");
}}
if (score >= 60) {{
    System.out.println("B");
}}
System.out.println("done");''', PRINT,
        'These are two separate ifs, not a chain. Each is tested on its own, so a high score can print both letters.')
for n in [3, 8]:
    add('08', 'predict', f'''int n = {n};
if (n > 5)
    System.out.println("big");
    System.out.println("checked");''', PRINT,
        'Without braces, only the ONE statement after if belongs to it. The indentation of "checked" is misleading; it always runs.')
for n in [3, 8]:
    add('08', 'predict', f'''int n = {n};
if (n > 5); {{
    System.out.println("big");
}}''', PRINT,
        'The semicolon after the condition is an empty statement and is the whole body of the if. The block underneath is not part of it, so "big" always prints.')

# ---- Unit 11: while loops, body visits and condition tests -------------------------------
for start, end, step in [(0, 3, 1), (1, 10, 3), (5, 5, 1), (2, 9, 2), (10, 4, 1)]:
    add('11', 'predict', f'''int i = {start};
while (i < {end}) {{
    System.out.println(i);
    i = i + {step};
}}
System.out.println("after the loop:");
System.out.println(i);''', PRINT,
        'Test, body, update, test again. When the test is false the body is skipped and the loop ends. A loop whose first test is false runs zero times.')
for start, end in [(0, 4), (3, 3), (1, 6)]:
    shown = f'''int i = {start};
while (i <= {end}) {{
    i = i + 1;
}}'''
    run = f'''int i = {start};
int tests = 0;
int visits = 0;
while (true) {{
    tests = tests + 1;
    if (!(i <= {end})) break;
    visits = visits + 1;
    i = i + 1;
}}
System.out.println("body visits: " + visits);
System.out.println("condition tests: " + tests);'''
    add('11', 'count', shown, 'How many times does the body run, and how many times is the condition tested?',
        'The condition is tested once before every body visit, plus one final time when it is false. So tests = visits + 1.', run=run)
for total, days in [(30, 3), (12, 4)]:
    add('11', 'predict', f'''int day = 1;
int total = 0;
while (day <= {days}) {{
    total = total + 10;
    day = day + 1;
}}
System.out.println(total);''', PRINT,
        f'The body runs once for each day from 1 through {days}, adding 10 each time.')

# ---- Unit 12: for-loop bounds (no ++ yet; it is taught in Unit 19) ------------------------
headers = [
    ('int i = 0; i < {n}; i = i + 1', 'Starts at 0, stops before {n}: exactly {n} visits. This is the most common counted loop.'),
    ('int i = 0; i <= {n}; i = i + 1', 'Starts at 0 and includes {n}: one extra visit. This is the classic off-by-one.'),
    ('int i = 1; i <= {n}; i = i + 1', 'Starts at 1 and includes {n}: exactly {n} visits.'),
    ('int i = 1; i < {n}; i = i + 1', 'Starts at 1 but stops before {n}: one visit short.'),
    ('int i = {n}; i > 0; i = i - 1', 'Counts down from {n} to 1: {n} visits.'),
    ('int i = 0; i < {n}; i = i + 2', 'Steps of 2 visit 0, 2, 4, ... while below {n}.'),
    ('int i = {n}; i < 3; i = i + 1', 'The first test is already false, so the body never runs.'),
]
for n in [5, 8]:
    for header, why in headers:
        h = header.format(n=n)
        add('12', 'count', f'for ({h}) {{\n    // body\n}}', 'How many times does the body run?', why.format(n=n),
            run=f'int visits = 0;\nfor ({h}) {{\n    visits = visits + 1;\n}}\nSystem.out.println(visits);')
for n in [4, 1, 0]:
    add('12', 'predict', f'''int total = 0;
for (int week = 1; week <= {n}; week = week + 1) {{
    total = total + week;
    System.out.println(total);
}}
System.out.println("final total:");
System.out.println(total);''', PRINT,
        'total is declared outside the loop, so it keeps growing and survives after it. week exists only inside the loop.')

# ---- Unit 13: do/while runs its body before the first test -------------------------------
for n, lim in [(3, 0), (0, 0), (5, 4)]:
    add('13', 'predict', f'''int n = {n};
do {{
    System.out.println(n);
    n = n - 1;
}} while (n > {lim});''', PRINT,
        'do/while runs the body first and tests afterwards, so it always runs at least once, even when the condition starts false.')
    add('13', 'predict', f'''int n = {n};
while (n > {lim}) {{
    System.out.println(n);
    n = n - 1;
}}''', PRINT,
        'A while loop tests first. Compare with the do/while version of the same numbers: they differ only when the first test is false.')

# ---- Unit 14: nested work, break and continue ---------------------------------------------
for rows, cols in [(3, 4), (2, 5), (0, 4), (4, 0)]:
    add('14', 'count', f'''for (int r = 0; r < {rows}; r = r + 1) {{
    for (int c = 0; c < {cols}; c = c + 1) {{
        // body
    }}
}}''', 'How many times does the inner body run?',
        'The inner loop restarts completely for every outer visit: rows times cols. If either is 0, the inner body never runs.',
        run=f'''int visits = 0;
for (int r = 0; r < {rows}; r = r + 1) {{
    for (int c = 0; c < {cols}; c = c + 1) {{
        visits = visits + 1;
    }}
}}
System.out.println(visits);''')
for n in [4, 6]:
    add('14', 'count', f'''for (int r = 0; r < {n}; r = r + 1) {{
    for (int c = 0; c < r; c = c + 1) {{
        // body
    }}
}}''', 'How many times does the inner body run?',
        'The inner bound depends on r: 0, then 1, then 2 ... visits. The total is 0 + 1 + ... + (n - 1), a triangle, not n * n.',
        run=f'''int visits = 0;
for (int r = 0; r < {n}; r = r + 1) {{
    for (int c = 0; c < r; c = c + 1) {{
        visits = visits + 1;
    }}
}}
System.out.println(visits);''')
for rows in [3, 2]:
    add('14', 'predict', f'''for (int r = 1; r <= {rows}; r = r + 1) {{
    for (int c = 1; c <= r; c = c + 1) {{
        System.out.print("*");
    }}
    System.out.println();
}}''', PRINT,
        'Row r prints r stars, then println ends the line. print does not end the line; println() with nothing inside does.')
add('14', 'predict', '''for (int seat = 1; seat <= 5; seat = seat + 1) {
    if (seat == 3) {
        continue;
    }
    System.out.println(seat);
}''', PRINT, 'continue skips the rest of this visit only. The loop goes on to the next seat.')
add('14', 'predict', '''for (int seat = 1; seat <= 5; seat = seat + 1) {
    if (seat == 3) {
        break;
    }
    System.out.println(seat);
}
System.out.println("end");''', PRINT, 'break leaves the loop completely. Execution continues after the loop.')
add('14', 'predict', '''for (int row = 1; row <= 2; row = row + 1) {
    for (int seat = 1; seat <= 3; seat = seat + 1) {
        if (seat == 2) {
            break;
        }
        System.out.println(row + "-" + seat);
    }
}''', PRINT, 'An unlabelled break leaves only the innermost loop. The outer loop carries on with the next row.')

# ---- Unit 19: ++/--, compound assignment, switch, ternary ---------------------------------
for code, why in [
    ('int a = 5;\nint b = a++;\nSystem.out.println(a);\nSystem.out.println(b);', 'Postfix a++ gives the OLD value (5) to b, then increases a.'),
    ('int a = 5;\nint b = ++a;\nSystem.out.println(a);\nSystem.out.println(b);', 'Prefix ++a increases a first, then gives the NEW value (6) to b.'),
    ('int x = 7;\nx += 3;\nx *= 2;\nSystem.out.println(x);', 'x += 3 means x = x + 3 (10); x *= 2 doubles it.'),
    ('int x = 7;\nx /= 2;\nSystem.out.println(x);', 'x /= 2 is int division: 7 / 2 is 3.'),
    ('int x = 10;\nx -= 3 + 2;\nSystem.out.println(x);', 'The whole right side is computed first: x = x - (3 + 2).'),
    ('int count = 3;\ncount--;\ncount--;\nSystem.out.println(count);', 'Each count-- subtracts 1.'),
    ('int seats = 0;\nString label = seats > 0 ? "open" : "full";\nSystem.out.println(label);', 'The ternary picks the first value when the condition is true, otherwise the second.'),
]:
    add('19', 'predict', code, PRINT, why)
for d in [1, 2, 3, 4]:
    add('19', 'predict', f'''int day = {d};
switch (day) {{
    case 1:
        System.out.println("one");
    case 2:
        System.out.println("two");
        break;
    case 3:
        System.out.println("three");
    default:
        System.out.println("other");
}}''', PRINT,
        'In a classic switch, execution falls through into the following cases until a break. case 1 has no break, so it continues into case 2.')
for d in [2, 6]:
    add('19', 'predict', f'''int day = {d};
String kind = switch (day) {{
    case 6, 7 -> "weekend";
    default -> "weekday";
}};
System.out.println(kind);''', PRINT, 'Arrow cases never fall through. The switch expression produces exactly one value.')
for i in [1, 4]:
    add('19', 'count', f'for (int i = {i}; i <= 10; i++) {{\n    // body\n}}', 'How many times does the body run?',
        'i++ adds 1 after each visit. Count the values from the start up to and including 10.',
        run=f'int visits = 0;\nfor (int i = {i}; i <= 10; i++) {{\n    visits++;\n}}\nSystem.out.println(visits);')

# ---- Unit 20: char codes and bitwise operators --------------------------------------------
for code, why in [
    ("char c = 'A';\nint code = c + 1;\nSystem.out.println(code);", "A char is stored as a number. 'A' is 65, so c + 1 is the int 66."),
    ("char c = 'A';\nSystem.out.println((char) (c + 1));", 'Casting 66 back to char gives the next letter.'),
    ("char digit = '7';\nSystem.out.println(digit - '0');", "Digit characters are consecutive, so '7' - '0' is the number 7."),
    ('System.out.println(6 & 3);', '6 is 110 and 3 is 011 in binary. & keeps bits set in both: 010.'),
    ('System.out.println(6 | 3);', '| keeps bits set in either: 111.'),
    ('System.out.println(6 ^ 3);', '^ keeps bits set in exactly one: 101.'),
    ('System.out.println(1 << 4);', 'Shifting left by 4 multiplies by 2 four times.'),
    ('System.out.println(40 >> 2);', 'Shifting right by 2 divides by 4 (for non-negative values).'),
    ('long big = 3_000_000_000L;\nSystem.out.println(big);', 'Underscores make long literals readable; they are ignored by the compiler.'),
]:
    add('20', 'predict', code, PRINT, why)

# ---- Unit 21: algorithm traces -------------------------------------------------------------
for n in [4096, 907, 0]:
    add('21', 'predict', f'''int n = {n};
int sum = 0;
while (n > 0) {{
    sum = sum + n % 10;
    n = n / 10;
}}
System.out.println(sum);''', PRINT,
        'n % 10 takes the last digit and n / 10 removes it. For 0 the loop never runs, so the sum stays 0.')
for a, b in [(48, 18), (17, 5), (12, 12)]:
    add('21', 'predict', f'''int a = {a};
int b = {b};
while (b != 0) {{
    int r = a % b;
    a = b;
    b = r;
    System.out.println(a + " " + b);
}}
System.out.println("gcd " + a);''', PRINT,
        'Each step replaces (a, b) with (b, a % b). Common divisors are preserved, and b shrinks until it is 0.')
for n in [6, 7]:
    add('21', 'predict', f'''int n = {n};
int count = 0;
for (int d = 1; d <= n; d++) {{
    if (n % d == 0) {{
        count++;
    }}
}}
System.out.println(count);''', PRINT, 'This counts the divisors of n. A prime has exactly 2: 1 and itself.')
for n in [4, 1]:
    add('21', 'predict', f'''long product = 1;
for (int k = 2; k <= {n}; k++) {{
    product = product * k;
}}
System.out.println(product);''', PRINT, 'Factorial starts the product at 1, not 0. For n below 2 the loop never runs, so the result is 1.')

# ---- Off-by-one: a requirement, a faulty loop, its real output ----------------------------
bugs = [
    ('12', 'Print the numbers 1 to 5.', 'for (int i = 1; i < 5; i = i + 1) {\n    System.out.println(i);\n}',
     '< 5 stops before 5. Fix: i <= 5. Always test the last value the requirement names.'),
    ('12', 'Print exactly 3 lines of "-".', 'for (int i = 0; i <= 3; i = i + 1) {\n    System.out.println("-");\n}',
     'Starting at 0 and including 3 gives 4 visits. Fix: i < 3 (or start at 1 with <= 3).'),
    ('12', 'Print the countdown 3, 2, 1.', 'for (int i = 3; i >= 0; i = i - 1) {\n    System.out.println(i);\n}',
     '>= 0 also prints 0. Fix: i > 0, or i >= 1.'),
    ('11', 'Add the days 1 through 4 (should be 10).', 'int day = 1;\nint total = 0;\nwhile (day < 4) {\n    total = total + day;\n    day = day + 1;\n}\nSystem.out.println(total);',
     'day 4 is never added. Fix: day <= 4. Check the endpoint with a tiny case you can add by hand.'),
    ('11', 'Count down from 3 and print "Go" once at the end.', 'int n = 3;\nwhile (n >= 0) {\n    System.out.println(n);\n    n = n - 1;\n}\nSystem.out.println("Go");',
     'The loop also prints 0. Fix: n > 0. Write the expected output first, then compare line by line.'),
    ('12', 'Print the even numbers from 2 to 10.', 'for (int i = 2; i < 10; i = i + 2) {\n    System.out.println(i);\n}',
     'Stops before 10. Fix: i <= 10. The last even value must pass the test.'),
    ('14', 'Print a 2-row by 3-seat grid of "#", one row per line.', 'for (int r = 0; r < 2; r = r + 1) {\n    for (int s = 0; s <= 3; s = s + 1) {\n        System.out.print("#");\n    }\n    System.out.println();\n}',
     'The inner loop runs 4 times per row. Fix: s < 3. Off-by-one errors in the inner loop are multiplied by the number of rows.'),
    ('21', 'Sum the numbers 1 to n for n = 5 (should be 15).', 'int n = 5;\nint sum = 0;\nfor (int k = 0; k < n; k++) {\n    sum = sum + k;\n}\nSystem.out.println(sum);',
     'k runs 0 to 4, so 5 is missing and 0 is added for nothing. Fix: k = 1; k <= n.'),
    ('11', 'Read until the counter reaches 3 attempts (3 lines).', 'int attempts = 0;\nwhile (attempts <= 3) {\n    System.out.println(attempts);\n    attempts = attempts + 1;\n}',
     'Starting at 0 with <= 3 visits 0, 1, 2, 3: four attempts. Fix: < 3, or start at 1 with <= 3. Decide what the counter means first.'),
    ('14', 'Print a triangle of 3 rows: *, **, ***.', 'for (int r = 1; r <= 3; r = r + 1) {\n    for (int c = 1; c < r; c = c + 1) {\n        System.out.print("*");\n    }\n    System.out.println();\n}',
     'c < r prints one star too few on every row, so row 1 is empty. Fix: c <= r.'),
]
for unit, requirement, code, why in bugs:
    add(unit, 'bug', code, f'Requirement: {requirement} What does this code actually print, and what is the smallest fix?', why)

# =========================== Second batch (16 November 2026) ===========================
# More practice per unit, using only syntax each unit has taught.

# Unit 03: longer chains and a three-value rotation.
for a, b in [(2, 9), (6, 6), (10, 1), (0, 4), (15, 5)]:
    add('03', 'predict', f'''int a = {a};
int b = {b};
a = a + b;
b = a - b;
a = a - b;
System.out.println(a);
System.out.println(b);''', PRINT,
        'Trace a and b in a table. Each line uses the values stored at that moment, so after three lines the two values have swapped without a third variable.')
for x, y, z in [(1, 2, 3), (7, 0, 4), (5, 5, 9)]:
    add('03', 'predict', f'''int x = {x};
int y = {y};
int z = {z};
int keep = x;
x = y;
y = z;
z = keep;
System.out.println(x);
System.out.println(y);
System.out.println(z);''', PRINT,
        'keep saves the old x before it is overwritten, so the values rotate one place: x gets y, y gets z, z gets the old x.')
for start in [5, 0, -3]:
    add('03', 'predict', f'''int score = {start};
score = score * 2;
score = score - 1;
score = score * score;
System.out.println(score);''', PRINT,
        'Each line reads the current score, calculates, then replaces it. score * score squares the value stored at that moment.')

# Unit 04: remainder and division as tools.
for expr, why in [
    ('14 % 2', 'An even number leaves remainder 0 when divided by 2.'),
    ('15 % 2', 'An odd number leaves remainder 1 when divided by 2. This is how a program tests for odd and even.'),
    ('4096 % 10', '% 10 gives the last digit of a whole number.'),
    ('4096 / 10', '/ 10 removes the last digit.'),
    ('4096 / 100 % 10', '/ 100 drops two digits (40), then % 10 takes the last of those: the hundreds digit.'),
    ('3725 / 60', '3725 seconds hold 62 full minutes.'),
    ('3725 % 60', 'After 62 full minutes, 5 seconds are left.'),
    ('100 / 7 * 7 + 100 % 7', '(a / b) * b + a % b always rebuilds a: 98 + 2.'),
    ('1 + 2 * 3 - 4 / 2', '* and / first: 2 * 3 = 6 and 4 / 2 = 2, then left to right: 1 + 6 - 2.'),
    ('(1 + 2) * (3 - 4) / 2', 'Parentheses first: 3 * -1 = -3, then -3 / 2 truncates toward zero to -1.'),
    ('8 / 3 + 8 % 3', '8 / 3 is 2 and 8 % 3 is 2.'),
    ('0 % 5', '0 divided by 5 leaves nothing over.'),
    ('17 % 1', 'Everything divides exactly by 1.'),
    ('2 * 3 % 4', '* and % share a level and run left to right: 6 % 4.'),
    ('2 * (3 % 4)', 'Parentheses first: 3 % 4 is 3, then 2 * 3.'),
]:
    add('04', 'predict', f'System.out.println({expr});', 'What does this print?', why)
for seats, per_row in [(26, 4), (30, 6), (3, 10)]:
    add('04', 'predict', f'''int seats = {seats};
int perRow = {per_row};
int fullRows = seats / perRow;
int extra = seats % perRow;
int rowsNeeded = (seats + perRow - 1) / perRow;
System.out.println(fullRows);
System.out.println(extra);
System.out.println(rowsNeeded);''', PRINT,
        'Full rows round down; rows needed rounds up. They differ only when there is a part-filled row (extra is not 0).')

# Unit 05: widening, narrowing and conversion order.
for code, why in [
    ('int whole = 5;\ndouble wide = whole;\nSystem.out.println(wide);', 'int widens to double automatically, and a double always prints with a decimal point.'),
    ('double price = 0.29;\nint cents = (int) (price * 100);\nSystem.out.println(cents);', '0.29 * 100 is stored as 28.999999999999996, and the cast truncates it to 28, so a cent is lost. Money is unsafe in double.'),
    ('int total = 10;\nint count = 4;\ndouble average = total / count;\nSystem.out.println(average);', 'Both operands are int, so 10 / 4 is 2 before widening to 2.0.'),
    ('int total = 10;\nint count = 4;\ndouble average = (double) total / count;\nSystem.out.println(average);', 'Converting one operand first keeps the fraction: 2.5.'),
    ('double d = 7.9;\nint i = (int) d;\ndouble back = i;\nSystem.out.println(back);', 'The cast threw away .9 for good. Widening back gives 7.0, not 7.9.'),
    ('long big = 3_000_000_000L;\nint small = (int) big;\nSystem.out.println(small);', 'Narrowing keeps only the low 32 bits, so a value too big for int comes out as an unrelated, even negative, number.'),
    ('int min = -2147483648;\nmin = min - 1;\nSystem.out.println(min);', 'Overflow works downwards too: one below the smallest int wraps to the largest.'),
    ('System.out.println(1.0 / 3 * 3);', 'This one happens to come out exact. Do not rely on luck: the next drill shows a case that does not.'),
    ('System.out.println(0.1 * 3);', '0.1 cannot be stored exactly, and multiplying shows the error.'),
    ('System.out.println(10 / 4 * 1.0);', 'Left to right: 10 / 4 is int division (2), then 2 * 1.0 is 2.0. The double arrived too late.'),
]:
    add('05', 'predict', code, PRINT, why)

# Unit 07: ranges, De Morgan and short circuit.
for t in [-5, 0, 18, 35, 36]:
    add('07', 'predict', f'''int temp = {t};
boolean comfortable = temp >= 18 && temp <= 35;
boolean extreme = temp < 0 || temp > 35;
System.out.println(comfortable);
System.out.println(extreme);''', PRINT,
        'Work each comparison out separately, then combine. A value can be neither comfortable nor extreme.')
for a, b in [(True, True), (True, False), (False, False)]:
    ja, jb = str(a).lower(), str(b).lower()
    add('07', 'predict', f'''boolean a = {ja};
boolean b = {jb};
System.out.println(!(a && b));
System.out.println(!a || !b);
System.out.println(!(a || b));
System.out.println(!a && !b);''', PRINT,
        "De Morgan's laws: NOT (a AND b) equals (NOT a) OR (NOT b), and NOT (a OR b) equals (NOT a) AND (NOT b). Lines 1-2 always match, and so do lines 3-4.")
for n in [4, 7]:
    add('07', 'predict', f'''int n = {n};
boolean even = n % 2 == 0;
boolean small = n < 5;
System.out.println(even && small);
System.out.println(even || small);
System.out.println(even != small);''', PRINT,
        'Compute each boolean first. != between two booleans is true exactly when they differ.')

# Unit 08: nested decisions and the dangling else.
for x, y in [(5, 5), (5, -1), (-2, 3), (-2, -3)]:
    add('08', 'predict', f'''int x = {x};
int y = {y};
if (x > 0) {{
    if (y > 0) {{
        System.out.println("both positive");
    }} else {{
        System.out.println("only x");
    }}
}} else if (y > 0) {{
    System.out.println("only y");
}} else {{
    System.out.println("neither");
}}''', PRINT, 'Follow one path: the outer test chooses a branch, and only then is the inner test checked.')
for x in [5, -5]:
    add('08', 'predict', f'''int x = {x};
int y = -1;
if (x > 0)
    if (y > 0)
        System.out.println("A");
else
    System.out.println("B");
System.out.println("end");''', PRINT,
        'Dangling else: without braces, an else belongs to the nearest if, here (y > 0), whatever the indentation suggests. Braces remove the doubt.')
for age in [12, 13, 19, 20]:
    add('08', 'predict', f'''int age = {age};
String group;
if (age < 13) {{
    group = "child";
}} else if (age <= 19) {{
    group = "teen";
}} else {{
    group = "adult";
}}
System.out.println(group);''', PRINT, 'Check both edges of the middle band: 13 and 19 are teen; 12 and 20 are not.')

# Unit 11: progress, accumulation and stopping.
for n in [10, 7, 1]:
    add('11', 'predict', f'''int n = {n};
int steps = 0;
while (n > 1) {{
    n = n / 2;
    steps = steps + 1;
}}
System.out.println(steps);''', PRINT,
        'Halving until 1 counts how many times n can be divided by 2. Doubling n adds only about one more step: the idea behind binary search in Block 2.')
for target in [10, 1, 0]:
    add('11', 'predict', f'''int total = 0;
int next = 1;
while (total < {target}) {{
    total = total + next;
    next = next + 1;
}}
System.out.println(total);
System.out.println(next);''', PRINT,
        'The loop stops the first time total reaches the target. Trace total and next together, and remember the final false test.')
for start, step in [(20, 3), (9, 9)]:
    add('11', 'predict', f'''int left = {start};
while (left > 0) {{
    System.out.println(left);
    left = left - {step};
}}''', PRINT, 'The loop stops as soon as left is 0 or below, so the last printed value is the last positive one.')

# Unit 12: more bounds, and accumulations in counted loops.
for n in [3, 10]:
    for header, why in headers:
        h = header.format(n=n)
        add('12', 'count', f'for ({h}) {{\n    // body\n}}', 'How many times does the body run?', why.format(n=n),
            run=f'int visits = 0;\nfor ({h}) {{\n    visits = visits + 1;\n}}\nSystem.out.println(visits);')
for n in [5, 3]:
    add('12', 'predict', f'''int product = 1;
for (int k = 1; k <= {n}; k = k + 1) {{
    product = product * 2;
}}
System.out.println(product);''', PRINT, 'Doubling n times starting from 1 gives 2 to the power n.')
    add('12', 'predict', f'''for (int k = {n}; k >= 1; k = k - 1) {{
    System.out.println(k * k);
}}''', PRINT, 'A countdown visits the same values as a count-up, in reverse order.')

# Unit 13: sentinel shapes.
for first in [0, 4]:
    add('13', 'predict', f'''int value = {first};
int count = 0;
while (value != 0) {{
    count = count + 1;
    value = value - 1;
}}
System.out.println(count);''', PRINT, 'A loop that tests before the body runs zero times when the first value is already the stop value.')
    add('13', 'predict', f'''int value = {first};
int count = 0;
do {{
    count = count + 1;
    value = value - 1;
}} while (value > 0);
System.out.println(count);''', PRINT, 'do/while counts at least once, even when the first value should stop it. Choose do/while only when one visit is always correct.')

# Unit 14: more nested shapes, joining text, break/continue.
for n in [3, 4]:
    for inner, why in [('c <= r', 'Row r runs r times: 1 + 2 + ... + n.'), ('c < n', 'Every row runs n times: n * n.'),
                       ('c = r', 'Row r starts at c = r, so it runs n - r times: n + (n - 1) + ... + 1.')]:
        if inner == 'c = r':
            loop = f'for (int c = r; c < {n}; c = c + 1)'
        elif inner == 'c <= r':
            loop = 'for (int c = 0; c <= r; c = c + 1)'
        else:
            loop = f'for (int c = 0; c < {n}; c = c + 1)'
        add('14', 'count', f'''for (int r = 0; r < {n}; r = r + 1) {{
    {loop} {{
        // body
    }}
}}''', 'How many times does the inner body run?', why,
            run=f'''int visits = 0;
for (int r = 0; r < {n}; r = r + 1) {{
    {loop} {{
        visits = visits + 1;
    }}
}}
System.out.println(visits);''')
for rows in [3, 2]:
    add('14', 'predict', f'''for (int r = 1; r <= {rows}; r = r + 1) {{
    String line = "";
    for (int c = 1; c <= r; c = c + 1) {{
        line = line + c;
    }}
    System.out.println(line);
}}''', PRINT, 'line starts empty on every row and joins one number per inner visit. + with a String joins rather than adds.')
for skip in [2, 4]:
    add('14', 'predict', f'''int total = 0;
for (int k = 1; k <= 5; k = k + 1) {{
    if (k % {skip} == 0) {{
        continue;
    }}
    total = total + k;
}}
System.out.println(total);''', PRINT, 'continue skips the addition for multiples, but the loop still visits every k.')
add('14', 'predict', '''int found = -1;
for (int k = 1; k <= 10; k = k + 1) {
    if (k * k > 20) {
        found = k;
        break;
    }
}
System.out.println(found);''', PRINT, 'break stops at the FIRST match, so later matches are never seen. found keeps that first value.')

# Unit 19: shorthand and switch.
for code, why in [
    ('int i = 3;\nint j = i++ + i;\nSystem.out.println(j);', 'i++ gives 3 and then i becomes 4, so the right operand is 4: 3 + 4. Avoid writing this in real code.'),
    ('int i = 3;\nint j = ++i + i;\nSystem.out.println(j);', '++i makes i 4 first, then both operands read 4.'),
    ('int x = 5;\nx *= 2 + 3;\nSystem.out.println(x);', 'The whole right side is evaluated first: x = x * (2 + 3).'),
    ('int x = 17;\nx %= 5;\nSystem.out.println(x);', 'x %= 5 means x = x % 5.'),
    ('int count = 0;\nfor (int k = 0; k < 4; k++) {\n    count += k;\n}\nSystem.out.println(count);', 'k is 0, 1, 2, 3, and += adds each.'),
    ('int a = 4;\nint b = 9;\nint larger = a > b ? a : b;\nSystem.out.println(larger);', 'The ternary picks a if a > b is true, otherwise b.'),
    ('int n = 0;\nString word = n == 1 ? "item" : "items";\nSystem.out.println(n);\nSystem.out.println(word);', 'Only exactly 1 is singular; 0 is plural in English.'),
]:
    add('19', 'predict', code, PRINT, why)
for level in [2, 4, 5]:
    add('19', 'predict', f'''int level = {level};
switch (level) {{
    case 1:
    case 2:
        System.out.println("strong");
        break;
    case 3:
    case 4:
        System.out.println("pass");
    default:
        System.out.println("check");
}}''', PRINT, 'Stacked cases share one body. The body for 3 and 4 has no break, so it falls through into default as well.')

# Unit 20: chars and bits.
for code, why in [
    ("char c = 'a';\nSystem.out.println((char) (c - 32));", "Lower-case letters are 32 code units after upper-case ones in the basic Latin range, so 'a' - 32 is 'A'."),
    ("char c = 'z';\nSystem.out.println(c - 'a' + 1);", "'z' - 'a' is 25, so this gives the letter's position in the alphabet: 26."),
    ("System.out.println('A' + 'B');", 'Two chars added with + are numbers (65 + 66), not text.'),
    ('System.out.println(5 & 1);', 'x & 1 keeps only the lowest bit: 1 for odd numbers, 0 for even.'),
    ('System.out.println(12 & 1);', '12 is even, so its lowest bit is 0.'),
    ('System.out.println(~0);', '~ flips every bit; all ones in two\'s complement is -1.'),
    ('System.out.println(3 << 2);', 'Shifting left by 2 multiplies by 4.'),
    ('int flags = 0;\nflags = flags | 4;\nflags = flags | 1;\nSystem.out.println(flags);', '| switches bits on: 100 | 001 = 101, which is 5.'),
    ('int flags = 7;\nflags = flags & ~2;\nSystem.out.println(flags);', '& ~2 switches bit 2 off: 111 becomes 101.'),
]:
    add('20', 'predict', code, PRINT, why)

# Unit 21: reverse a sequence of digits, counting digits, primes, GCD by subtraction, FizzBuzz.
for n in [1234, 907, 5]:
    add('21', 'predict', f'''int n = {n};
int reversed = 0;
while (n > 0) {{
    reversed = reversed * 10 + n % 10;
    n = n / 10;
}}
System.out.println(reversed);''', PRINT,
        'Each step moves the last digit of n onto the end of reversed. This reverses a sequence without storing it. A trailing zero disappears, because 0709 is just 709.')
for n in [0, 9, 10000]:
    add('21', 'predict', f'''int n = {n};
int digits = 1;
while (n >= 10) {{
    n = n / 10;
    digits++;
}}
System.out.println(digits);''', PRINT, 'Starting at 1 handles 0, which has one digit. Each division removes one more digit.')
for n in [9, 13, 25]:
    add('21', 'predict', f'''int n = {n};
boolean prime = n >= 2;
for (int d = 2; d * d <= n; d++) {{
    if (n % d == 0) {{
        prime = false;
        break;
    }}
}}
System.out.println(prime);''', PRINT, 'Only divisors up to the square root need checking. d * d <= n (not <) matters for squares such as 9 and 25.')
for a, b in [(12, 18), (7, 21), (9, 4)]:
    add('21', 'predict', f'''int a = {a};
int b = {b};
int steps = 0;
while (a != b) {{
    if (a > b) {{
        a = a - b;
    }} else {{
        b = b - a;
    }}
    steps++;
}}
System.out.println(a);
System.out.println(steps);''', PRINT, 'GCD by subtraction: replace the larger value with the difference. It gives the same answer as the modulo version, in more steps.')
for lo, hi in [(9, 15), (1, 5)]:
    add('21', 'predict', f'''for (int k = {lo}; k <= {hi}; k++) {{
    if (k % 15 == 0) {{
        System.out.println("FizzBuzz");
    }} else if (k % 3 == 0) {{
        System.out.println("Fizz");
    }} else if (k % 5 == 0) {{
        System.out.println("Buzz");
    }} else {{
        System.out.println(k);
    }}
}}''', PRINT, 'The 15 test must come first. If the 3 test came first, 15 would print Fizz and the FizzBuzz branch would never run.')
for vals in [(4, 9, 2), (5, 5, 1)]:
    add('21', 'predict', f'''int a = {vals[0]};
int b = {vals[1]};
int c = {vals[2]};
int max = a;
if (b > max) {{
    max = b;
}}
if (c > max) {{
    max = c;
}}
System.out.println(max);''', PRINT, 'Start with the first value as the best so far, then let each later value replace it only if it is larger.')

more_bugs = [
    ('04', 'Print the number of full boxes of 6 needed for 20 eggs, rounding up (should be 4).', 'int eggs = 20;\nint boxes = eggs / 6;\nSystem.out.println(boxes);',
     'Integer division rounds down to 3. Rounding up needs (eggs + 6 - 1) / 6.'),
    ('05', 'Print the average of 7 and 8 (should be 7.5).', 'int a = 7;\nint b = 8;\ndouble average = (a + b) / 2;\nSystem.out.println(average);',
     '(a + b) / 2 is int division before the result is stored. Fix: (a + b) / 2.0, or cast one operand first.'),
    ('08', 'Print "pass" for 50 or more and "fail" otherwise.', 'int score = 50;\nif (score > 50) {\n    System.out.println("pass");\n} else {\n    System.out.println("fail");\n}',
     '> 50 rejects exactly 50. Fix: >= 50. Always test the boundary value the requirement names.'),
    ('12', 'Print the 7 times table from 7 x 1 to 7 x 10 (ten lines).', 'for (int k = 1; k < 10; k = k + 1) {\n    System.out.println(7 * k);\n}',
     'Only nine lines: 70 is missing. Fix: k <= 10.'),
    ('14', 'Print 3 rows of exactly 4 stars.', 'for (int r = 1; r <= 3; r = r + 1) {\n    for (int c = 1; c <= 4; c = c + 1) {\n        System.out.print("*");\n    }\n}\nSystem.out.println();',
     'The println is outside the outer loop, so all 12 stars land on one line. Move it inside the outer loop, after the inner loop.'),
    ('21', 'Count the digits of 0 (should be 1).', 'int n = 0;\nint digits = 0;\nwhile (n > 0) {\n    n = n / 10;\n    digits++;\n}\nSystem.out.println(digits);',
     'The loop never runs for 0. Fix: start digits at 1 and loop while n >= 10.'),
]
for unit, requirement, code, why in more_bugs:
    add(unit, 'bug', code, f'Requirement: {requirement} What does this code actually print, and what is the smallest fix?', why)


def run_all(java_home):
    javac, java = str(java_home / 'bin/javac.exe'), str(java_home / 'bin/java.exe')
    if not Path(javac).exists():
        javac, java = shutil.which('javac'), shutil.which('java')
    methods = []
    for i, d in enumerate(drills):
        body = '\n'.join('        ' + line for line in d['run'].splitlines())
        methods.append(f'    static void d{i}() {{\n{body}\n    }}')
    calls = '\n'.join(f'        System.out.println("@@{i}");\n        d{i}();' for i in range(len(drills)))
    source = 'public class Drills {\n' + '\n'.join(methods) + f'\n    public static void main(String[] args) {{\n{calls}\n    }}\n}}\n'
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / 'Drills.java').write_text(source, encoding='utf-8')
        compiled = subprocess.run([javac, '-encoding', 'UTF-8', 'Drills.java'], cwd=tmp, capture_output=True, text=True)
        if compiled.returncode:
            raise SystemExit('Drill source failed to compile:\n' + compiled.stderr)
        version = subprocess.run([java, '-version'], capture_output=True, text=True).stderr.splitlines()[0]
        ran = subprocess.run([java, '-cp', tmp, 'Drills'], capture_output=True, text=True, timeout=60)
        if ran.returncode:
            raise SystemExit('Drill run failed:\n' + ran.stderr)
    chunks = ran.stdout.replace('\r\n', '\n').split('@@')[1:]
    assert len(chunks) == len(drills), 'Every drill must produce an output block.'
    for chunk in chunks:
        index, _, output = chunk.partition('\n')
        drills[int(index)]['answer'] = output.rstrip('\n')
    return version


def main():
    # Prefer JAVA_HOME only when it is a JDK 21; otherwise use an IDE-managed JDK 21.
    candidates = [Path(os.environ.get('JAVA_HOME', ''))] + sorted((Path.home() / '.jdks').glob('*21*'))
    jdk = next((c for c in candidates if (c / 'release').exists() and 'JAVA_VERSION="21.' in (c / 'release').read_text(errors='ignore')), Path(''))
    version = run_all(jdk)
    assert 'version "21.' in version, 'Generate drill answers with JDK 21: ' + version
    counts = {}
    for n, d in enumerate(drills, 1):
        d['id'] = f'd{n:03}'
        counts[d['unit']] = counts.get(d['unit'], 0) + 1
        del d['run']
        if d['answer'] == '':
            d['answer'] = '(nothing is printed)'
    bank = {'title': 'Block 1 micro-drills', 'generatedWith': version, 'units': UNITS, 'kinds': KINDS,
            'note': 'Every answer was produced by compiling and running the fragment (or a copy instrumented to count work) on JDK 21.',
            'drills': drills}
    OUT.write_text(json.dumps(bank, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(drills)} drills written to {OUT.relative_to(ROOT)} using {version}')
    print('Per unit:', ', '.join(f'{u}: {c}' for u, c in sorted(counts.items())))


if __name__ == '__main__':
    main()
