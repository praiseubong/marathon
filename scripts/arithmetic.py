"""Render Unit 4 from its shared lesson content."""
from html import escape as esc
from pathlib import Path
from missions import render_step as render_mission_step



from think import think_boxes, think_boxes_pdf

def table_html(table):
    return '<div class="teaching-table-wrap"><table class="teaching-table"><thead><tr>'+''.join(f'<th scope="col">{esc(h)}</th>' for h in table['headers'])+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{esc(c)}</td>' for c in row)+'</tr>' for row in table['rows'])+'</tbody></table></div>'


def render_arithmetic(data, code, read_java):
    parts=[]
    for i,step in enumerate(data['steps']):
        content=''.join(f'<p>{esc(p)}</p>' for p in step['paragraphs'])
        if step.get('code'): content+=code(step['code'])
        if step.get('source'): content+=code(read_java(step['source']))
        if step.get('table'): content+=table_html(step['table'])
        content+=''.join(f'<p>{esc(p)}</p>' for p in step.get('after',[]))
        if step.get('lab'):
            content+='''<div class="score-lab"><h3>Try packing the pencils</h3><p>Predict both answers before pressing Calculate. Use 0-60 pencils and 1-10 pencils per bag.</p><form id="packing-form" novalidate><div class="packing-inputs"><label for="packing-items">Number of pencils<input id="packing-items" type="number" min="0" max="60" step="1" value="17" required></label><label for="packing-size">Pencils per bag<input id="packing-size" type="number" min="1" max="10" step="1" value="5" required></label></div><button class="button button-green" type="submit">Calculate full bags and leftovers</button></form><p id="packing-feedback" class="feedback" aria-live="polite"></p><div id="packing-results"><div class="summary-band"><span><strong id="packing-full">3</strong>full bags</span><span><strong id="packing-left">2</strong>leftover pencils</span></div><div id="packing-groups" class="packing-groups" aria-hidden="true"></div><p id="packing-explanation" aria-live="polite">3 bags use 15 pencils; 2 pencils remain. 3 * 5 + 2 = 17.</p></div><p class="small-note">This visual model uses the small non-negative whole numbers allowed above. Run PencilBags.java to execute the Java version.</p></div>'''
        if step.get('question'):
            q=step['question'];sid=step['id']
            content+=f'<form class="foundation-check" data-arithmetic-check="{sid}"><fieldset><legend>Pause and check: {esc(q["prompt"])}</legend>'+''.join(f'<label class="answer-option"><input type="radio" name="{sid}" value="{n}"><span>{esc(a)}</span></label>' for n,a in enumerate(q['options']))+f'</fieldset><button class="button button-outline" type="submit">Check this step</button><p id="{sid}-feedback" class="feedback" aria-live="polite"></p></form>'
        content+=render_mission_step('arithmetic',step['id'])
        if step.get('hints'):
            content+='<button class="hint-button" type="button" id="arithmetic-hint">Give me a small hint</button><p id="arithmetic-hint-text" aria-live="polite"></p>'
        if step.get('reference'):
            content+='<p><a class="button button-green" href="downloads/java-practice.zip" download>Download examples and practice files</a></p><details id="arithmetic-reference" class="foundation-reference"><summary>I have attempted the task. Show the reference.</summary>'+code(read_java(step['reference']))+'<p>Close this answer and try the changed group size from a blank main body. Explain why the same expressions still work.</p></details>'
        if step['id']=='arithmetic-review':
            content+='''<form id="arithmetic-review-form"><label for="arithmetic-review-answer">Two outputs, separated by a comma</label><div class="input-row"><input id="arithmetic-review-answer" placeholder="Full rows, leftover seats" required><button class="button button-green" type="submit">Check & record attempt</button></div><p class="feedback" id="arithmetic-review-feedback" aria-live="polite"></p></form><form id="arithmetic-complete-form" class="completion-card"><h3>Check your own work</h3>'''+''.join(f'<label class="check-label"><input type="checkbox" required><span>{esc(c)}</span></label>' for c in data['completionChecks'])+'''<p>Ticking this means you say you finished; it is not a test. To show you really understand, solve a new problem on your own and explain it.</p><button id="arithmetic-complete" class="button button-green" type="submit">Complete arithmetic & schedule review</button><p id="arithmetic-completion-feedback" aria-live="polite"></p></form><h3>Your arithmetic review dates</h3><div id="arithmetic-review-dates"></div><p>Progress for both lessons is included in the backup on <a href="#revision">Review & progress</a>.</p>'''+f'<div class="callout">{esc(data["next"])}</div>'
        if step['id']=='arithmetic-review':content+='<p><a class="button button-green" href="#types">Next unit: Types, names & conversions</a></p>'
        previous=f'<a class="button button-outline" href="#arithmetic/{data["steps"][i-1]["id"]}">Previous step</a>' if i else '<a class="button button-outline" href="#lesson/first-build">Revisit variables</a>'
        following=f'<a class="button button-green" href="#arithmetic/{data["steps"][i+1]["id"]}">Next: {esc(data["steps"][i+1]["shortTitle"])}</a>' if i+1<len(data['steps']) else '<a class="button button-outline" href="#curriculum">Return to the block map</a>'
        parts.append(f'<section id="{step["id"]}" class="foundation-step" data-arithmetic-step><span class="step-label">SMALL STEP {i+1} OF {len(data["steps"])}</span><h2>{esc(step["title"])}</h2><p class="step-goal">In this step: {esc(step["goal"])}</p>{content}{think_boxes(step,esc)}<div class="takeaway"><strong>Keep this idea</strong><p>{esc(step["takeaway"])}</p></div><div class="foundation-buttons">{previous}{following}</div></section>')
    nav=''.join(f'<a href="#arithmetic/{s["id"]}" data-arithmetic-link="{s["id"]}"><span>{i}</span>{esc(s["shortTitle"])}</a>' for i,s in enumerate(data['steps'],1))
    return f'''<section data-view="arithmetic" class="view narrow-view" aria-labelledby="arithmetic-title"><span class="eyebrow">BLOCK 01 / UNIT 04</span><h1 id="arithmetic-title">{esc(data['title'])}</h1><p class="lead">{esc(data['subtitle'])}</p><p>{esc(data['introduction'])}</p><p>Study one step at a time and take breaks as needed. Continue from variables when you can explain and change the one-variable program.</p><a class="button button-outline" href="downloads/arithmetic-and-integer-division.pdf" download>Download this lesson as PDF</a><details class="readiness"><summary>Check the prerequisites before starting</summary><div class="prerequisite-card"><ul>{''.join(f'<li>{esc(p)}</li>' for p in data['prerequisites'])}</ul><p>Quick retrieval: start score at 10, then execute score = score + 3;. Explain why it now holds 13. If this is unclear, <a href="#lesson/increase">revisit assignment</a> before continuing.</p></div></details><details><summary>What will this help me do?</summary><ul>{''.join(f'<li>{esc(p)}</li>' for p in data['outcomes'])}</ul></details><nav class="foundation-nav" aria-label="Arithmetic lesson steps">{nav}</nav>{''.join(parts)}<details><summary>Teacher evidence and recovery</summary><p>{esc(data['teacherNote'])}</p></details></section>'''


