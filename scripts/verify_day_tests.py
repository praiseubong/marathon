"""Checks the end-of-day written tests in content/day-tests.json.

- Every day of the 120-day plan has a test of at least three questions.
- Every question is well formed: a prompt, a known marking mode and at least one accepted answer.
- Every question marked "run" really prints its first accepted answer: its code is compiled and run with JDK 21.

Usage: py -3.14 scripts/verify_day_tests.py [--no-java]
"""
import json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Same slow-computer setting as verify.py: stretch the Java time limits.
SCALE = float(os.environ.get('VERIFY_TIMEOUT_SCALE', '1') or 1)


def lines_form(text):
    """The same 'lines' normalisation web/plan.js uses: trim each line, squash spaces, drop blank lines."""
    out = []
    for line in str(text).replace('\r', '').split('\n'):
        line = re.sub(r'\s+', ' ', line).strip()
        line = re.sub(r'[.!;]+$', '', line).strip().lower()
        if line:
            out.append(line)
    return '\n'.join(out)


def find_jdk():
    jdk = Path(os.environ.get('JAVA_HOME', ''))
    if not (jdk / 'bin/javac.exe').exists():
        candidates = list((Path.home() / '.jdks').glob('*21*/bin/javac.exe'))
        jdk = candidates[0].parents[1] if candidates else Path('')
    javac = str(jdk / 'bin/javac.exe') if (jdk / 'bin/javac.exe').exists() else shutil.which('javac')
    java = str(jdk / 'bin/java.exe') if (jdk / 'bin/java.exe').exists() else shutil.which('java')
    return javac, java


def run_snippet(body, javac, java, stdin=''):
    """Wrap a main-method body (or a whole class, if it declares one) and return what it prints."""
    source = body if re.search(r'\bclass\s+DayTest\b', body) else (
        'import java.util.Scanner;\npublic class DayTest {\n    public static void main(String[] args) {\n'
        + '\n'.join('        ' + line for line in body.split('\n')) + '\n    }\n}\n')
    with tempfile.TemporaryDirectory() as folder:
        Path(folder, 'DayTest.java').write_text(source, encoding='utf-8')
        done = subprocess.run([javac, '--release', '21', 'DayTest.java'], cwd=folder, capture_output=True, text=True, timeout=180 * SCALE)
        if done.returncode:
            return None, done.stderr
        ran = subprocess.run([java, 'DayTest'], cwd=folder, input=stdin, capture_output=True, text=True, timeout=60 * SCALE)
        return ran.stdout, ran.stderr


def main():
    results, failures = [], []
    check = lambda ok, message: (results if ok else failures).append(message)
    plan = json.loads((ROOT / 'content/block1-calendar.json').read_text(encoding='utf-8'))
    tests = json.loads((ROOT / 'content/day-tests.json').read_text(encoding='utf-8'))['days']
    days = [d['day'] for d in plan['days']]
    missing = [d for d in days if len(tests.get(str(d), [])) < 3]
    check(not missing, f'Every plan day has a written test of at least three questions (missing: {missing[:12]}{"..." if len(missing) > 12 else ""}).')
    check(set(tests) <= {str(d) for d in days}, 'Tests exist only for days in the plan.')
    bad = []
    for day, qs in tests.items():
        for i, q in enumerate(qs, 1):
            where = f'Day {day} question {i}'
            if not q.get('prompt') or q.get('match') not in ('text', 'lines', 'code') or not q.get('accept') or not all(isinstance(a, str) and a.strip() for a in q['accept']):
                bad.append(where)
            for a in q.get('accept', []):
                if a.startswith('re:'):
                    try:
                        re.compile(a[3:])
                    except re.error:
                        bad.append(where + ' (bad pattern)')
            if q.get('run') and not q.get('code'):
                bad.append(where + ' (run without code)')
            if q['accept'][0].startswith('re:'):
                bad.append(where + ' (first accepted answer must be a plain answer, not a pattern)')
    check(not bad, f'Every question has a prompt, a marking mode and plain accepted answers ({bad[:6]}).')
    if '--no-java' not in sys.argv:
        javac, java = find_jdk()
        wrong = []
        runs = [(day, i, q) for day, qs in tests.items() for i, q in enumerate(qs, 1) if q.get('run')]
        for day, i, q in runs:
            out, err = run_snippet(q.get('java', q['code']), javac, java, q.get('stdin', ''))
            if out is None or lines_form(out) != lines_form(q['accept'][0]):
                wrong.append(f'Day {day} Q{i}: expected {q["accept"][0]!r}, Java printed {out!r} {(err or "")[:200]}')
        check(not wrong, f'All {len(runs)} "what does it print" answers match real Java 21 output. ' + ' | '.join(wrong[:5]))
    for r in results:
        print('PASS:', r)
    for f in failures:
        print('FAIL:', f)
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
