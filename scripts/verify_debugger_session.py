"""Exercise the lesson's actual JDK debugger commands and recorded pause states."""
from pathlib import Path
import json
import queue
import re
import subprocess
import threading
import time

class Jdb:
    def __init__(self, jdb, folder, main):
        self.process=subprocess.Popen([str(jdb),'-classpath','.',main],cwd=folder,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding='utf-8',errors='replace',bufsize=0)
        self.queue=queue.Queue();self.transcript=''
        def collect():
            while True:
                char=self.process.stdout.read(1)
                if not char: break
                self.queue.put(char)
            self.queue.put(None)
        threading.Thread(target=collect,daemon=True).start()
        self.read(r'> ')
    def read(self, pattern):
        text='';deadline=time.monotonic()+20
        while time.monotonic()<deadline:
            try: char=self.queue.get(timeout=.2)
            except queue.Empty: continue
            if char is None: break
            text+=char;self.transcript+=char
            if re.search(pattern,text): return text
        raise AssertionError(f'jdb did not reach {pattern!r}: {text[-1800:]}')
    def command(self, text, pattern=r'main\[1\] '):
        self.transcript+='\nCOMMAND: '+text+'\n'
        self.process.stdin.write(text+'\n');self.process.stdin.flush()
        return self.read(pattern)
    def close(self):
        if self.process.poll() is None:
            try:
                self.process.stdin.write('exit\n');self.process.stdin.flush();self.process.wait(timeout=5)
            except (OSError,subprocess.TimeoutExpired): self.process.kill();self.process.wait()

def verify_sessions(javac, java, qa, check, lesson):
    root=Path(__file__).resolve().parents[1]
    jdb=Path(java).with_name('jdb.exe' if Path(java).suffix=='.exe' else 'jdb')
    check(jdb.is_file(),'The JDK includes jdb for the real debugger walkthrough.')
    for mode,main in [('bug','DailyTotalBug'),('fixed','DailyTotalFixed')]:
        model=lesson['debuggerModel'][mode]
        folder=qa/('jdb-'+mode);folder.mkdir(exist_ok=True)
        source=(root/'java/examples'/f'{main}.java').read_text(encoding='utf-8')
        (folder/f'{main}.java').write_text(source,encoding='utf-8')
        compiled=subprocess.run([javac,'--release','21','-g',f'{main}.java'],cwd=folder,capture_output=True,text=True,timeout=30)
        check(compiled.returncode==0,f'{main} compiles with local-variable debug information.')
        debugger=Jdb(jdb,folder,main)
        try:
            breakpoint=model['breakpoint']
            deferred=debugger.command(f'stop at {main}:{breakpoint}',r'> ')
            check('Deferring breakpoint' in deferred,f'{main} accepts the breakpoint before the class loads.')
            paused=debugger.command('run')
            for index,frame in enumerate(model['frames']):
                if index: paused=debugger.command('next')
                check(f'line={frame["line"]} ' in paused,f'{main} pause {index+1} reaches recorded source line {frame["line"]}.')
                locals_text=debugger.command('locals')
                for key in ['days','minutesPerDay','total','day']:
                    value=frame[key]
                    if value is None: assert not re.search(rf'^\s*{key} = ',locals_text,re.M),locals_text
                    else: assert re.search(rf'^\s*{key} = {value}\s*$',locals_text,re.M),locals_text
                check(True,f'{main} pause {index+1} matches the recorded locals and scope.')
                printed = ''.join(value + '\n' for value in re.findall(r'(?:^|\n)(?:> )?(Total minutes: \d+)\r?\n', debugger.transcript))
                check(printed == frame['output'],f'{main} pause {index+1} matches the recorded program output so far.')
                if index==0:
                    inspected=debugger.command('print total + minutesPerDay')
                    check(re.search(r'=\s*10\s*$',inspected,re.M) is not None,f'{main} evaluates a read-only expression at the pause.')
                    after=debugger.command('locals')
                    assert re.search(r'^total = 0\s*$',after,re.M)
                    listing=debugger.command('list')
                    check('total = total + minutesPerDay' in listing or 'total = 0' in listing,f'{main} can list the local source file.')
                    stack=debugger.command('where')
                    check(f'{main}.main' in stack,f'{main} identifies the selected main frame.')
            ended=debugger.command('cont',r'The application exited')
            check('The application exited' in ended,f'{main} continues out of main after the final source line.')
        finally:
            debugger.close()
            (qa/f'jdb-{mode}-transcript.txt').write_text(debugger.transcript,encoding='utf-8')
    # Verify Continue, then Next, against the same second-iteration evidence.
    folder=qa/'jdb-bug';debugger=Jdb(jdb,folder,'DailyTotalBug')
    try:
        debugger.command('stop at DailyTotalBug:7',r'> ');debugger.command('run')
        stopped=debugger.command('cont')
        before=debugger.command('locals')
        check('line=7 ' in stopped and re.search(r'^day = 2\s*$',before,re.M) and re.search(r'^total = 10\s*$',before,re.M),'Continue runs to the next breakpoint visit with day 2 and total 10.')
        debugger.command('next');after=debugger.command('locals')
        check(re.search(r'^total = 0\s*$',after,re.M) is not None,'Next executes the reset and exposes the first incorrect second-day transition.')
        cleared=debugger.command('clear DailyTotalBug:7')
        check('Removed: breakpoint' in cleared,'The taught clear command removes the repeated breakpoint.')
        debugger.command('cont',r'The application exited')
    finally:
        debugger.close();(qa/'jdb-continue-transcript.txt').write_text(debugger.transcript,encoding='utf-8')
    for kind,weekly in [('practice',15),('solutions',0)]:
        folder=qa/('jdb-week-'+kind);folder.mkdir(exist_ok=True)
        code=(root/'java'/kind/'WeekTotals.java').read_text(encoding='utf-8')
        line=next(n for n,text in enumerate(code.splitlines(),1) if 'weekMinutes = weekMinutes +' in text)
        if kind=='practice': check(line==11,'The independent starter breakpoint is on the documented line 11.')
        (folder/'WeekTotals.java').write_text(code,encoding='utf-8')
        compiled=subprocess.run([javac,'--release','21','-g','WeekTotals.java'],cwd=folder,capture_output=True,text=True,timeout=30)
        check(compiled.returncode==0,f'The {kind} WeekTotals compiles with debug information.')
        debugger=Jdb(jdb,folder,'WeekTotals')
        try:
            debugger.command(f'stop at WeekTotals:{line}',r'> ');debugger.command('run')
            for _ in range(3): debugger.command('cont')
            observed=debugger.command('locals')
            for key,value in [('week',2),('session',1),('weekMinutes',weekly),('totalMinutes',15)]:
                assert re.search(rf'^\s*{key} = {value}\s*$',observed,re.M),observed
            check(True,f'The {kind} WeekTotals second-week pause separates weekly subtotal from overall total.')
            debugger.command('next');observed=debugger.command('locals')
            check(re.search(rf'^\s*weekMinutes = {weekly+5}\s*$',observed,re.M) is not None,f'The {kind} WeekTotals step confirms the observed subtotal transition.')
        finally:
            debugger.close();(qa/f'jdb-week-{kind}-transcript.txt').write_text(debugger.transcript,encoding='utf-8')