def make_arithmetic_pdf(path, data, read_java):
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Preformatted, Table, TableStyle, PageBreak, KeepTogether, Spacer
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    for name,file,base in [('A-Body','segoeui.ttf','Helvetica'),('A-Bold','segoeuib.ttf','Helvetica-Bold'),('A-Display','georgia.ttf','Times-Roman'),('A-Mono','consola.ttf','Courier')]:
        font=Path('C:/Windows/Fonts')/file
        if font.exists(): pdfmetrics.registerFont(TTFont(name,str(font)))
        else: pdfmetrics.registerFont(pdfmetrics.Font(name,base,'WinAnsiEncoding'))
    green=colors.HexColor('#173c35');pale=colors.HexColor('#eef2e7')
    styles=getSampleStyleSheet()
    for name,font,size,leading in [('Body','A-Body',10,14.5),('Title','A-Display',23,27),('Sub','A-Bold',11,15),('Small','A-Body',8.5,11.5),('Mono','A-Mono',8.5,11.5)]:
        styles.add(ParagraphStyle(name='A'+name,fontName=font,fontSize=size,leading=leading,textColor=green,spaceAfter=6 if name=='Small' else 8,spaceBefore=4 if name in ['Title','Sub'] else 0,keepWithNext=name in ['Title','Sub']))
    def p(text,style='Body'): return Paragraph(esc(text),styles['A'+style])
    def code(text): return Preformatted(text,styles['AMono'])
    def table(value):
        count=len(value['headers'])
        flow=Table([[p(c,'Small') for c in value['headers']]]+[[p(c,'Small') for c in row] for row in value['rows']],colWidths=[495/count]*count,repeatRows=1,hAlign='LEFT')
        flow.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),pale),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,-1),.3,colors.HexColor('#d6dfce')),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
        return flow
    story=[p('JAVA MARATHON / BLOCK 01 / UNIT 04','Small'),p(data['title'],'Title'),p(data['subtitle']),p(data['introduction']),p('Before you start','Sub')]+[p('- '+x) for x in data['prerequisites']]
    story+=[p('What you will be able to do','Sub')]+[p('- '+x) for x in data['outcomes']]
    story+=[p('How to use this pack','Sub'),p('Read one small step at a time. Predict before running code, attempt the independent task before consulting the reference, then test changed values. The website supplies the Java ZIP and an interactive packing model. Install a JDK before going offline. Use breaks; these steps are not fixed daily deadlines.')]
    for i,s in enumerate(data['steps'],1):
        story += [PageBreak(),p(f'Step {i}: {s["title"]}','Title'),p('In this step: '+s['goal'],'Sub')]
        story += [p(t) for t in s['paragraphs']]
        if s.get('code'):story.append(code(s['code']))
        if s.get('source'):story.append(code(read_java(s['source'])))
        if s.get('table'):story += [table(s['table']),Spacer(1,10)]
        if s.get('after'):
            if s['id']=='arithmetic-build':story += [PageBreak(),p('Change the requirement and check the boundaries','Title')]
            story += [p(t) for t in s['after']]
        if s.get('lab'):story += [p('Paper version of the packing model','Sub'),p('Draw 17 dots. Circle groups of 5. Count the full circles and the dots outside them. Repeat with 20, 3 and 0 dots. Compare your answers with the table above.')]
        if s.get('question'):
            q=s['question'];story.append(KeepTogether([p('Pause and check','Sub'),p(q['prompt'])]+[p(f'{chr(65+n)}. {a}') for n,a in enumerate(q['options'])]))
        story.append(KeepTogether(think_boxes_pdf(s,p)+[p('Keep this idea','Sub'),p(s['takeaway'])]))
        if s['id']=='arithmetic-build':
            story += [p('Your explanation','Sub'),p('Why do these operators answer the two questions?\n_____________________________________________________'),p('What changed when each bracelet needed 4 beads?\n_____________________________________________________')]
        if s['id']=='arithmetic-review':
            story += [p('Your two predicted outputs: __________ , __________'),p('Completion checklist','Sub')]+[p('[ ] '+c) for c in data['completionChecks']]
    story += [PageBreak(),p('Hints and reference answers','Title'),p('Attempt the exercises first. After using a reference, close it and solve a fresh variation.')]
    for s in data['steps']:
        if s.get('question'):
            q=s['question'];story.append(KeepTogether([p(s['shortTitle'],'Sub'),p(q['prompt']),p('Answer: '+q['options'][q['answer']]),p(q['feedback'][q['answer']])]))
    build=next(s for s in data['steps'] if s.get('reference'))
    story += [PageBreak(),p('Independent-task hints and reference','Title')]
    story += [p(f'Hint {n}: {h}') for n,h in enumerate(build['hints'],1)]
    story += [p('BraceletPlanner reference','Sub'),code(read_java(build['reference'])),p('Original output: 4, then 5. With 29 beads and 4 per bracelet: 7, then 1. The checker validates only the original inputs; use the lesson table to check the variations.'),p('Review answer','Sub'),p(data['review']['explanation']),p('Evidence for the teacher','Sub'),p(data['teacherNote']),p(data['next'])]
    def decorate(canvas,doc):
        w,h=A4;canvas.setStrokeColor(colors.HexColor('#d6dfce'));canvas.line(50,h-42,w-50,h-42);canvas.setFont('A-Body',8);canvas.setFillColor(green);canvas.drawString(50,h-32,'JAVA MARATHON / ARITHMETIC');canvas.drawString(50,30,'Unit 04 - Read. Predict. Build. Explain.');canvas.drawRightString(w-50,30,str(doc.page))
    SimpleDocTemplate(str(path),pagesize=A4,leftMargin=50,rightMargin=50,topMargin=58,bottomMargin=50,title=data['title'],author='Java Marathon').build(story,onFirstPage=decorate,onLaterPages=decorate)
