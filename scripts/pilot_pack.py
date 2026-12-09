"""One source for the readiness entry point, printable pilot guide and protocol."""
from html import escape
from pathlib import Path
from reportlab.platypus import SimpleDocTemplate, Paragraph, Preformatted, PageBreak, Table, TableStyle, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

def protocol_markdown(data,course):
    out=['# '+data['title'],'',data['status'],'','Basis: '+data['basis'],'']
    for section in data['sections']:
        out += ['## '+section['title'],'',*sum(([p,''] for p in section['paragraphs']),[])]
        if section.get('code'):out += ['```text',section['code'],'```','']
        if section.get('table'):
            t=section['table'];out+=['| '+' | '.join(t['headers'])+' |','| '+' | '.join(['---']*len(t['headers']))+' |']
            out += ['| '+' | '.join(r)+' |' for r in t['rows']]+['']
        if section['id']=='pilot-hours':
            out += ['| Original category | Hours |','|---|---:|']+[f"| {data['categoryLabels'][k]} | {v} |" for k,v in data['originalHours'].items()]+['','The website shows these same specification categories.','']
        out += ['Observation fields:','']+['- '+f+': ____________________' for f in section['fields']]+['']
    return '\n'.join(out)

def inline(text):
    """Escape, then allow **bold** and `code`, the only markup lesson text uses."""
    import re
    text = escape(text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    return re.sub(r'`(.+?)`', r'<code>\1</code>', text)

def table_html(t):
    return ('<div class="table-scroll"><table><thead><tr>'+''.join('<th>'+escape(h)+'</th>' for h in t['headers'])+'</tr></thead><tbody>'
            +''.join('<tr>'+''.join('<td>'+escape(c)+'</td>' for c in r)+'</tr>' for r in t['rows'])+'</tbody></table></div>')

def lesson_html(section):
    """The plain-language learner lesson (see WRITING_STYLE.md), built from the section's lesson blocks."""
    out=[]
    for b in section['lesson']:
        kind=b['type']
        if kind=='h':out.append('<h4>'+inline(b['text'])+'</h4>')
        elif kind=='p':out.append('<p>'+inline(b['text'])+'</p>')
        elif kind in ('ul','ol'):out.append(f'<{kind}>'+''.join('<li>'+inline(i)+'</li>' for i in b['items'])+f'</{kind}>')
        elif kind=='code':out.append('<pre><code>'+escape(section['code'])+'</code></pre>')
        elif kind=='table':out.append(table_html(section['table']))
        elif kind=='key':out.append('<p class="think-box think-key"><strong>Key idea:</strong> '+inline(b['text'])+'</p>')
        elif kind=='mistake':out.append('<p class="think-box think-mistake"><strong>'+escape(b['title'])+':</strong> '+inline(b['text'])+'</p>')
        elif kind=='answer':out.append('<details class="think-answer"><summary>'+escape(b['summary'])+'</summary><ul>'+''.join('<li>'+inline(i)+'</li>' for i in b['items'])+'</ul></details>')
        elif kind=='check':out.append('<ul class="think-check">'+''.join('<li>'+inline(i)+'</li>' for i in b['items'])+'</ul>')
        else:raise ValueError('Unknown lesson block: '+kind)
    return out

def readiness_html(data):
    out=['<div id="thinking-first" class="callout"><h2>Start with thinking before Java</h2><p>Before installing tools, plan and hand-trace these English tasks. No Java syntax is needed. Attempt the fresh work before comparing a key.</p></div>']
    for section in data['sections'][1:4]:
        if section.get('lesson'):
            out += [f'<section id="{section["id"]}" class="plain-card think-lesson"><h3>{escape(section["title"])}</h3>', *lesson_html(section), '</section>']
            continue
        out += [f'<section id="{section["id"]}" class="plain-card"><h3>{escape(section["title"])}</h3>']
        out += ['<p>'+escape(p)+'</p>' for p in section['paragraphs']]
        out += ['<pre><code>'+escape(section['code'])+'</code></pre>']
        if section.get('table'):
            t=section['table'];out += ['<div class="table-scroll"><table><thead><tr>'+''.join('<th>'+escape(h)+'</th>' for h in t['headers'])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+escape(c)+'</td>' for c in r)+'</tr>' for r in t['rows'])+'</tbody></table></div>']
        out += ['</section>']
    out += ['<details id="thinking-comparison"><summary>I attempted the fresh tasks. Compare the preparation keys.</summary><p>'+escape(data['sections'][-1]['paragraphs'][-1])+'</p></details><p>Preserve your plan and trace. If you used a key or help, close it and solve changed inputs before judging independence. Then continue to tool setup below.</p>']
    return ''.join(out)

