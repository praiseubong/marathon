"""Separate assessor keys; learner packet is generated without reference answers."""
from pathlib import Path
from html import escape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Preformatted, PageBreak, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

def make_teacher_gate(path,data,bank,read_java):
    for name,file in [('GateBody','segoeui.ttf'),('GateBold','segoeuib.ttf'),('GateMono','consola.ttf')]:
        pdfmetrics.registerFont(TTFont(name,str(Path('C:/Windows/Fonts')/file)))
    styles=getSampleStyleSheet();green=colors.HexColor('#173c35')
    for name,font,size,leading in [('Body','GateBody',10,14),('Title','GateBold',20,25),('Sub','GateBold',11,15),('Mono','GateMono',8.5,11)]:
        styles.add(ParagraphStyle(name='Gate'+name,fontName=font,fontSize=size,leading=leading,textColor=green,spaceAfter=7,keepWithNext=name in ['Title','Sub']))
    def p(t,s='Body'):return Paragraph(escape(t),styles['Gate'+s])
    story=[p('Block 1 gate: assessor guide','Title'),p('Keep the learner first attempt and fresh retry separate from these keys.'),p(data['teacherNote']),p('Source basis','Sub'),p('Stage 1 Block Specifications (4 November 2026), pages 4-8; 270-Day Java Curriculum - Master Blueprint, pages 28-29. Approved prerequisite corrections retain arrays/string algorithms and formal complexity in Block 2. Units 01-22 plus Unit 23 preparation teach the assessed scope.'),p('Original assessment demand','Sub'),p('Observe complete plain-English writing with a command-line run, an exact pre-run nested trace, three source compile defects plus a logic repair, justified primitive/loop choice and actual meaningful hosted Git history. The ten-minute rule-method target is diagnostic; pilot the full gate workload rather than inventing timings.')]
    for title,notes in [
        ('Form equivalence and evidence',['A SessionAudit: 0-5 records, 0-90 minutes, count positive, sum/peak/two-decimal zero-safe average and retries. B ParcelAudit: same control/state demand, 0-80 weight and count below 40. Require an entire class/main from English; method/checker wrappers are supplied only for labels.','A/B traces each have exactly twenty source lines, nested scope, continue and labelled break. They change skip/bound/update values. Repair A resets the accumulator; B omits the inclusive last term, each after three separate compile source defects.','Keep initial observations even when wrong. Use Not yet / With support / Independent (observed) / Retained (fresh delayed) for each required dimension; support or prior key exposure requires an unseen variation. Do not average away tracing or another essential dimension.']),
        ('Trace keys and reached actions',['A exact lines: 1:1=1; 1:3=2; 2:1=4; 2:3=6; Total=6. Outer tests 2, outer updates 1. Inner body entries 6, inner tests 7, inner updates 5, continues 2. Four body prints plus one summary. Labelled break skips both remaining headers; row/seat are out of scope afterward.','B exact lines: 1:1=1; 1:2=3; 1:4=7; 2:1=8; 2:2=10; Total=10. Outer tests 2, updates 1. Inner body entries 6, tests 7, updates 5, continue 1. Five body prints plus one summary.','Check a written row/seat/total/next-action table at every reached body before running; output guesses alone are insufficient. Ask why continue reaches an update while labelled break does not.']),
        ('Compile and logic repair keys',['A first source defects: missing semicolon after count=3; incompatible int 1 assigned to boolean ready; undefined total printed instead of subtotal. After these fixes, the inside-loop subtotal=0 yields 3 for count 3. Remove that repeated reset; sums for 0/3/4 are 0/6/10.','B source defects: String "3" assigned to int rounds; missing semicolon after total=0; undefined result printed instead of total. After compile repair, item<rounds omits the last term and gives 6 for rounds 3. Restore <=; results 0/3/4 are 0/12/20.','Compiler wording/cascade counts vary. Assess three SOURCE causes, not three output messages. Require file/line/description, focused fix/recompile, first failing logic case, real paused values and regression tests.']),
        ('Reasoning, tools and hosted sharing',['Session total at most 5*90=450 and counters fit int. A huge integral total may need long and widening before multiplication; fractional average needs pre-division conversion and zero guard. Known records justify for; unknown retries justify while; do/while fits mandatory first prompting.','GCD subtraction guards zero before repeating, preserves common divisors, decreases a larger positive value and ends at equality. 98/7 uses thirteen subtraction body visits versus one modulo body visit; neither claim is formal complexity.','Inspect actual command paths, JDK/runtime/bytecode/main explanations and fresh IntelliJ source/SDK/run/debug identity. Observe meaningful source/evidence history, owner/access/origin, remote ID/source and receiving compilation plus a return change. Bare local QA cannot establish hosted or learner evidence.']),
        ('Targeted recovery and delayed transfer',['Writing: trace one rejection, zero count and three accepted values before rewriting from a changed brief. Reading: enumerate only reached headers and jump targets; retry a fresh parameter set. Debugging: isolate one diagnostic source cause, then the smallest failing logic case.','Reasoning: name the deciding property, assumption and changed case; topic-name recall alone is insufficient. Sharing: inspect root/index/remote/ref preconditions and preserve both histories; recover in a separate practice repository.','Sample every topic group during study/review; select an unseen mixed six-form set during assessment. +1/+7/+30-day tasks need actual fresh artifacts, support and observation. Record active/student/teacher time; no raw item/commit/check count proves mastery or workload. Full block closure still needs observed gate/retry, hosted/IDE, retention and pilot/hour evidence.'])]:
        story += [PageBreak(),p(title,'Title')]+[p(n) for n in notes]
    for cls in ['SessionAudit','ParcelAudit']:
        source=read_java('gate/solutions/'+cls+'.java');lines=source.splitlines()
        story += [PageBreak(),p(cls+' reference (first part)','Title'),Preformatted('\n'.join(lines[:29]),styles['GateMono']),PageBreak(),p(cls+' reference (continued)','Title'),Preformatted('\n'.join(lines[29:]),styles['GateMono'])]
    story += [PageBreak(),p('Label and repair references','Title')]
    for cls in ['GateSignals','RetrySignals','GateRepairA','GateRepairB']:
        if cls=='GateRepairA':story += [PageBreak(),p('Repair references','Title')]
        story += [p(cls,'Sub'),Preformatted(read_java('gate/solutions/'+cls+'.java'),styles['GateMono'])]
    topics=list(dict.fromkeys(i['topic'] for i in bank['items']))
    for topic in topics:
        story += [PageBreak(),p('Reasoning: '+topic,'Title')]
        for item in [i for i in bank['items'] if i['topic']==topic]:
            story += [KeepTogether([p(item['id']+' / '+item['formName'],'Sub'),p(item['prompt']),p('Deciding property: '+item['answer']),p('Fresh variation: '+item['variation'])])]
    def decorate(canvas,doc):
        w,h=A4;canvas.setFont('GateBody',8);canvas.setFillColor(green);canvas.drawString(50,h-32,'JAVA MARATHON / BLOCK 1 ASSESSOR GUIDE');canvas.drawString(50,30,'Observed work. Fresh retry. Targeted recovery.');canvas.drawRightString(w-50,30,str(doc.page))
    SimpleDocTemplate(str(path),pagesize=A4,leftMargin=50,rightMargin=50,topMargin=58,bottomMargin=50,title='Block 1 assessor guide and reasoning bank',author='Java Marathon').build(story,onFirstPage=decorate,onLaterPages=decorate)
