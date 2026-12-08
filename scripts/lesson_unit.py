"""Shared small-step HTML and PDF renderer for further foundation units."""
from html import escape as esc
from pathlib import Path
from method_lab import render_method_lab
from menu_lab import render_menu_lab
from arithmetic import table_html
from boundaries_lab import render_test_lab
from loops_lab import render_loop_lab
from for_lab import render_for_lab
from input_loop_lab import render_input_loop_lab
from nested_lab import render_nested_lab
from debugger_lab import render_debugger_lab
from git_lab import render_git_lab
from remote_lab import render_remote_lab
from gate_lab import render_gate_recovery, render_reasoning_bank
from choices_lab import render_update_lab
from primitive_lab import render_bitwise_lab
from algorithm_lab import render_work_lab
from missions import render_step as render_mission_step

# Unit number -> number of drills; set by build.py so each unit links to its own drills.
DRILL_COUNTS = {}
# Unit number -> the weekly build that this unit unlocks; set by build.py.
BUILD_LINKS = {}
# Units whose own subject is Git or the observed gate already handle commits explicitly.
NO_COMMIT_BOX = {'git', 'git-sharing', 'block1-gate'}
# Route -> 'Go deeper' entry; set by build.py.
DEPTH = {}
# Route -> {'faded': ..., 'prove': ...}; set by build.py.
PRACTICE = {}


from think import think_boxes, think_boxes_pdf

def commit_text(reference):
    name = Path(reference).name
    return (f'git status\ngit add {name}\ngit commit -m "Complete {Path(reference).stem} and its tests"',
            'Commit this version once it passes your own tests and the checker. One commit per exercise is the habit the course builds: by the end of Block 1 your repository should show 30 or more meaningful commits. Write your own message saying what changed. If Git is not set up yet, use the early local Git guide linked from the setup page.')


def render_console_lab(uid):
    return f'''<div class="score-lab" id="{uid}-console-lab"><h3>Watch one line arrive</h3><p>Start the model, type a name, then submit it as if pressing Enter in the terminal. Typing alone does not finish the read.</p><button id="{uid}-console-start" class="button button-outline" type="button">Start model</button><p id="{uid}-console-state" role="status">Not started</p><form id="{uid}-console-form"><label for="{uid}-console-line">Your input line (spaces are allowed)</label><div class="input-row"><input id="{uid}-console-line" type="text" autocomplete="off" disabled><button id="{uid}-console-submit" class="button button-green" type="submit" disabled>Send line / Enter</button></div></form><h4>Program output</h4><pre id="{uid}-console-output" class="terminal console-output" aria-live="polite"></pre><h4>Stored readerName</h4><p id="{uid}-console-value">Not read yet</p><p class="small-note">This is a step model of NameEcho.java, not Java execution. Program output is shown separately from your typed answer. Quotes around stored text are notation; they are not extra characters in the name. Run the actual Java file in your terminal.</p></div>'''


def render_conditions_lab(uid):
    rows=''.join(f'<tr><td><code>{esc(expression)}</code></td><td id="{uid}-condition-{key}"></td></tr>' for key,expression in [('lower','pagesRead >= 10'),('upper','pagesRead <= 20'),('inside','pagesRead >= 10 && pagesRead <= 20'),('outside','pagesRead < 10 || pagesRead > 20'),('not','!inRange')])
    return f'''<div class="score-lab" id="{uid}-conditions-lab"><h3>Find where the answer changes</h3><p>The accepted range is 10 through 20 pages, inclusive. Predict the answers for 9, 10, 20 and 21 before evaluating each value.</p><form id="{uid}-conditions-form" novalidate><label for="{uid}-condition-count">Pages read (whole number from -5 to 30)</label><div class="input-row"><input id="{uid}-condition-count" type="number" min="-5" max="30" step="1" value="15" required><button class="button button-green" type="submit">Evaluate the rules</button></div></form><p id="{uid}-conditions-feedback" class="feedback" aria-live="polite">Predict first, then evaluate.</p><div id="{uid}-conditions-results" hidden><p id="{uid}-condition-snapshot"></p><div class="teaching-table-wrap"><table class="teaching-table"><thead><tr><th>Expression</th><th>Boolean result</th></tr></thead><tbody>{rows}</tbody></table></div><p id="{uid}-condition-explanation"></p></div><p class="small-note">This model shows the values of the listed expressions for the evaluated count. Editing the input alone does not recompute them. It is not a Java runner. Step 6 explains which parts of a combined expression Java evaluates.</p></div>'''


