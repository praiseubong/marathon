"""Verify mission prerequisites, real JDK runs, checker rejection and student packs."""
from pathlib import Path
import json
import subprocess
import zipfile
from missions import BANK, test_manifest, workbook


def verify_missions(source, javac, java, QA, check, ROOT):
    missions = BANK['missions']
    check(len(missions) == 46 and len({m['id'] for m in missions}) == 46, 'There are two uniquely identified practice missions per unit.')
    course = json.loads((ROOT/'content/course.json').read_text(encoding='utf-8'))
    for unit in course['units']:
        relevant = [m for m in missions if m['unit'] == unit['number']]
        check(len(relevant) == 2 and {m['kind'] for m in relevant} == {'mini','main'}, f'Unit {unit["number"]} has a warm-up and main mission.')
        lesson = json.loads((ROOT/'content/lessons'/('variables-foundation.json' if unit['number']=='03' else unit['id']+'.json')).read_text(encoding='utf-8'))
        # Arithmetic uses its own renderer; variables use their foundational step IDs.
        check(all(m['step'] in {s['id'] for s in lesson['steps']} for m in relevant), f'Unit {unit["number"]} missions follow real taught steps.')
    reference = QA/'mission-references'; reference.mkdir(exist_ok=True)
    starters = QA/'mission-starters'; starters.mkdir(exist_ok=True)
    checker = source('missions/src/CheckMission.java')
    coding = [m for m in missions if m.get('className')]
    for folder in [reference, starters]:
        (folder/'CheckMission.java').write_text(checker,encoding='utf-8')
        (folder/'mission-tests.tsv').write_text(test_manifest(),encoding='utf-8')
    for m in coding:
        name = m['className']+'.java'
        (reference/name).write_text(source('mission-solutions/'+name),encoding='utf-8')
        (starters/name).write_text(source('missions/src/'+name),encoding='utf-8')
    for folder in [reference, starters]:
        compiled = subprocess.run([javac,'--release','21',*[p.name for p in folder.glob('*.java')]],cwd=folder,capture_output=True,text=True,timeout=40)
        check(compiled.returncode == 0, f'{folder.name}: all 20 mission classes and checker compile together on JDK 21. '+compiled.stderr)
    for m in coding:
        good = subprocess.run([java,'CheckMission',m['className']],cwd=reference,capture_output=True,text=True,timeout=90)
        check(good.returncode == 0 and f'PASS: {len(m["cases"])} cases match' in good.stdout and not good.stderr, f'{m["className"]}: reference passes every published input/output case. '+good.stdout)
        bad = subprocess.run([java,'CheckMission',m['className']],cwd=starters,capture_output=True,text=True,timeout=20)
        check(bad.returncode != 0 and 'NOT YET' in bad.stdout, f'{m["className"]}: incomplete or faulty starter cannot earn a checker pass.')
    faults = QA/'mission-faults'; faults.mkdir(exist_ok=True)
    (faults/'Mission02.java').write_text((ROOT/'java/missions/faults/Mission02.java.txt').read_text(encoding='utf-8'),encoding='utf-8')
    fault = subprocess.run([javac,'--release','21','Mission02.java'],cwd=faults,capture_output=True,text=True,timeout=30)
    check(fault.returncode != 0 and 'error' in fault.stderr, 'The opt-in Unit 02 fault file produces genuine compiler errors without breaking the imported starter project.')
    for mode, body in [('stalled','while (true) {}'),('excessive','while (true) { System.out.println("unbounded output"); }')]:
        (faults/'CheckMission.java').write_text(checker,encoding='utf-8')
        (faults/'mission-tests.tsv').write_text(test_manifest(),encoding='utf-8')
        (faults/'Mission12.java').write_text('public class Mission12 { public static void main(String[] args) { '+body+' } }',encoding='utf-8')
        subprocess.run([javac,'--release','21','Mission12.java','CheckMission.java'],cwd=faults,check=True,capture_output=True,timeout=30)
        failed = subprocess.run([java,'CheckMission','Mission12'],cwd=faults,capture_output=True,text=True,timeout=18)
        check(failed.returncode != 0 and 'NOT YET' in failed.stdout and len(failed.stdout) < 70000, f'The mission checker stops {mode} student programs with bounded diagnostics.')
    with zipfile.ZipFile(ROOT/'site/downloads/intellij-missions.zip') as z:
        check(z.testzip() is None, 'The IntelliJ mission ZIP has valid entry checksums.')
        check(z.read('mission-tests.tsv').decode().splitlines() == test_manifest().splitlines(), 'Downloaded checker cases match the website mission bank.')
        check(z.read('mission-workbook.md').decode() == workbook(), 'Downloaded mission workbook matches all 46 website missions.')
        check(not any('solution' in n for n in z.namelist()), 'The IntelliJ starter ZIP contains student files and evidence instructions without reference solutions.')
        for m in coding:
            name='src/'+m['className']+'.java'
            check(z.read(name)==(ROOT/'java/missions'/name).read_bytes(),f'The downloaded {m["className"]} starter matches its source.')


if __name__ == '__main__':
    import os
    ROOT=Path(__file__).resolve().parents[1]
    jdk=Path(os.environ.get('JAVA_HOME',str(Path.home()/'.jdks/temurin-21.0.12.1')))
    QA=ROOT/'tmp/qa'; QA.mkdir(parents=True,exist_ok=True)
    count=[]
    def check(ok,message):
        if not ok: raise AssertionError(message)
        count.append(message)
        print('PASS: '+message,flush=True)
    verify_missions(lambda relative:(ROOT/'java'/relative).read_text(encoding='utf-8'),str(jdk/'bin/javac.exe'),str(jdk/'bin/java.exe'),QA,check,ROOT)
    print(f'{len(count)} mission content/Java/download checks passed.')
