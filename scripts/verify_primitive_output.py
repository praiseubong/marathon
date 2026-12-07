"""Unit 20: exercise contracts, language hazards and shipped artifacts."""
from pathlib import Path
import json
import subprocess
import zipfile
from pypdf import PdfReader

PROMPTS='Item:\nLots:\nUnits per lot:\nMass per unit:\nFlags:\n'
PASS='PASS: helpers and all 12 stock report cases match.\nNow explain the types, formatting and a fresh bound.'

def expected(item,lots,units,mass,flags,limit=2000):
    if lots<0 or lots>limit: result=f'Lots must be 0 to {limit}'
    elif units<0 or units>2000000: result='Units per lot must be 0 to 2000000'
    elif not 0<=mass<=100: result='Mass must be 0 to 100'
    elif flags<0 or flags>3: result='Flags must be 0 to 3'
    else:
        count=lots*units
        result=f'Stock for: {item}\nUnits: {count}\nMass: {count*mass:.2f} kg\nFragile: {str(bool(flags&1)).lower()}\nExpress: {str(bool(flags&2)).lower()}'
    return PROMPTS+result+'\nReport finished\n'

def verify_primitive_output(source,run_folder,javac,java,qa,check):
    root=Path(__file__).resolve().parents[1]
    data=json.loads((root/'content/lessons/primitive-output.json').read_text(encoding='utf-8'))
    run_folder('primitive-values',{'PrimitiveValues.java':source('examples/PrimitiveValues.java')},'PrimitiveValues','120\n30000\n2000000\n4000000000\n0.5\n0.25\nS\ntrue')
    run_folder('primitive-wide',{'WideTotals.java':source('examples/WideTotals.java')},'WideTotals','-294967296\n4000000000\n-128')
    run_folder('primitive-text',{'TextCard.java':source('examples/TextCard.java')},'TextCard','S\n2\ntrue\nName: "Ada"\nFolder: C:\\Java\nSTOCK CARD\nOne line per field\n',exact_output=True)
    for label,file,stdin,result in [
        ('trap','TokenLineTrap','7\nAda\n',''),('same-line','TokenLineTrap','7 Ada\n',' Ada'),
        ('fixed','TokenLineFixed','7\nAda\n','Ada'),('spaces','TokenLineFixed',' +7 \n  Ada Okafor  \n','  Ada Okafor  '),
        ('empty','TokenLineFixed','7\n\n','')]:
        run_folder('primitive-input-'+label,{file+'.java':source('examples/'+file+'.java')},file,'Count:\nName:\nCount: 7\nName: ['+result+']\n',stdin=stdin,exact_output=True)
    bits=source('examples/BitwiseFlags.java')
    run_folder('primitive-bits',{'BitwiseFlags.java':bits},'BitwiseFlags','8\n14\n6\n-13\n24\n6\n-4\n2147483644')
    body='for(int v=0;v<16;v++) for(int m=0;m<16;m++) System.out.println((v&m)+","+(v|m)+","+(v^m)+","+(~v));'
    wanted='\n'.join(f'{v&m},{v|m},{v^m},{~v}' for v in range(16) for m in range(16))
    run_folder('primitive-bit-domain',{'Snippet.java':'public class Snippet { public static void main(String[] args) {'+body+'}}'},'Snippet',wanted)
    dispatch=source('examples/DispatchSummary.java')
    for label,values in [('wide',('Ada',2000,2000000,0.25)),('zero',('Box',0,12,0.5)),('nan',('Box',0,0,float('nan')))]:
        item,lots,units,mass=values
        result=expected(item,lots,units,mass,0).replace('Flags:\n','').replace('\nFragile: false\nExpress: false','').replace('Stock for:','Dispatch for:').replace('Report finished','Dispatch finished')
        run_folder('primitive-dispatch-'+label,{'DispatchSummary.java':dispatch},'DispatchSummary',result,stdin=f'{item}\n{lots}\n{units}\n{mass}\n'.replace('nan','NaN'),exact_output=True)
    fixed=source('solutions/StockReport.java');starter=source('practice/StockReport.java');checker=source('practice/CheckStockReport.java')
    run_folder('primitive-starter',{'StockReport.java':starter},'StockReport','')
    run_folder('primitive-checker',{'StockReport.java':fixed,'CheckStockReport.java':checker},'CheckStockReport',PASS)
    cases=[('wide',('Ada',2000,2000000,100,3)),('lower',('Box',0,0,0,0)),('near-bound',('Box',1999,1999999,0.25,2)),
           ('lots-priority',('Box',2001,-1,float('nan'),4)),('negative-lots',('Box',-1,2,0.5,0)),
           ('units-high',('Box',0,2000001,101,4)),('units-low',('Box',0,-1,0,0)),
           ('mass-high',('Box',0,0,100.01,4)),('mass-low',('Box',0,0,-0.01,0)),
           ('nan',('Box',0,0,float('nan'),0)),('positive-infinity',('Box',0,0,float('inf'),0)),('negative-infinity',('Box',0,0,float('-inf'),0)),
           ('flags-low',('Box',0,0,0,-1)),('flags-high',('Box',0,0,0,4)),('name-spaces',('  Ada Okafor  ',2,3,0.25,3)),('empty-name',('',1,1,100,1))]
    for label,values in cases:
        item,lots,units,mass,flags=values
        mass_text={float('inf'):'Infinity',float('-inf'):'-Infinity'}.get(mass,'NaN' if mass!=mass else str(mass))
        stdin=f'{item}\n {lots:+d} \n {units} \n {mass_text} \n {flags} \n'
        run_folder('primitive-stock-'+label,{'StockReport.java':fixed},'StockReport',expected(*values),stdin=stdin,exact_output=True)
    changed=fixed.replace('lots > 2000','lots > 3000').replace('Lots must be 0 to 2000','Lots must be 0 to 3000')
    for lots in [2999,3000,3001]:
        values=('Ada',lots,2000000,0.25,2)
        run_folder('primitive-new-bound-'+str(lots),{'StockReport.java':changed},'StockReport',expected(*values,limit=3000),stdin=f'Ada\n{lots}\n2000000\n0.25\n2\n',exact_output=True)
    locale_folder=qa/'primitive-stock-name-spaces'
    locale_result=subprocess.run([java,'-Duser.language=de','-Duser.country=DE','StockReport'],cwd=locale_folder,capture_output=True,text=True,input='Ada\n2\n3\n0.25\n3\n',timeout=15)
    check(locale_result.returncode==0 and locale_result.stdout==expected('Ada',2,3,0.25,3) and not locale_result.stderr,'Locale.ROOT keeps the decimal dot when the runtime default is German.')
    for label,stdin,output,error in [('malformed','Ada\nwrong\n', 'Item:\nLots:','NumberFormatException'),('eof','Ada\n1\n','Item:\nLots:\nUnits per lot:','NoSuchElementException')]:
        run_folder('primitive-'+label,{'StockReport.java':fixed},'StockReport',output,1,error,stdin=stdin)
    folder=qa/'primitive-checker-mutations';folder.mkdir(exist_ok=True)
    mutations=[('late-cast',fixed.replace('(long) lots * unitsPerLot','(long) (lots * unitsPerLot)'),'NOT YET: totalUnits for 2000'),
               ('flag-equality',fixed.replace('(flags & mask) != 0','flags == mask'),'NOT YET: hasFlag for 3'),
               ('caller',fixed.replace('long units = totalUnits(lots, unitsPerLot);','long units = lots * unitsPerLot;'),'NOT YET: case 1'),
               ('nan-guard',fixed.replace('!(massPerUnit >= 0 && massPerUnit <= 100)','massPerUnit < 0 || massPerUnit > 100'),'NOT YET: case 10'),
               ('format',fixed.replace('%.2f kg','%.1f kg'),'NOT YET: case 1'),
               ('stalled',fixed.replace('        Scanner input =', '        while (Boolean.parseBoolean("true")) {}\n        Scanner input ='),'did not finish within 10 seconds')]
    for label,code,diagnostic in mutations:
        (folder/'StockReport.java').write_text(code,encoding='utf-8');(folder/'CheckStockReport.java').write_text(checker,encoding='utf-8')
        result=subprocess.run([javac,'--release','21','StockReport.java','CheckStockReport.java'],cwd=folder,capture_output=True,text=True,timeout=30)
        check(result.returncode==0,'Stock checker mutation compiles: '+label)
        result=subprocess.run([java,'CheckStockReport'],cwd=folder,capture_output=True,text=True,timeout=15)
        check(result.returncode==1 and diagnostic in result.stdout and not result.stderr,'Stock checker rejects faulty '+label)
    outputs=['4000000000\n30','0.30000000000000004\nfalse\ntrue','Units: 4000000000; mass: 2.50 kg; ready: true; 100%','A\nB!','4000000000,2.5']
    snippets=[s['code'] for s in data['steps'] if s.get('code')]
    check(len(snippets)==len(outputs),'Every runnable lesson snippet has a separate expected transcript.')
    extras=[('precision','float f=16777217; double d=9007199254740993L; System.out.println(f); System.out.println(d);','1.6777216E7\n9.007199254740992E15'),
            ('char','System.out.println(\'2\'+1);System.out.println("".length());System.out.println((int)-2.9);','51\n0\n-2'),
            ('shifts','System.out.println(12<<32);System.out.println(12>>>1);','12\n6'),
            ('width','System.out.printf(java.util.Locale.ROOT,"[%8d] %c %%%n",3,\'S\');','[       3] S %')]
    for label,code,result in [(str(i),code,result) for i,(code,result) in enumerate(zip(snippets,outputs))]+extras:
        run_folder('primitive-fragment-'+label,{'Snippet.java':'public class Snippet {public static void main(String[] args) {\n'+code+'\n}}'},'Snippet',result)
    folder=qa/'primitive-errors';folder.mkdir(exist_ok=True)
    for label,code in [('long-suffix','long n=4000000000;'),('float-suffix','float f=0.5;'),('byte-range','byte n=128;'),('promotion','byte n=1; n=n+1;'),('separator','double n=1_.25;'),('null-primitive','int n=null;')]:
        (folder/'Snippet.java').write_text('public class Snippet {public static void main(String[] args) {'+code+'}}',encoding='utf-8')
        result=subprocess.run([javac,'--release','21','Snippet.java'],cwd=folder,capture_output=True,text=True,timeout=30)
        check(result.returncode!=0,'Compiler rejects the demonstrated hazard: '+label)
    for label,code,error in [('null','String text=null; System.out.println(text.length());','NullPointerException'),('format','System.out.printf("%.2f", 4L);','IllegalFormatConversionException')]:
        run_folder('primitive-runtime-'+label,{'Snippet.java':'public class Snippet {public static void main(String[] args) {'+code+'}}'},'Snippet','',1,error)
    record=(root/'java/practice/PrimitiveOutputRecord.md').read_text(encoding='utf-8')
    check(all(word in record for word in ['3000','NaN','Git','help']),'Written evidence covers changed bounds, non-finite input, Git and assistance.')
    check(all(word in fixed for word in ['totalUnits(lots, unitsPerLot)','hasFlag(flags, 1)','hasFlag(flags, 2)','Locale.ROOT']),'Reference visibly calls the required helpers and uses stable formatting.')
    pdf=PdfReader(root/'output/pdf'/data['pdf']);pdf_text=' '.join(p.extract_text() or '' for p in pdf.pages)
    check(all(len((p.extract_text() or '').strip())>200 for p in pdf.pages),'Primitive PDF has no near-empty pages.')
    check(all(word in pdf_text for word in ['PrimitiveValues','WideTotals','TextCard','TokenLineTrap','TokenLineFixed','BitwiseFlags','DispatchSummary','StockReport','PrimitiveOutputRecord','Teacher evidence']),'Primitive PDF includes examples, independent work, reference and evidence.')
    check(pdf_text.count('public class TokenLineFixed')==1,'PDF renders the secondary example exactly once.')
    check((root/'site/index.html').read_text(encoding='utf-8').count('public class TokenLineFixed')==1,'Website renders the secondary example exactly once.')
    check((root/'output/pdf'/data['pdf']).read_bytes()==(root/'site/downloads'/data['pdf']).read_bytes(),'Primitive PDF download is current.')
    check('window.PRIMITIVE_DATA=' in (root/'site/index.html').read_text(encoding='utf-8'),'Primitive content is present in the built site.')
    with zipfile.ZipFile(root/'site/downloads/java-practice.zip') as archive:
        for name in ['examples/PrimitiveValues.java','examples/WideTotals.java','examples/TextCard.java','examples/TokenLineTrap.java','examples/TokenLineFixed.java','examples/BitwiseFlags.java','examples/DispatchSummary.java','practice/StockReport.java','practice/CheckStockReport.java','solutions/StockReport.java','practice/PrimitiveOutputRecord.md']:
            check(archive.read(name)==(root/'java'/name).read_bytes(),'Java pack contains current '+name)
    with zipfile.ZipFile(root/'site/downloads/java-marathon-offline.zip') as archive:
        check(archive.read('assets/primitive-lab.js')==(root/'web/primitive-lab.js').read_bytes(),'Offline bit model is current.')
        check(archive.read('downloads/'+data['pdf'])==(root/'output/pdf'/data['pdf']).read_bytes(),'Offline primitive PDF is current.')

