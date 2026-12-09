"""The same gradual introduction feeds HTML lessons and printable notes."""
import html
from missions import render_step as render_mission_step



from think import think_boxes, think_boxes_pdf

def render_foundation(data, render_code, read_java):
    esc=html.escape
    parts=[]
    navigation=''.join(f'<a href="#lesson/{s["id"]}" data-foundation-link="{s["id"]}"><span>{i}</span>{esc(s["shortTitle"])}</a>' for i,s in enumerate(data['steps'],1))
    for i,s in enumerate(data['steps']):
        content=''.join(f'<p>{esc(p)}</p>' for p in s['paragraphs'])
        if s.get('code'):content+=render_code(s['code'])
        if s.get('source'):content+=render_code(read_java(s['source']))
        if s.get('table'):
            table=s['table']
            content+='<div class="teaching-table-wrap"><table class="teaching-table"><thead><tr>'+''.join(f'<th scope="col">{esc(t)}</th>' for t in table['headers'])+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{esc(t)}</td>' for t in row)+'</tr>' for row in table['rows'])+'</tbody></table></div>'
        content+=''.join(f'<p>{esc(p)}</p>' for p in s.get('after',[]))
        if s.get('interactive'):
            content+='''<div class="score-lab"><span class="eyebrow">TRY THE UPDATE</span><h3>A correct answer earns one point</h3><div class="score-memory"><span>Variable name <strong>score</strong></span><span>Current value <output id="score-value">0</output></span></div><p id="score-explanation" aria-live="polite">The quiz starts with score = 0. Predict the next value, then award a point.</p><div class="button-row"><button type="button" class="button button-green" id="score-add">Correct answer: add 1 point</button><button type="button" class="button button-outline" id="score-reset">Restart at 0</button></div><p class="small-note">Each click models score = score + 1;. This is a teaching model; the full Java program runs on your computer. The model stops at 20 points.</p></div>'''
        if s.get('question'):
            q=s['question']
            content+=f'<form class="foundation-check" data-foundation-check="{s["id"]}"><fieldset><legend>Pause and check: {esc(q["prompt"])}</legend>'+''.join(f'<label class="answer-option"><input type="radio" name="foundation-{s["id"]}" value="{n}"><span>{esc(answer)}</span></label>' for n,answer in enumerate(q['options']))+f'</fieldset><button type="submit" class="button button-outline">Check this step</button><p id="foundation-feedback-{s["id"]}" class="feedback" aria-live="polite"></p></form>'
        content+=render_mission_step('lesson',s['id'])
        if s.get('reference'):
            content+='<a class="button button-green" href="downloads/java-practice.zip" download>Download the Java examples and starter</a><details class="foundation-reference"><summary>I have tried the task. Show the reference.</summary>'+render_code(read_java(s['reference']))+'<p>After reading this, close it and try the 10-point starting value from a blank main body. The expected outputs are 12 and 14.</p></details>'
        back=f'<a class="button button-outline" href="#lesson/{data["steps"][i-1]["id"]}">Previous step</a>' if i else '<a class="text-link" href="#setup">Need help running Java?</a>'
        next_link=f'<a class="button button-green" href="#lesson/{data["steps"][i+1]["id"]}">Next: {esc(data["steps"][i+1]["shortTitle"])}</a>' if i+1<len(data['steps']) else '<a class="button button-green" href="#lesson/understand">Continue: combine two values</a>'
        parts.append(f'<section class="foundation-step" data-foundation-step="{s["id"]}" id="{s["id"]}"><span class="step-label">SMALL STEP {i+1} OF {len(data["steps"])}</span><h2>{esc(s["title"])}</h2><p class="step-goal">In this step: {esc(s["goal"])}</p>{content}{think_boxes(s,esc)}<div class="takeaway"><strong>Keep this idea</strong><p>{esc(s["takeaway"])}</p></div><div class="foundation-buttons">{back}{next_link}</div></section>')
    value_table='<div class="teaching-table-wrap"><table class="teaching-table"><thead><tr><th>Skill being built</th><th>How you can tell you have it</th></tr></thead><tbody>'+''.join(f'<tr><td>{esc(v["skill"])}</td><td>{esc(v["evidence"])}</td></tr>' for v in data['value'])+'</tbody></table></div>'
    return f'<div class="foundation-intro"><span class="eyebrow">PART A / START FROM THE BEGINNING</span><h2>{esc(data["title"])}</h2><p>{esc(data["introduction"])}</p><p>{esc(data["studyAdvice"])}</p></div><nav class="foundation-nav" aria-label="Small lesson steps">{navigation}</nav>'+''.join(parts)+f'<details class="learning-value"><summary>What should this lesson help me do?</summary>{value_table}<p>{esc(data["teacherNote"])}</p></details>'


