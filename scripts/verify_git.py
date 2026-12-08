"""Real local Git workflows and snapshot contracts for Unit 18."""
from pathlib import Path
import json
import os
import shutil
import subprocess
import tempfile
import zipfile
from pypdf import PdfReader


def verify_git(source, run_folder, javac, java, qa, check):
    root=Path(__file__).resolve().parents[1]
    root_had_git=(root/'.git').exists()  # the course folder may itself be a repository (it is pushed to GitHub)
    starter=source('version-control/HelloVersions.java')
    run_folder('git-java-baseline',{'HelloVersions.java':starter},'HelloVersions','Hello, Java!')
    git=shutil.which('git')
    assert git, 'Install Git before verifying Unit 18.'
    env={**os.environ,'GIT_CONFIG_NOSYSTEM':'1','GIT_CONFIG_GLOBAL':os.devnull,'GIT_TERMINAL_PROMPT':'0'}
    folder=Path(tempfile.mkdtemp(prefix='git-workflow-',dir=qa))
    env['GIT_CEILING_DIRECTORIES']=str(folder.parent)  # the course folder is itself a repository; practice must not see it
    for file in (root/'java/version-control').iterdir():
        if file.is_file():shutil.copyfile(file,folder/file.name)
    def cmd(*args, ok=True):
        result=subprocess.run([git,*args],cwd=folder,env=env,capture_output=True,text=True,timeout=20)
        if ok:assert result.returncode==0,(args,result.stdout,result.stderr)
        return result
    def value(*args):return cmd(*args).stdout.strip()
    def compile_run(expected):
        compiled=subprocess.run([javac,'--release','21','HelloVersions.java'],cwd=folder,capture_output=True,text=True,timeout=30)
        check(compiled.returncode==0,'Git practice source compiles on JDK 21: '+expected.replace('\n',' / ')+(' '+compiled.stderr if compiled.returncode else ''))
        ran=subprocess.run([java,'HelloVersions'],cwd=folder,capture_output=True,text=True,timeout=15)
        check(ran.returncode==0 and ran.stdout.strip()==expected,'Git practice actual output matches prediction: '+expected.replace('\n',' / '))
    check(cmd('rev-parse','--show-toplevel',ok=False).returncode!=0,'A fresh practice folder is outside any repository.')
    cmd('init');cmd('config','user.name','Java Student');cmd('config','user.email','student@example.test')
    cmd('config','core.autocrlf','false');cmd('config','commit.gpgsign','false')
    check(Path(value('rev-parse','--show-toplevel')).resolve()==folder.resolve(),'Initialization creates the intended practice root.')
    check(value('config','--local','--get','user.name')=='Java Student','Commit identity is configured in the practice repository.')
    check(cmd('rev-parse','--verify','HEAD',ok=False).returncode!=0,'git init creates no commit.')
    compile_run('Hello, Java!')
    check(value('check-ignore','HelloVersions.class')=='HelloVersions.class','The supplied ignore rule matches compiled class output.')
    check('HelloVersions.class' not in value('status','--short'),'Generated class output is absent from normal status.')
    check(value('diff')=='','Plain diff does not include untracked authored files.')
    files=['HelloVersions.java','.gitignore','README.md','GitRecord.md']
    cmd('add',*files)
    check(all(line.startswith('A  ') for line in value('status','--short').splitlines()),'Named authored files are staged as additions.')
    check('Hello, Java!' in value('--no-pager','diff','--cached'),'First staged diff displays the selected baseline source.')
    cmd('commit','-m','Add verified greeting baseline and practice notes')
    check(value('status','--short')=='','First verified commit leaves authored work clean.')
    check(set(value('ls-files').splitlines())==set(files),'Only the four authored practice files are tracked.')
    check(value('rev-list','--count','HEAD')=='1','The baseline is one commit.')
    greeting=starter.replace('Hello, Java!','Hello, Git!')
    (folder/'HelloVersions.java').write_text(greeting,encoding='utf-8')
    compile_run('Hello, Git!')
    check(cmd('status','--short').stdout.startswith(' M HelloVersions.java'),'A saved tracked edit is unstaged (right-column M).')
    check('Hello, Git!' in value('diff') and value('diff','--cached')=='','Working diff shows the edit while staging still has no change.')
    cmd('add','HelloVersions.java')
    check(cmd('status','--short').stdout.startswith('M  HelloVersions.java'),'add selects the modification (left-column M).')
    later=greeting.replace('Hello, Git!','Hello, version history!')
    (folder/'HelloVersions.java').write_text(later,encoding='utf-8')
    compile_run('Hello, version history!')
    check(cmd('status','--short').stdout.startswith('MM HelloVersions.java'),'An edit after add yields staged and unstaged modifications.')
    check('Hello, Git!' in value('show',':HelloVersions.java') and 'Hello, version history!' not in value('show',':HelloVersions.java'),'The staging area retains the earlier saved contents after another edit.')
    cmd('commit','-m','Save selected Git greeting')
    check('Hello, Git!' in value('show','HEAD:HelloVersions.java'),'Commit saves the selected greeting, matching the model.')
    check('Hello, version history!' in (folder/'HelloVersions.java').read_text(encoding='utf-8'),'Commit leaves the later working edit intact.')
    check(cmd('status','--short').stdout.startswith(' M ') and value('diff','--cached')=='','After committing, the later edit is unstaged and the staged diff is empty.')
    cmd('add','HelloVersions.java');cmd('commit','-m','Save verified history greeting')
    check(value('rev-list','--count','HEAD')=='3' and value('status','--short')=='','Restaging and committing saves the later edit as a third version.')
    check('Hello, Java!' in value('show','HEAD~2:HelloVersions.java'),'Earlier source inspection reads the baseline without changing files.')
    # Repeat the independent requirements in a fresh repository.
    other=Path(tempfile.mkdtemp(prefix='git-independent-',dir=qa))
    folder=other
    for file in (root/'java/version-control').iterdir():
        if file.is_file():shutil.copyfile(file,folder/file.name)
    cmd('init');cmd('config','user.name','Java Student');cmd('config','user.email','student@example.test')
    cmd('config','core.autocrlf','false')
    cmd('config','commit.gpgsign','false')
    compile_run('Hello, Java!');cmd('add',*files);cmd('commit','-m','Verified baseline')
    first=starter.replace('Hello, Java!','Hello, practice!')
    second=first.replace('System.out.println("Hello, practice!");','System.out.println("Hello, practice!");\n        System.out.println("One step at a time");')
    for i,(text,expected) in enumerate([(first,'Hello, practice!'),(second,'Hello, practice!\nOne step at a time')],1):
        (folder/'HelloVersions.java').write_text(text,encoding='utf-8')
        with (folder/'GitRecord.md').open('a',encoding='utf-8') as record:record.write(f'\nVerified change {i}: {expected}\n')
        compile_run(expected);cmd('add','HelloVersions.java','GitRecord.md')
        check(set(value('diff','--cached','--name-only').splitlines())=={'HelloVersions.java','GitRecord.md'},f'Independent change {i} selects source and its evidence together.')
        cmd('commit','-m',f'Verified requirement {i}')
    check(value('rev-list','--count','HEAD')=='3' and value('status','--short')=='','Independent task produces exactly three commits and clean authored state.')
    for ref,expected in [('HEAD',second),('HEAD~1',first),('HEAD~2',starter)]:
        check(value('show',ref+':HelloVersions.java')==expected.strip(),f'Independent {ref} source matches its specified requirement.')
    before=(folder/'HelloVersions.java').read_text(encoding='utf-8')
    cmd('--no-pager','log','--oneline');cmd('--no-pager','show','HEAD')
    check((folder/'HelloVersions.java').read_text(encoding='utf-8')==before,'History inspection preserves the working source.')
    check(cmd('commit','-m','No changes',ok=False).returncode!=0 and value('rev-list','--count','HEAD')=='3','An empty selection creates no extra commit.')
    check('HelloVersions.class' not in value('ls-files'),'All repeated compilations keep .class output untracked.')
    # Recovery happens in another isolated repository, preserving the original task.
    recovery=Path(tempfile.mkdtemp(prefix='git-recovery-',dir=qa))
    folder=recovery
    for file in (root/'java/version-control').iterdir():
        if file.is_file():shutil.copyfile(file,folder/file.name)
    cmd('init');cmd('config','user.name','Java Student');cmd('config','user.email','student@example.test')
    cmd('config','core.autocrlf','false');cmd('config','commit.gpgsign','false')
    compile_run('Hello, Java!')
    generated=(folder/'HelloVersions.class').read_bytes()
    (folder/'.gitignore').write_text('',encoding='utf-8')
    cmd('add',*files,'HelloVersions.class')
    check('HelloVersions.class' in value('ls-files'),'The recovery case includes an accidentally selected generated file before HEAD exists.')
    (folder/'.gitignore').write_text('*.class\n',encoding='utf-8');cmd('add','.gitignore')
    cmd('rm','--cached','--','HelloVersions.class')
    check((folder/'HelloVersions.class').read_bytes()==generated,'Pre-commit cached removal preserves the generated file on disk.')
    check(value('ls-files','--','HelloVersions.class')=='' and value('check-ignore','HelloVersions.class')=='HelloVersions.class','Pre-commit recovery removes the selected class path and activates its ignore rule.')
    check(set(value('ls-files').splitlines())==set(files),'Pre-commit recovery preserves all four selected authored files.')
    cmd('commit','-m','Verified recovery baseline')
    original_head=value('rev-parse','HEAD')
    changed=starter.replace('Hello, Java!','Hello, recovery!')
    (folder/'HelloVersions.java').write_text(changed,encoding='utf-8')
    with (folder/'GitRecord.md').open('a',encoding='utf-8') as record:record.write('\nA deliberately selected evidence change.\n')
    cmd('add','HelloVersions.java','GitRecord.md')
    selected_record=value('show',':GitRecord.md')
    cmd('restore','--staged','--','HelloVersions.java')
    check((folder/'HelloVersions.java').read_text(encoding='utf-8')==changed,'Unstaging a tracked edit preserves its saved source.')
    check(value('diff','--cached','--name-only')=='GitRecord.md' and value('show',':GitRecord.md')==selected_record,'Named unstaging preserves another file already selected.')
    check(value('show',':HelloVersions.java')==starter.strip() and 'Hello, recovery!' in value('diff','--','HelloVersions.java'),'Unstaging restores the baseline index while the working diff retains the edit.')
    check(value('rev-parse','HEAD')==original_head,'Unstaging leaves all committed history unchanged.')
    compile_run('Hello, recovery!')
    cmd('add','HelloVersions.java');cmd('commit','-m','Save verified recovery edit and evidence')
    # Simulate already tracked output by removing its ignore rule before tracking it.
    (folder/'.gitignore').write_text('',encoding='utf-8')
    cmd('add','.gitignore','HelloVersions.class');cmd('commit','-m','Reproduce tracked generated output')
    tracked_commit=value('rev-parse','HEAD')
    generated=(folder/'HelloVersions.class').read_bytes()
    (folder/'.gitignore').write_text('*.class\n',encoding='utf-8');cmd('add','.gitignore')
    check('HelloVersions.class' in value('ls-files'),'Adding an ignore rule does not untrack previously committed output.')
    cmd('rm','--cached','--','HelloVersions.class')
    check((folder/'HelloVersions.class').read_bytes()==generated,'Cached removal of tracked output preserves the working file.')
    check('D\tHelloVersions.class' in value('diff','--cached','--name-status'),'Removing tracked output selects a tracking deletion for the next commit.')
    cmd('commit','-m','Stop tracking generated Java output')
    check(value('ls-files','--','HelloVersions.class')=='' and value('check-ignore','HelloVersions.class')=='HelloVersions.class','The recovery commit excludes generated output and keeps it ignored.')
    check(cmd('cat-file','-e',tracked_commit+':HelloVersions.class',ok=False).returncode==0,'A tracking correction retains the generated file in earlier history.')
    check((folder/'HelloVersions.class').read_bytes()==generated,'Committing the tracking correction leaves the generated file intact.')
    compile_run('Hello, recovery!')
    check((root/'.git').exists()==root_had_git,'Verification does not initialize the shared course workspace.')
    data=json.loads((root/'content/lessons/git.json').read_text(encoding='utf-8'))
    reader=PdfReader(root/'output/pdf'/data['pdf'])
    text='\n'.join(page.extract_text() for page in reader.pages)
    for phrase in ['git init','git --no-pager diff --cached','git --no-pager show HEAD~2:HelloVersions.java','Hello, practice!','Paper version of the model','GitRecord.md','git restore --staged --','git rm --cached --']:
        check(phrase in text,'Printable Git notes include '+phrase)
    for archive_path in [root/'site/downloads/java-practice.zip',root/'site/downloads/java-marathon-offline.zip']:
        with zipfile.ZipFile(archive_path) as archive:
            if archive_path.name=='java-practice.zip':
                for name in files:
                    check(archive.read('version-control/'+name)==(root/'java/version-control'/name).read_bytes(),'Java download preserves Git starter file '+name)
                check(not any('/.git/' in n or n.startswith('.git/') for n in archive.namelist()),'Practice download contains no real repository history.')
            else:
                check(archive.read('assets/git-lab.js')==(root/'web/git-lab.js').read_bytes(),'Offline pack contains current Git model.')
                check(archive.read('downloads/'+data['pdf'])==(root/'output/pdf'/data['pdf']).read_bytes(),'Offline pack contains current Git PDF.')
    (qa/'git-workflow-results.json').write_text(json.dumps({'git':git,'practiceRoots':[str(other)],'recoveryRoot':str(recovery),'pdfPages':len(reader.pages)},indent=2),encoding='utf-8')


