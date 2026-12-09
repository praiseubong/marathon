"""Real isolated remote/clone workflows; no hosted account is created."""
from pathlib import Path
import json
import os
import shutil
import subprocess
import tempfile
import zipfile
from pypdf import PdfReader

def verify_sharing(source, run_folder, javac, java, qa, check):
    root=Path(__file__).resolve().parents[1]
    root_had_git=(root/'.git').exists()  # the course folder may itself be a repository (it is pushed to GitHub)
    baseline=source('remote-sharing/ShareWelcome.java')
    run_folder('sharing-baseline',{'ShareWelcome.java':baseline},'ShareWelcome','Ready to share')
    git=shutil.which('git');assert git
    env={**os.environ,'GIT_CONFIG_NOSYSTEM':'1','GIT_CONFIG_GLOBAL':os.devnull,'GIT_TERMINAL_PROMPT':'0','GIT_CONFIG_COUNT':'1','GIT_CONFIG_KEY_0':'commit.gpgsign','GIT_CONFIG_VALUE_0':'false'}
    lab=Path(tempfile.mkdtemp(prefix='remote-sharing-',dir=qa))
    env['GIT_CEILING_DIRECTORIES']=str(lab)  # the course folder is itself a repository; practice must not see it
    author=lab/'author';author.mkdir();remote=lab/'remote.git';receiver=lab/'receiver'
    for f in (root/'java/remote-sharing').iterdir():shutil.copyfile(f,author/f.name)
    def cmd(where,*args,ok=True):
        result=subprocess.run([git,*args],cwd=where,env=env,capture_output=True,text=True,timeout=25)
        if ok:assert result.returncode==0,(where,args,result.stdout,result.stderr)
        return result
    def value(where,*args):return cmd(where,*args).stdout.strip()
    def head(where):return value(where,'rev-parse','HEAD')
    def server():return value(author,'ls-remote','origin','refs/heads/main').split()[0]
    def identity(where):
        cmd(where,'config','--local','user.name','QA Student');cmd(where,'config','--local','user.email','qa@example.test')
        cmd(where,'config','core.autocrlf','false')
    def save(where,name,text):(where/name).write_text(text,encoding='utf-8')
    def commit(where,message,*files):
        cmd(where,'add',*files);cmd(where,'commit','-m',message)
    def run(where,output):
        built=subprocess.run([javac,'--release','21','ShareWelcome.java'],cwd=where,capture_output=True,text=True,timeout=30)
        check(built.returncode==0,'Sharing received source compiles: '+where.name)
        ran=subprocess.run([java,'ShareWelcome'],cwd=where,capture_output=True,text=True,timeout=10)
        check(ran.returncode==0 and ran.stdout.splitlines()==output.splitlines(),'Sharing actual output matches expected source: '+where.name)
    check(cmd(author,'rev-parse','--show-toplevel',ok=False).returncode!=0,'Sharing starts outside an existing repository.')
    cmd(author,'init','-b','main');identity(author)
    check(Path(value(author,'rev-parse','--show-toplevel')).resolve()==author.resolve(),'Sharing author root is the dedicated folder.')
    run(author,'Ready to share')
    files=['ShareWelcome.java','.gitignore','README.md','RemoteSharingRecord.md']
    commit(author,'Tested baseline',*files);a=head(author)
    check(set(value(author,'ls-files').splitlines())==set(files),'Sharing tracks only four authored starter files.')
    check(value(author,'check-ignore','ShareWelcome.class')=='ShareWelcome.class','Sharing generated output is ignored.')
    cmd(lab,'init','--bare','-b','main','remote.git')
    check(value(remote,'rev-parse','--is-bare-repository')=='true' and value(remote,'symbolic-ref','HEAD')=='refs/heads/main','Bare remote has no working tree and selects main.')
    cmd(author,'remote','add','origin','../remote.git')
    check(value(author,'remote','get-url','origin')=='../remote.git','Author remote nickname resolves to the inspected local destination.')
    cmd(author,'push','-u','origin','main')
    check(head(author)==server()==a,'First push publishes precisely the tested baseline commit.')
    check(value(author,'rev-parse','--abbrev-ref','@{upstream}')=='origin/main','First -u push configures the expected upstream.')
    cmd(lab,'clone','remote.git','receiver');identity(receiver)
    check(head(receiver)==a and Path(value(receiver,'rev-parse','--show-toplevel')).resolve()==receiver.resolve(),'Fresh receiver clone has the baseline and its own root.')
    check(Path(value(receiver,'remote','get-url','origin')).resolve()==remote.resolve(),'Clone sets its own correct origin.')
    check(value(receiver,'rev-parse','--abbrev-ref','@{upstream}')=='origin/main','Fresh clone selects the tracking main branch.')
    check(not (receiver/'ShareWelcome.class').exists(),'Clone transfers source/history rather than compiled output.')
    run(receiver,'Ready to share')
    changed=baseline.replace('        System.out.println("Ready to share");','        System.out.println("Ready to share");\n        System.out.println("Shared changes are commits");')
    save(author,'ShareWelcome.java',changed)
    cmd(author,'push','origin','main')
    check(server()==a and head(receiver)==a and (receiver/'ShareWelcome.java').read_text()==baseline,'Pushing a saved uncommitted edit sends no new source.')
    run(author,'Ready to share\nShared changes are commits')
    record=(author/'RemoteSharingRecord.md').read_text()+'\nActual output verified for second line.\n'
    save(author,'RemoteSharingRecord.md',record);cmd(author,'add','ShareWelcome.java','RemoteSharingRecord.md')
    check(set(value(author,'diff','--cached','--name-only').splitlines())=={'ShareWelcome.java','RemoteSharingRecord.md'},'Source and test evidence are selected together for the sharing change.')
    cmd(author,'commit','-m','Tested sharing output');b=head(author)
    check(b!=a and server()==a,'A local commit advances author without changing the server.')
    cmd(author,'push','origin','main')
    check(server()==b and head(receiver)==a and value(receiver,'rev-parse','origin/main')==a,'Author push advances server while receiver main and cached origin remain stale.')
    before=(receiver/'ShareWelcome.java').read_bytes();cmd(receiver,'fetch','origin')
    check(value(receiver,'rev-parse','origin/main')==b and head(receiver)==a and (receiver/'ShareWelcome.java').read_bytes()==before,'Fetch advances cached origin/main and preserves receiver working source/main.')
    check(value(receiver,'log','--format=%H','main..origin/main')==b and value(receiver,'log','--format=%H','origin/main..main')=='','Directional logs identify a remote-only commit before fast-forward.')
    check('Shared changes are commits' in value(receiver,'diff','main..origin/main'),'Inspected diff describes the incoming source change.')
    cmd(receiver,'pull','--ff-only','origin','main')
    check(head(receiver)==b and (receiver/'ShareWelcome.java').read_text()==changed,'Clean ff-only pull checks out the expected source.')
    run(receiver,'Ready to share\nShared changes are commits')
    receiver_readme=(receiver/'README.md').read_text()+'\n## Receiver check\nTwo-line build passed.\n'
    save(receiver,'README.md',receiver_readme);commit(receiver,'Receiver build evidence','README.md');c=head(receiver)
    cmd(receiver,'push','origin','main')
    check(server()==c and value(receiver,'rev-parse','origin/main')==c and head(author)==b,'Return commit pushes receiver history without automatically updating author.')
    cmd(author,'fetch','origin');cmd(author,'pull','--ff-only','origin','main')
    check(head(author)==c and (author/'README.md').read_text()==receiver_readme,'Author ff-only pull receives the exact return README evidence.')
    run(author,'Ready to share\nShared changes are commits')
    # Wrong URL recovery is focused and leaves source/history intact.
    saved=(author/'ShareWelcome.java').read_bytes();cmd(author,'remote','set-url','origin','../missing.git')
    check(cmd(author,'ls-remote','origin',ok=False).returncode!=0,'Wrong remote path is diagnosed before a push.')
    cmd(author,'remote','set-url','origin','../remote.git')
    check(server()==c and head(author)==c and (author/'ShareWelcome.java').read_bytes()==saved,'set-url correction preserves working source and history.')
    check(cmd(author,'remote','add','origin','../remote.git',ok=False).returncode!=0,'Adding an existing origin fails; set-url is the focused correction.')
    # Independent commits on different files: refusal then explicit merge.
    save(author,'README.md',receiver_readme+'\n## Author note\nBoth histories must survive.\n')
    commit(author,'Add author note','README.md');local=head(author)
    fresh=changed.replace('Ready to share','Ready for a round trip')
    save(receiver,'ShareWelcome.java',fresh);run(receiver,'Ready for a round trip\nShared changes are commits')
    commit(receiver,'Fresh receiver greeting','ShareWelcome.java');incoming=head(receiver);cmd(receiver,'push','origin','main')
    check(cmd(author,'push','origin','main',ok=False).returncode!=0 and server()==incoming and head(author)==local,'Non-fast-forward push refuses to overwrite remote or local history.')
    cmd(author,'fetch','origin')
    check(value(author,'log','--format=%H','origin/main..main')==local and value(author,'log','--format=%H','main..origin/main')==incoming,'Fetched directional logs expose both sides of divergence.')
    save_before=(author/'README.md').read_bytes()
    check(cmd(author,'pull','--ff-only','origin','main',ok=False).returncode!=0 and head(author)==local and (author/'README.md').read_bytes()==save_before,'ff-only refuses divergence and preserves the local committed files.')
    cmd(author,'merge','--no-edit','origin/main');merged=head(author)
    check(set(value(author,'show','-s','--format=%P','HEAD').split())=={local,incoming},'Explicit recovery merge retains both parents.')
    check('Author note' in (author/'README.md').read_text() and (author/'ShareWelcome.java').read_text()==fresh,'Nonoverlapping integration retains both intended file changes.')
    run(author,'Ready for a round trip\nShared changes are commits');cmd(author,'push','origin','main')
    cmd(receiver,'pull','--ff-only','origin','main')
    check(head(receiver)==merged and server()==merged and 'Author note' in (receiver/'README.md').read_text(),'Merged recovery can be shared and fast-forward received with both histories intact.')
    # Conflicting same-line edits: begin clean, preserve both commits, abort.
    left=lab/'conflict-left';right=lab/'conflict-right'
    for name,where in [('conflict-left',left),('conflict-right',right)]:cmd(lab,'clone','remote.git',name);identity(where)
    left_text=fresh.replace('Ready for a round trip','Left choice');right_text=fresh.replace('Ready for a round trip','Right choice')
    save(left,'ShareWelcome.java',left_text);commit(left,'Left message','ShareWelcome.java');lh=head(left);cmd(left,'push','origin','main')
    save(right,'ShareWelcome.java',right_text);commit(right,'Right message','ShareWelcome.java');rh=head(right)
    check(value(right,'status','--short')=='','Conflict abort rehearsal starts from a clean committed working tree.')
    cmd(right,'fetch','origin');result=cmd(right,'merge','--no-edit','origin/main',ok=False)
    check(result.returncode!=0 and 'UU ShareWelcome.java' in value(right,'status','--short') and '<<<<<<<' in (right/'ShareWelcome.java').read_text(),'Same-line integration stops with an observable unmerged source.')
    cmd(right,'merge','--abort')
    check(head(right)==rh and value(right,'status','--short')=='' and (right/'ShareWelcome.java').read_text()==right_text,'Abort restores the clean pre-merge local snapshot.')
    check(value(right,'show',lh+':ShareWelcome.java')==left_text.strip() and value(right,'show',rh+':ShareWelcome.java')==right_text.strip(),'Abort preserves both locally available committed choices.')
    check(server()==lh,'Abort does not alter remote main.')
    run(right,'Right choice\nShared changes are commits')
    # A dirty file that the incoming version would overwrite must survive refusal.
    dirty=fresh.replace('Ready for a round trip','Uncommitted choice');save(receiver,'ShareWelcome.java',dirty)
    check(cmd(receiver,'pull','--ff-only','origin','main',ok=False).returncode!=0 and (receiver/'ShareWelcome.java').read_text()==dirty,'Pull refuses an overlapping uncommitted edit instead of discarding it.')
    # An initialized destination contains unrelated history; no overwrite.
    initialized=lab/'initialized.git';seed=lab/'seed';seed.mkdir();cmd(lab,'init','--bare','-b','main','initialized.git')
    cmd(seed,'init','-b','main');identity(seed);save(seed,'README.md','Existing hosted-style README\n');commit(seed,'Existing root','README.md')
    cmd(seed,'remote','add','origin','../initialized.git');cmd(seed,'push','-u','origin','main');seed_hash=head(seed)
    cmd(author,'remote','add','initialized','../initialized.git')
    check(cmd(author,'push','initialized','main',ok=False).returncode!=0 and value(initialized,'rev-parse','main')==seed_hash,'Nonempty unrelated destination refuses first push without losing its README history.')
    cmd(lab,'clone','initialized.git','existing-clone')
    check((lab/'existing-clone/README.md').read_text()=='Existing hosted-style README\n','Cloning an initialized destination preserves its existing authored work.')
    # Materials agree with downloads and the restricted simulation.
    data=json.loads((root/'content/lessons/git-sharing.json').read_text(encoding='utf-8'))
    check(len(data['steps'])==12 and len(data['completionChecks'])==3,'Sharing has twelve taught steps and three explicit completion evidence checks.')
    check('GitHub' in data['completionChecks'][1] and 'only practised on my computer' in data['completionChecks'][1],'Hosted acceptance is distinct from local rehearsal.')
    check(data['review']['answer']=='A,A','Fresh retrieval separates local-only commit from server knowledge.')
    pdf=PdfReader(root/'output/pdf'/data['pdf']);text=' '.join(p.extract_text() or '' for p in pdf.pages)
    check(all(len((p.extract_text() or '').strip())>180 for p in pdf.pages),'Sharing PDF has no near-empty pages.')
    check(all(t in text for t in ['ShareWelcome','git fetch origin','git pull --ff-only','git merge --abort','RemoteSharingRecord','Teacher evidence and recovery']),'Sharing notes include real commands, starter, recovery and observed evidence.')
    check((root/'output/pdf'/data['pdf']).read_bytes()==(root/'site/downloads'/data['pdf']).read_bytes(),'Sharing download PDF matches reviewed output.')
    with zipfile.ZipFile(root/'site/downloads/java-practice.zip') as z:
        for name in files:check(z.read('remote-sharing/'+name)==(root/'java/remote-sharing'/name).read_bytes(),'Sharing Java pack contains current '+name+'.')
    with zipfile.ZipFile(root/'site/downloads/java-marathon-offline.zip') as z:
        for name in ['assets/remote-lab.js','downloads/'+data['pdf']]:check(z.read(name)==(root/'site'/name).read_bytes(),'Offline sharing asset is current: '+name+'.')
    check((root/'.git').exists()==root_had_git,'Remote verification leaves the shared course outside a Git repository.')

if __name__=='__main__':
    root=Path(__file__).resolve().parents[1];qa=root/'tmp/qa';qa.mkdir(exist_ok=True)
    jdk=next((Path.home()/'.jdks').glob('*21*/bin/javac.exe')).parents[1]
    total=[]
    def check(ok,message):
        assert ok,message;total.append(message);print('PASS:',message,flush=True)
    def source(name):return (root/'java'/name).read_text(encoding='utf-8')
    def run_folder(label,files,main,expected):
        folder=qa/label;folder.mkdir(exist_ok=True)
        for name,content in files.items():(folder/name).write_text(content,encoding='utf-8')
        result=subprocess.run([str(jdk/'bin/javac.exe'),'--release','21',*files],cwd=folder,capture_output=True,text=True,timeout=30);check(result.returncode==0,'Sharing standalone baseline compiles.')
        result=subprocess.run([str(jdk/'bin/java.exe'),main],cwd=folder,capture_output=True,text=True,timeout=10);check(result.returncode==0 and result.stdout.strip()==expected,'Sharing standalone baseline output is correct.')
    verify_sharing(source,run_folder,str(jdk/'bin/javac.exe'),str(jdk/'bin/java.exe'),qa,check)
    print(f'{len(total)} focused sharing checks passed.')