if __name__=='__main__':
    root=Path(__file__).resolve().parents[1];qa=root/'tmp/qa';qa.mkdir(exist_ok=True)
    javac='C:/Users/DELL/.jdks/temurin-21.0.12.1/bin/javac.exe';java='C:/Users/DELL/.jdks/temurin-21.0.12.1/bin/java.exe'
    checks=[]
    def check(value,message):
        assert value,message
        checks.append(message);print('PASS:',message,flush=True)
    def source(name):return (root/'java'/name).read_text(encoding='utf-8')
    def run_folder(label,files,main,expected,exit_code=0,error_contains=None,stdin=None,exact_output=False):
        folder=qa/label;folder.mkdir(exist_ok=True)
        for name,code in files.items():(folder/name).write_text(code,encoding='utf-8')
        result=subprocess.run([javac,'--release','21',*files],cwd=folder,capture_output=True,text=True,timeout=30)
        check(result.returncode==0,label+' compiles. '+result.stderr)
        result=subprocess.run([java,main],cwd=folder,capture_output=True,text=True,input=stdin,timeout=15)
        output=result.stdout if exact_output else result.stdout.strip()
        check(result.returncode==exit_code and output==expected and (error_contains in result.stderr if error_contains else not result.stderr),label+' matches output and status. '+repr(output))
    verify_primitive_output(source,run_folder,javac,java,qa,check)
    print(f'PASS: {len(checks)} focused Unit 20 checks.')