def pilot_card(data):
    return '<article id="block1-pilot-guide" class="plain-card"><h2>Block 1 readiness and beginner pilot</h2><p>'+escape(data['status'])+'. Prepare thinking-first tasks, observe the first ten units, then extend through the full gate. Record actual learner/teacher time, barriers and fresh delayed evidence.</p><p><a href="#setup/thinking-first">Open thinking preparation</a> · <a href="#block1-gate">Open the full gate</a></p><p><a class="button button-outline" href="downloads/'+escape(data['pdf'])+'" download>Download readiness and pilot guide</a></p><p><a href="downloads/block-1-concept-ledger.md" download>Concept and evidence ledger</a> · <a href="downloads/block-1-pilot-protocol.md" download>Pilot protocol</a> · <a href="downloads/block-1-pilot-tools.zip" download>Time and observation templates</a> · <a href="downloads/block-1-first-round.md" download>First beginner round</a></p><p>Freeze the actual course pack before observing a round. Retained results need a dated earlier independent attempt and a fresh delayed artifact; scheduled outcomes remain pending.</p></article>'

def first_round_markdown(course):
    lines=['# Block 1 first beginner round','',
           'Prepared for collection. No learners enrolled or observations collected.',
           'This run sheet follows the delivered pilot protocol; it adds no numbered unit or mastery claim.','',
           '## Prepare the round','',
           'Choose an observer and representative beginners, ideally five to ten if available. Use learner IDs and record programming, typing, file and device familiarity. Agree an observation date and keep an unsuccessful start or withdrawal visible.',
           'Download the current offline ZIP and pilot tools ZIP. Keep the original offline ZIP beside your local manifest and cohort. Extract the entire course pack before opening index.html; install a supported JDK while connected. Keep all original attempts outside the published course folder.',
           'The displayed course edition is a planning label. Freeze the actual pack contents with the supplied fingerprint tool. From the extracted pilot tools folder, using Python 3:', '',
           '```text',
           'python scripts/freeze_block1_pilot.py --pack PATH_TO_OFFLINE_ZIP --manifest-out round-01-manifest.json --cohort-out round-01-cohort.json --pilot-id block1-round-01',
           'python scripts/freeze_block1_pilot.py --pack PATH_TO_OFFLINE_ZIP --check round-01-manifest.json',
           '```','',
           'Replace PATH_TO_OFFLINE_ZIP with the saved file path; quote paths containing spaces. The tool starts an empty cohort with a fingerprint revision and the first-ten-unit scope. It does not enrol learners or create results. Use new output names; existing files and input files are preserved.',
           'The fingerprint checks every file inside the ZIP, regardless of its outer filename or ZIP timestamp/order. It does not verify files edited after extraction: use a fresh extraction of the verified pack for each round. If content changes, preserve the old pack/manifest/cohort and freeze a new round before reassessing. Keep each round in a separate cohort file.','',
           '## Observe the taught route','',
           'Open index.html, then follow the routes below in order. Begin at #setup/thinking-first before installation. Observe predictions before runs or keys; let the learner attempt the guided and fresh work. Use the existing lesson hints as needed and log exactly what help was given.','',
           '| Unit | Delivered lesson | Route |','|---|---|---|']
    lines += [f"| {u['number']} | {u['title']} | #{u['route']} |" for u in course['units'][:10]]
    lines += ['',
              'At Unit 10 preserve KitTrace predictions, the PracticePlanner source and runs, the original AccessDecision failure/repair, and a separate CheckpointRecord.md for each attempt. Record writing, tracing and debugging separately; inspect a fresh change and explanation. Unit 10 is an interim checkpoint. Loops, methods, Git and the Unit 23 full gate follow in the next observed slice after barriers are addressed.','',
              '## Record an actual session','',
              'Copy learnerTemplate into learners only when a real learner starts. Keep its initial scopeUnits 1-10 and includesPrelude=true. Copy sessionTemplate for each measured interval and observationTemplate for each actual or scheduled observation. The template objects themselves are ignored by the analyser.',
              'Fill start/end timestamps with offsets, learner active/break/waiting minutes, and separate teacher minutes. Unit 0 denotes thinking preparation. Split mixed activities into separate intervals; allocate group teacher time once. Keep original artifacts and record the unit/step, first wrong state, help, and measurement source in notes. Teacher-only review uses learnerPresent=false and zero learner minutes.',
              'Completion records describe the attempted scope, not competency. Preserve supported work and withdrawals. Do not fill missing time with guessed values or turn absence into a zero-hour completion.','',
              '## Revisit without copying the first answer','',
              'Keep the earlier independent observation with its skill dimension, date, assessor and artifact. Schedule fresh +1/+7/+30-day work from that original independent completion; a scheduled future observation remains pending. Record the real date even if the review is late.',
              'For level=retained, add baselineDimension, baselineDate and baselineArtifact referring to that earlier independent entry in this learner record, plus positive targetDelayDays (normally 1, 7 or 30). Use a different fresh artifact, an assessor and no substantial answer help. Retained skill entries reference the same skill. A general retention entry identifies the earlier skill being revisited. Immediate success or elapsed days alone do not establish retention. The analyser checks the linked date and declared delay; the assessor inspects the actual work.','',
              '## Review barriers and time','',
              '```text',
              'python scripts/analyze_block1_pilot.py --input round-01-cohort.json --json-out round-01-summary.json --report-out round-01-summary.md',
              '```','',
              'Use --as-of YYYY-MM-DD for a reproducible report cutoff; otherwise the tool uses today. Recorded sessions must have ended by the cutoff, and future outcomes stay pending. Older ordinary independent observations remain usable; existing retained labels need the baseline fields before analysis.',
              'Read every supported/failed/pending attempt as well as the totals. The report preserves assessor, artifact, fresh-task, answer-help, permitted-documentation and delayed-baseline fields. These are declared evidence references, not verified files or an automated pass.',
              'Locate repeated barriers before changing explanations, hints or task size. Keep the old attempt and revision, make the smallest justified correction in the shared source, and use an unseen equivalent task on the corrected round. Do not add drills without a reason.',
              'Report learner and teacher demand separately. First-ten-unit results cannot be extrapolated to the 120-hour block. Extend through Units 11-23 only after reviewing the first slice; full gate, actual IDE/hosted Git, delayed transfer and programme-hour decisions remain required before Block 1 closure.',
              'Collected cohorts, summaries and original artifacts remain local and are excluded from the published pilot-tools ZIP.','']
    return '\n'.join(lines)