def render_branch_lab(uid):
    rows=''.join(f'<tr><td><code>{esc(statement)}</code></td><td id="{uid}-branch-{key}">Not reached</td></tr>' for key,statement in [('condition','if (pagesRead >= 10)'),('if','println("Target met")'),('else','println("Keep reading")'),('after','println("Check finished")')])
    return f'''<div class="score-lab" id="{uid}-branch-lab"><h3>Watch one decision run</h3><p>Choose a count, predict the path, then start. Each Next action advances one part of ReadingDecision after the input has been read.</p><form id="{uid}-branch-form" novalidate><label for="{uid}-branch-count">Pages read for the next run (whole number 0-30)</label><div class="input-row"><input id="{uid}-branch-count" type="number" min="0" max="30" step="1" value="9" required><button class="button button-green" type="submit">Start / restart trace</button></div></form><p id="{uid}-branch-feedback" class="feedback" aria-live="polite">Predict the selected message before starting.</p><div id="{uid}-branch-results" hidden><p id="{uid}-branch-snapshot"></p><div class="teaching-table-wrap"><table class="teaching-table"><thead><tr><th>Statement (println is abbreviated)</th><th>Trace status</th></tr></thead><tbody>{rows}</tbody></table></div><h4>Output after the input prompt</h4><pre id="{uid}-branch-output" class="terminal console-output" aria-live="polite"></pre></div><button id="{uid}-branch-next" class="button button-outline" type="button" disabled>Next action</button><p class="small-note">This is a model of the decision in ReadingDecision.java, not a Java runner. Editing the input does not change a run already started. Restart to use a new count; the input prompt is omitted from this trace.</p></div>'''