if __name__=='__main__':
    import sys
    from build import render_page, teacher_notes
    root=Path(__file__).resolve().parents[1];qa=root/'tmp/qa'
    qa.mkdir(exist_ok=True,parents=True)
    candidates=list((Path.home()/'.jdks').glob('*21*/bin/javac.exe'))
    jdk=Path(os.environ.get('JAVA_HOME',''))/'bin'
    if not (jdk/'javac.exe').exists():
        assert candidates,'Install JDK 21 before verifying Unit 18.'
        jdk=candidates[0].parent
    javac=str(jdk/'javac.exe');java=str(jdk/'java.exe')
    checks=[]
    def check(condition,message):
        if not condition:raise AssertionError(message)
        checks.append(message);print('PASS:',message,flush=True)
    def source(path):return (root/'java'/path).read_text(encoding='utf-8')
    def run_folder(label,files,main,expected,exit_code=0):
        folder=qa/label;folder.mkdir(exist_ok=True)
        for name,content in files.items():(folder/name).write_text(content,encoding='utf-8')
        result=subprocess.run([javac,'--release','21',*files],cwd=folder,capture_output=True,text=True,timeout=30)
        check(result.returncode==0,label+' compiles on Java 21. '+result.stderr)
        result=subprocess.run([java,main],cwd=folder,capture_output=True,text=True,timeout=15)
        check(result.returncode==exit_code and result.stdout.strip()==expected and not result.stderr,label+' meets its output contract.')
    runtime=subprocess.run([java,'-version'],capture_output=True,text=True).stderr.strip()
    check('version "21.' in runtime,'The Unit 18 audit uses JDK 21.')
    check((root/'site/index.html').read_text(encoding='utf-8')==render_page(),'The built website matches current lesson data.')
    check((root/'CURRICULUM.md').read_text(encoding='utf-8')==teacher_notes(),'Teacher notes preserve current required coverage.')
    verify_git(source,run_folder,javac,java,qa,check)
    data=json.loads((root/'content/lessons/git.json').read_text(encoding='utf-8'))
    pdf=PdfReader(root/'output/pdf'/data['pdf'])
    check(all(len((p.extract_text() or '').strip())>200 for p in pdf.pages),'Updated Git notes have no near-empty pages.')
    check((root/'output/pdf'/data['pdf']).read_bytes()==(root/'site/downloads'/data['pdf']).read_bytes(),'The published Git PDF matches the reviewed output.')
    with zipfile.ZipFile(root/'site/downloads/java-marathon-offline.zip') as archive:
        archive.extractall(qa/'offline')
        check(archive.read('downloads/java-practice.zip')==(root/'site/downloads/java-practice.zip').read_bytes(),'The offline course contains the current practice pack.')
    (qa/'unit18-audit-results.json').write_text(json.dumps({'passed':len(checks),'runtime':runtime,'checks':checks},indent=2),encoding='utf-8')
    print(f'{len(checks)} Unit 18 checks passed.',flush=True)