def make_pilot_pdf(path,data,course):
    for name,file in [('PilotBody','segoeui.ttf'),('PilotBold','segoeuib.ttf'),('PilotMono','consola.ttf')]:
        pdfmetrics.registerFont(TTFont(name,str(Path('C:/Windows/Fonts')/file)))
    styles=getSampleStyleSheet();green=colors.HexColor('#173c35')
    styles.add(ParagraphStyle(name='PilotBody',fontName='PilotBody',fontSize=10.5,leading=15,spaceAfter=9,textColor=green))
    styles.add(ParagraphStyle(name='PilotTitle',fontName='PilotBold',fontSize=20,leading=25,spaceAfter=12,textColor=green))
    styles.add(ParagraphStyle(name='PilotMono',fontName='PilotMono',fontSize=9,leading=12,spaceAfter=10,textColor=green))
    styles.add(ParagraphStyle(name='PilotCell',fontName='PilotBody',fontSize=9,leading=12,textColor=green))
    def p(text,style='PilotBody'):return Paragraph(escape(str(text)),styles[style])
    def table(headers,rows):
        widths=([156,64,64,111,100] if len(headers)==5 else [360,135])
        t=Table([[p(c,'PilotCell') for c in headers]]+[[p(c,'PilotCell') for c in row] for row in rows],colWidths=widths,repeatRows=1,hAlign='LEFT')
        t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#eaf0e2')),('VALIGN',(0,0),(-1,-1),'TOP'),('BOTTOMPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),7),('LINEBELOW',(0,0),(-1,-1),.3,colors.HexColor('#ccd6cc'))]))
        return t
    story=[]
    for n,section in enumerate(data['sections']):
        if n:story.append(PageBreak())
        story += [p(section['title'],'PilotTitle')]+[p(text) for text in section['paragraphs']]
        if section.get('code'):story.append(Preformatted(section['code'],styles['PilotMono']))
        if section.get('table'):story.append(table(section['table']['headers'],section['table']['rows']))
        if section['id']=='pilot-hours':
            story.append(table(['Original category','Hours'],[[data['categoryLabels'][k],str(v)] for k,v in data['originalHours'].items()]))
        record=[p('Record your evidence:')]
        for field in section['fields']:record += [p(field+':'),p('________________________________________________________________')]
        story.append(KeepTogether(record))
    def decorate(canvas,doc):
        w,h=A4;canvas.setFont('PilotBody',8);canvas.setFillColor(green);canvas.drawString(50,h-30,'JAVA MARATHON / BLOCK 1 READINESS AND PILOT');canvas.drawString(50,30,'Protocol ready. Actual learner evidence pending.');canvas.drawRightString(w-50,30,str(doc.page))
    SimpleDocTemplate(str(path),pagesize=A4,leftMargin=50,rightMargin=50,topMargin=58,bottomMargin=50,title=data['title'],author='Java Marathon').build(story,onFirstPage=decorate,onLaterPages=decorate)