def render_unit(data, code, read_java):
    uid=data['id'];steps=data['steps'];parts=[]
    for i,step in enumerate(steps):
        sid=step['id'];content=''.join(f'<p>{esc(p)}</p>' for p in step['paragraphs'])
        if step.get('reference') and PRACTICE.get(uid,{}).get('faded'):
            from practice_page import faded_html
            content=faded_html(PRACTICE[uid]['faded'],code)+content
        if step.get('code'):content+=code(step['code'])
        if step.get('commands'):content+=f'<pre class="terminal"><code>{esc(step["commands"])}</code></pre>'
        if step.get('source'):content+=code(read_java(step['source']),numbered=step.get('sourceNumbered',False))
        for extra in step.get('additionalSources',[]):
            content+=f'<h3>{esc(extra["title"])}</h3>'+code(read_java(extra['source']))
        if step.get('table'):content+=table_html(step['table'])
        content+=''.join(f'<p>{esc(p)}</p>' for p in step.get('after',[]))
        # Optional plain-language boxes (WRITING_STYLE.md): the one idea to hold on to, and the mistake beginners really make.
        if step.get('practiceDownload'):
            content+='<p><a class="button button-green" href="downloads/java-practice.zip" download>Download the Java files and record template</a></p>'
        if i==0 and data.get('supportPrompt'):
            content+=f'<div class="callout"><p>{esc(data["supportPrompt"])}</p><button id="{uid}-support" class="button button-outline" type="button">Record support used</button><p id="{uid}-support-feedback" aria-live="polite"></p></div>'
        if step.get('lab')=='console':content+=render_console_lab(uid)
        elif step.get('lab')=='conditions':content+=render_conditions_lab(uid)
        elif step.get('lab')=='branches':content+=render_branch_lab(uid)
        elif step.get('lab')=='test-matrix':content+=render_test_lab(data)
        elif step.get('lab')=='while-trace':content+=render_loop_lab(uid)
        elif step.get('lab')=='for-trace':content+=render_for_lab(uid)
        elif step.get('lab')=='sentinel-trace':content+=render_input_loop_lab(uid)
        elif step.get('lab')=='nested-trace':content+=render_nested_lab(uid)
        elif step.get('lab')=='debugger-trace':content+=render_debugger_lab(data)
        elif step.get('lab')=='method-trace':content+=render_method_lab(uid)
        elif step.get('lab')=='menu-trace':content+=render_menu_lab(uid)
        elif step.get('lab')=='git-trace':content+=render_git_lab(uid)
        elif step.get('lab')=='remote-trace':content+=render_remote_lab(uid)
        elif step.get('lab')=='gate-recovery':content+=render_gate_recovery(uid)
        elif step.get('lab')=='reasoning-bank':content+=render_reasoning_bank(uid)
        elif step.get('lab')=='update-trace':content+=render_update_lab(uid)
        elif step.get('lab')=='bitwise-values':content+=render_bitwise_lab(uid)
        elif step.get('lab')=='work-counts':content+=render_work_lab(uid)
        elif step.get('lab'):
            content+=f'''<div class="score-lab" id="{uid}-lab"><h3>Compare when the conversion happens</h3><p>Choose 0-100 total points and 1-10 sessions. Predict the three results before calculating.</p><form id="{uid}-lab-form" novalidate><div class="packing-inputs"><label for="{uid}-total">Total points (int)<input id="{uid}-total" type="number" min="0" max="100" step="1" value="7" required></label><label for="{uid}-sessions">Completed sessions (int)<input id="{uid}-sessions" type="number" min="1" max="10" step="1" value="2" required></label></div><button class="button button-green" type="submit">Compare the calculations</button></form><p id="{uid}-lab-feedback" class="feedback" aria-live="polite"></p><div id="{uid}-lab-results"><div class="teaching-table-wrap"><table class="teaching-table"><thead><tr><th>Stored in a double</th><th>What happened first?</th><th>Result</th></tr></thead><tbody><tr><td>points / sessions</td><td>Integer division</td><td id="{uid}-integer-result">3.0</td></tr><tr><td>(double) (points / sessions)</td><td>Integer division, then a cast</td><td id="{uid}-late-result">3.0</td></tr><tr><td>(double) points / sessions</td><td>Convert an operand, then divide</td><td id="{uid}-early-result">3.5</td></tr></tbody></table></div><p id="{uid}-lab-explanation" aria-live="polite"></p></div><p class="small-note">This teaching model compares the restricted small inputs above. Run LearningSummary.java to execute the Java version. It is not a browser Java compiler.</p></div>'''
        if step.get('question'):
            q=step['question'];content+=f'<form class="foundation-check" data-{uid}-check="{sid}"><fieldset><legend>Pause and check: {esc(q["prompt"])}</legend>'+''.join(f'<label class="answer-option"><input type="radio" name="{sid}" value="{n}"><span>{esc(a)}</span></label>' for n,a in enumerate(q['options']))+f'</fieldset><button class="button button-outline" type="submit">Check this step</button><p id="{sid}-feedback" class="feedback" aria-live="polite"></p></form>'
        content+=think_boxes(step)
        content+=render_mission_step(uid,sid)
        if step.get('hints'):content+=f'<button class="hint-button" type="button" id="{uid}-hint">Give me a small hint</button><p id="{uid}-hint-text" aria-live="polite"></p>'
        if step.get('reference'):
            references=''.join(f'<p>{esc(note)}</p>' for note in step.get('referenceNotes',[]))
            references+=code(read_java(step['reference']))+f'<p>{esc(step["referenceNote"])}</p>'
            for extra in step.get('referenceSources',[]):
                references+=f'<h3>{esc(extra["title"])}</h3>'+code(read_java(extra['source']))+f'<p>{esc(extra["note"])}</p>'
            content+=f'<p><a class="button button-green" href="downloads/java-practice.zip" download>Download examples and practice files</a></p><details id="{uid}-reference" class="foundation-reference"><summary>I have attempted the task. Show the reference.</summary>'+references+'</details>'
            if uid not in NO_COMMIT_BOX:
                commands,advice=commit_text(step['reference'])
                content+=f'<div class="callout commit-step"><strong>Commit this version</strong><p>{esc(advice)}</p><pre class="terminal"><code>{esc(commands)}</code></pre></div>'
        if step.get('referenceCommands'):
            content+=f'<details id="{uid}-reference" class="foundation-reference"><summary>I have attempted the task. Show the reference sequence.</summary><pre class="terminal"><code>{esc(step["referenceCommands"])}</code></pre><p>{esc(step["referenceText"])}</p></details>'
        if i==len(steps)-1:
            content+=f'<form id="{uid}-review-form"><label for="{uid}-review-answer">{esc(data["review"]["label"])}</label><div class="input-row"><input id="{uid}-review-answer" required placeholder="{esc(data["review"].get("placeholder", "First output, second output"))}"><button class="button button-green" type="submit">Check & record attempt</button></div><p id="{uid}-review-feedback" class="feedback" aria-live="polite"></p></form><form id="{uid}-complete-form" class="completion-card"><h3>Check your own work</h3>'+''.join(f'<label class="check-label"><input type="checkbox" required><span>{esc(c)}</span></label>' for c in data['completionChecks'])+f'<p>{esc(data.get("completionNote", "This records self-reported completion. Use a fresh problem and an explanation to assess independent understanding."))}</p><button id="{uid}-complete" class="button button-green" type="submit">Complete this lesson & schedule review</button><p id="{uid}-completion-feedback" aria-live="polite"></p></form><h3>Your review dates for this lesson</h3><div id="{uid}-review-dates"></div><p>The backup in <a href="#revision">Review & progress</a> includes all delivered lessons.</p><div class="callout">{esc(data["next"])}</div>'
        if i==len(steps)-1 and PRACTICE.get(uid,{}).get('prove'):
            from practice_page import prove_html
            content+=prove_html(PRACTICE[uid]['prove'])
        if i==len(steps)-1 and DEPTH.get(uid):
            from depth_page import depth_html
            content+=depth_html(DEPTH[uid],code)
        if i==len(steps)-1 and BUILD_LINKS.get(data['number']):
            _b=BUILD_LINKS[data['number']]
            content+=f'<div class="callout"><strong>You can now do Build {_b["number"]}: {esc(_b["title"])}</strong><p>A small complete program that uses this unit and the ones before it.</p><a class="button button-green" href="#builds/{_b["id"]}">Open Build {_b["number"]}</a></div>'
        if i==len(steps)-1 and DRILL_COUNTS.get(data['number']):
            content+=f'<p><a class="button button-outline" href="#drills/drills-u{data["number"]}">Practise: {DRILL_COUNTS[data["number"]]} short drills for this unit</a></p>'
        if i==len(steps)-1 and data.get('nextRoute'):content+=f'<p><a class="button button-green" href="#{data["nextRoute"]}">Open the next unit</a></p>'
        previous=f'<a class="button button-outline" href="#{uid}/{steps[i-1]["id"]}">Previous step</a>' if i else f'<a class="button button-outline" href="#{data["previous"]["route"]}">Revisit {esc(data["previous"]["label"])}</a>'
        following=f'<a class="button button-green" href="#{uid}/{steps[i+1]["id"]}">Next: {esc(steps[i+1]["shortTitle"])}</a>' if i+1<len(steps) else '<a class="button button-outline" href="#curriculum">Return to the block map</a>'
        parts.append(f'<section id="{sid}" class="foundation-step" data-{uid}-step><span class="step-label">SMALL STEP {i+1} OF {len(steps)}</span><h2>{esc(step["title"])}</h2><p class="step-goal">In this step: {esc(step["goal"])}</p>{content}<div class="takeaway"><strong>Keep this idea</strong><p>{esc(step["takeaway"])}</p></div><div class="foundation-buttons">{previous}{following}</div></section>')
    nav=''.join(f'<a href="#{uid}/{s["id"]}" data-{uid}-link="{s["id"]}"><span>{i}</span>{esc(s["shortTitle"])}</a>' for i,s in enumerate(steps,1))
    return f'<section data-view="{uid}" class="view narrow-view" aria-labelledby="{uid}-title"><span class="eyebrow">BLOCK 01 / UNIT {data["number"]}</span><h1 id="{uid}-title">{esc(data["title"])}</h1><p class="lead">{esc(data["subtitle"])}</p><p>{esc(data["introduction"])}</p><p>{esc(data["studyAdvice"])}</p><a class="button button-outline" href="downloads/{data["pdf"]}" download>Download this lesson as PDF</a><details class="readiness"><summary>Check the prerequisites before starting</summary><div class="prerequisite-card"><ul>'+''.join(f'<li>{esc(p)}</li>' for p in data['prerequisites'])+f'</ul><p>{esc(data["readiness"])}</p><a href="#{data["previous"]["route"]}">Revisit the previous unit</a></div></details><details><summary>What will this help me do?</summary><ul>'+''.join(f'<li>{esc(o)}</li>' for o in data['outcomes'])+f'</ul></details><nav class="foundation-nav" aria-label="{esc(data["title"])} steps">{nav}</nav>'+''.join(parts)+f'<details><summary>Teacher evidence and recovery</summary><p>{esc(data["teacherNote"])}</p></details></section>'


