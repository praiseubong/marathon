"""Plain-language extras for any lesson step (see WRITING_STYLE.md).

Optional step fields:
  keyIdea  - the one idea to hold on to
  mistake  - the mistake beginners really make, and how to avoid it
  yourTurn - {"tasks": [...], "answer": [...]}: a short exercise with fresh values,
             and the full worked answer, shown closed right after it
Text may use **bold** and `code`.
"""
import re
from html import escape


def inline(text):
    text = escape(text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    return re.sub(r'`(.+?)`', r'<code>\1</code>', text)


def plain(text):
    return text.replace('**', '').replace('`', '')


def think_boxes(step, esc=None):
    out = ''
    if step.get('keyIdea'):
        out += f'<p class="think-box think-key"><strong>Key idea:</strong> {inline(step["keyIdea"])}</p>'
    if step.get('mistake'):
        out += f'<p class="think-box think-mistake"><strong>Common mistake:</strong> {inline(step["mistake"])}</p>'
    turn = step.get('yourTurn')
    if turn:
        tasks = ''.join(f'<li>{inline(t)}</li>' for t in turn['tasks'])
        answer = ''.join(f'<li>{inline(a)}</li>' for a in turn['answer'])
        out += ('<div class="think-turn"><h3>Your turn</h3><p>Write your answer on paper first. Then open the answer and compare.</p>'
                f'<ol>{tasks}</ol><details class="think-answer"><summary>I have written my answer. Check it.</summary><ul>{answer}</ul></details></div>')
    return out


def think_boxes_pdf(step, p):
    out = []
    if step.get('keyIdea'):
        out += [p('Key idea', 'Sub'), p(plain(step['keyIdea']))]
    if step.get('mistake'):
        out += [p('Common mistake', 'Sub'), p(plain(step['mistake']))]
    turn = step.get('yourTurn')
    if turn:
        from reportlab.platypus import KeepTogether
        out.append(KeepTogether([p('Your turn', 'Sub')] + [p(f'{n}. {plain(t)}') for n, t in enumerate(turn['tasks'], 1)]
                                + [p('Check your answer', 'Sub')] + [p('- ' + plain(a)) for a in turn['answer']]))
    return out