def pdf_foundation(data, p, styles, read_java):
    from reportlab.platypus import Preformatted, Table, TableStyle, Spacer, KeepTogether, PageBreak
    from reportlab.lib import colors
    story=[p('PART A / ONE VARIABLE, STEP BY STEP','Small')]
    for i,s in enumerate(data['steps'],1):
        # A clear page per small step keeps its explanations and check together.
        if i > 1: story.append(PageBreak())
        story += [p(f'Small step {i}: {s["title"]}','Heading'),p('In this step: '+s['goal'],'Sub')]
        story += [p(t) for t in s['paragraphs']]
        if s.get('code'):story.append(Preformatted(s['code'],styles['Code']))
        if s.get('source'):story.append(Preformatted(read_java(s['source']),styles['Code']))
        if s.get('table'):
            table=s['table'];count=len(table['headers']);widths=[495/count]*count
            if count==3:widths=[133,181,181]
            rows=[[p(t,'Small') for t in table['headers']]]+[[p(t,'Small') for t in row] for row in table['rows']]
            table_flow=Table(rows,colWidths=widths,repeatRows=1,hAlign='LEFT')
            table_flow.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#edf2e6')),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,-1),.3,colors.HexColor('#dce3d5')),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
            story += [table_flow,Spacer(1,12)]
        for n,t in enumerate(s.get('after',[])):
            if s['id']=='first-build' and n==1:
                story += [PageBreak(),p('Your first independent program','Heading')]
            story.append(p(t))
        if s.get('interactive'):story += [p('Paper version of the score model','Sub'),p('Start at 0. Award one point three times. For each update write: old value, calculation, new value. Then start at 8 and repeat. Expected sequences: 1, 2, 3 and 9, 10, 11.')]
        if s.get('question'):
            q=s['question']; group=[p('Pause and check','Sub'),p(q['prompt'])]+[p(f'{chr(65+j)}. {a}') for j,a in enumerate(q['options'])]
            story.append(KeepTogether(group))
        story.append(KeepTogether(think_boxes_pdf(s,p)+[p('Keep this idea','Sub'),p(s['takeaway'])]))
    story += [PageBreak(),p('What improvement should we look for?','Heading')]
    for v in data['value']:story += [p(v['skill'],'Sub'),p(v['evidence'])]
    story += [p(data['teacherNote']),p('Next: combine two values','Sub'),p('Continue only when you can explain the single-variable example and complete the small quiz task. The next part applies the same ideas to several named values.'),PageBreak()]
    return story


def pdf_foundation_answers(data,p,styles,read_java):
    from reportlab.platypus import Preformatted, KeepTogether
    story=[p('Reference answers for the small steps','Heading')]
    for i,s in enumerate(data['steps'],1):
        if s.get('question'):
            q=s['question'];story.append(KeepTogether([p(f'Step {i}: '+q['prompt'],'Sub'),p(q['options'][q['answer']]),p(q['feedback'][q['answer']])]))
        if s.get('reference'):story += [p('Independent quiz task','Sub'),Preformatted(read_java(s['reference']),styles['Code']),p('Starting at 3 produces 5 and 7. Starting at 10 produces 12 and 14. The update instructions work in both cases because they read the current score.')]
    return story