def make_unit_pdf(path,data,read_java):
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Preformatted, Table, TableStyle, PageBreak, KeepTogether, Spacer
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    for name,file,base in [('U-Body','segoeui.ttf','Helvetica'),('U-Bold','segoeuib.ttf','Helvetica-Bold'),('U-Display','georgia.ttf','Times-Roman'),('U-Mono','consola.ttf','Courier')]:
        font=Path('C:/Windows/Fonts')/file
        pdfmetrics.registerFont(TTFont(name,str(font)) if font.exists() else pdfmetrics.Font(name,base,'WinAnsiEncoding'))
    green=colors.HexColor('#173c35');pale=colors.HexColor('#eef2e7');styles=getSampleStyleSheet()
    for name,font,size,leading in [('Body','U-Body',10,14.5),('Title','U-Display',23,27),('Sub','U-Bold',11,15),('Small','U-Body',8.5,11.5),('Mono','U-Mono',8.5,11.5)]:
        if data.get('pdfCompact') and name in ['Body','Mono']:leading-=0.5
        styles.add(ParagraphStyle(name='U'+name,fontName=font,fontSize=size,leading=leading,textColor=green,spaceAfter=6 if name=='Small' or data.get('pdfCompact') else 8,spaceBefore=4 if name in ['Title','Sub'] else 0,keepWithNext=name in ['Title','Sub']))
    def p(text,style='Body'):return Paragraph(esc(text),styles['U'+style])
    def code(text):return Preformatted(text,styles['UMono'])
    def table(value):
        count=len(value['headers']);flow=Table([[p(c,'Small') for c in value['headers']]]+[[p(c,'Small') for c in row] for row in value['rows']],colWidths=value.get('pdfColWidths',[495/count]*count),repeatRows=1,hAlign='LEFT')
        padding=4 if data.get('pdfCompact') else 5
        flow.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),pale),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,-1),.3,colors.HexColor('#d6dfce')),('TOPPADDING',(0,0),(-1,-1),padding),('BOTTOMPADDING',(0,0),(-1,-1),padding)]));return flow
    story=[p(f'JAVA MARATHON / BLOCK 01 / UNIT {data["number"]}','Small'),p(data['title'],'Title'),p(data['subtitle']),p(data['introduction']),p(data['studyAdvice']),p('Before you start','Sub')]+[p('- '+x) for x in data['prerequisites']]+[p(data['readiness']),p('What you will be able to do','Sub')]+[p('- '+x) for x in data['outcomes']]
    story += [p('Use the website downloads for runnable examples and starters. Install a JDK before going offline. Predict before running; attempt the independent task before opening its reference.','Small')]
    for i,s in enumerate(data['steps'],1):
        story += [PageBreak(),p(f'Step {i}: {s["title"]}','Title'),p('In this step: '+s['goal'],'Sub')]
        if s.get('reference') and PRACTICE.get(data['id'],{}).get('faded'):
            from practice_page import faded_pdf
            story += faded_pdf(PRACTICE[data['id']]['faded'],p,code)+[p('Now the full task','Sub')]
        story += [p(t) for t in s['paragraphs']]
        if s.get('code'):story.append(code(s['code']))
        if s.get('commands'):story.append(code(s['commands']))
        if s.get('pdfBreakBeforeSource'):
            story += [PageBreak(),p(s['pdfBreakBeforeSource'],'Title')]
        if s.get('source'):
            source_text=read_java(s['source'])
            if s.get('sourceNumbered'):source_text='\n'.join(f'{n:02}  {line}' for n,line in enumerate(source_text.splitlines(),1))
            story.append(code(source_text))
        for extra in s.get('additionalSources',[]):
            story += [PageBreak(),p(extra['title'],'Title'),code(read_java(extra['source']))]
        if s.get('pdfBreakBeforeTable'):story += [PageBreak(),p(s['pdfBreakBeforeTable'],'Title')]
        if s.get('table'):story += [table(s['table']),Spacer(1,10)]
        if s.get('pdfBreakBeforeAfter'):story += [PageBreak(),p(s['pdfBreakBeforeAfter'],'Title')]
        story += [p(t) for t in s.get('after',[])]
        if s.get('lab'):story += [p('Paper version of the model','Sub'),p(s.get('labPaper','Use 7 points over 2 sessions, then 9 over 2. For each case write the value after integer division, after casting that result, and after converting an operand before division. Check using the table above and a Java program.'))]
        if s.get('question'):
            q=s['question'];story.append(KeepTogether([p('Pause and check','Sub'),p(q['prompt'])]+[p(f'{chr(65+n)}. {a}') for n,a in enumerate(q['options'])]))
        story.append(KeepTogether(think_boxes_pdf(s,p)+[p('Keep this idea','Sub'),p(s['takeaway'])]))
        if s.get('reference') and data['id'] not in NO_COMMIT_BOX:
            commands,advice=commit_text(s['reference']);story += [p('Commit this version','Sub'),p(advice),code(commands)]
        if s.get('reference') or s.get('referenceCommands'):story.append(KeepTogether([p('Your explanation','Sub'),p(data.get('explanationPrompt','Why did you choose each type? Where does the conversion happen?')),p('________________________________________________________')]))
        if i==len(data['steps']) and PRACTICE.get(data['id'],{}).get('prove'):
            from practice_page import prove_pdf
            story += prove_pdf(PRACTICE[data['id']]['prove'],p,code)
        if i==len(data['steps']) and DEPTH.get(data['id']):
            from depth_page import depth_pdf
            story += depth_pdf(DEPTH[data['id']],p,code)
        if i==len(data['steps']):story += [p(data.get('pdfReviewLabel','Your two predicted outputs: __________ , __________')),p('Completion checklist','Sub')]+[p('[ ] '+c) for c in data['completionChecks']]
    if data.get('pdfOmitReferences'):
        def learner_footer(canvas,doc):
            w,h=A4;canvas.setFont('U-Body',8);canvas.setFillColor(green)
            canvas.drawString(50,h-32,'JAVA MARATHON / BLOCK 1 LEARNER GATE')
            canvas.drawString(50,30,'Preserve the first attempt. Record support and recovery.')
            canvas.drawRightString(w-50,30,str(doc.page))
        SimpleDocTemplate(str(path),pagesize=A4,leftMargin=50,rightMargin=50,topMargin=58,bottomMargin=50,title=data['title'],author='Java Marathon').build(story,onFirstPage=learner_footer,onLaterPages=learner_footer)
        return
    if any(s.get('question') for s in data['steps']):
        story += [PageBreak(),p('Hints and reference answers','Title'),p('Attempt the tasks first. After using a reference, close it and solve a changed requirement.')]
    for s in data['steps']:
        if s['id'] in data.get('pdfAnswerBreakBefore',[]):
            story += [PageBreak(),p('Reference answers continued','Title')]
        if s.get('question'):
            q=s['question'];story.append(KeepTogether([p(s['shortTitle'],'Sub'),p(q['prompt']),p('Answer: '+q['options'][q['answer']]),p(q['feedback'][q['answer']])]))
    build=next(s for s in data['steps'] if s.get('reference') or s.get('referenceCommands'))
    story += [Spacer(1,12) if data.get('pdfHintsOnAnswerPage') else PageBreak(),p('Independent-task hints and reference','Title')]+[p(f'Hint {n}: {h}') for n,h in enumerate(build['hints'],1)]
    story += [p(note) for note in build.get('referenceNotes',[])]
    if build.get('pdfReferenceBreakBeforeCode'):story += [PageBreak()]
    if build.get('reference'):
        reference_text=read_java(build['reference'])
        if build.get('pdfReferenceSplitBefore'):
            split=reference_text.index(build['pdfReferenceSplitBefore'])
            story += [p(Path(build['reference']).stem+' reference','Sub'),code(reference_text[:split].rstrip()),PageBreak(),p(Path(build['reference']).stem+' reference continued','Title'),code(reference_text[split:]),p(build['referenceNote'])]
        else:story += [p(Path(build['reference']).stem+' reference','Sub'),code(reference_text),p(build['referenceNote'])]
    else:
        story += [p('Git reference sequence','Sub'),code(build['referenceCommands']),p(build['referenceText'])]
    for extra in build.get('referenceSources',[]):
        story += [PageBreak(),p(extra['title'],'Title'),code(read_java(extra['source'])),p(extra['note'])]
    story += [p('Review answer','Sub'),p(data['review']['explanation'])]
    if PRACTICE.get(data['id'],{}).get('prove'):
        from practice_page import prove_answers_pdf
        story += prove_answers_pdf(PRACTICE[data['id']]['prove'],p,code)
    if data.get('pdfBreakBeforeTeacher'):story += [PageBreak()]
    story += [p('Teacher evidence and recovery','Sub'),p(data['teacherNote']),p(data['next'])]
    def decorate(canvas,doc):
        w,h=A4;canvas.setStrokeColor(colors.HexColor('#d6dfce'));canvas.line(50,h-42,w-50,h-42);canvas.setFont('U-Body',8);canvas.setFillColor(green);canvas.drawString(50,h-32,'JAVA MARATHON / '+data['title'].upper());canvas.drawString(50,30,f'Unit {data["number"]} - Read. Predict. Build. Explain.');canvas.drawRightString(w-50,30,str(doc.page))
    SimpleDocTemplate(str(path),pagesize=A4,leftMargin=50,rightMargin=50,topMargin=58,bottomMargin=50,title=data['title'],author='Java Marathon').build(story,onFirstPage=decorate,onLaterPages=decorate)
