"""Course navigation: the 120-day plan as a guided, one-task-at-a-time player, plus a printable Markdown file.

Every day is rendered as an article with a briefing, one stage per task or drill, and a finish stage.
web/plan.js shows one stage at a time, moves the real lesson step (or drill or build) into the stage,
and keeps later days and tasks locked until the earlier ones are finished.
"""
import glob
import json
from pathlib import Path
from html import escape as esc

ROOT = Path(__file__).resolve().parents[1]
KIND_LABEL = {'learn': 'LEARNING DAY', 'review': 'REVISION DAY', 'challenge': 'ALGORITHM DAY', 'finish': 'FINISH LINE'}
KIND_SHORT = {'learn': 'Learn', 'review': 'Revise', 'challenge': 'Algorithms', 'finish': 'Finish'}

# What each kind of day is for, in detail. Shown at the top of every day.
KIND_WHAT = {
    'learn': ('This is a learning day. You meet new ideas in small steps, in the order the course teaches them. '
              'Nothing today assumes anything you have not already done on an earlier day. '
              'Each step explains one idea, shows a working example, and ends with a "Pause and check" question. '
              'You only move to the next task after you have answered that question correctly, so a gap can never sneak through.'),
    'review': ('This is a revision day. There is no new material. Research on learning is very clear: '
               'trying to remember something, before you look at it again, is what makes it stay. Rereading feels productive but fades fast. '
               'Today you bring back the last five days from memory, find what has slipped, and repair it while it is still small.'),
    'challenge': ('This is an algorithm day. You use only what you have already learned, but on problems you have not seen. '
                  'Algorithms are step-by-step methods, and the skill here is thinking like the computer: tracing values exactly, '
                  'counting how much work a loop does, and spotting off-by-one mistakes. These problems get a little harder every week.'),
    'finish': ('This is the finish line for Block 1. It works like a real test: notes closed, a fresh start, no hints. '
               'It shows you, honestly, whether you are ready for Block 2. If something fails, that is useful information, not a disaster: '
               'go back to the listed step, practise it, and try again on another day.'),
}

# How to work through one task, by kind of day. Numbered, specific, plain.
KIND_HOW = {
    'learn': ['Read the goal of the task first, so you know what you are looking for.',
              'Read the explanation slowly. When you see code, predict what it prints before you look at the output.',
              'Type the examples yourself in IntelliJ and run them (from Unit 01 onwards). Typing, not copying, is what builds the skill.',
              'Answer the "Pause and check" question. If you get it wrong, read the feedback, reread the step, and try again.',
              'Press "Done, next task" only when you could explain the idea to a friend without looking.'],
    'review': ['Close your notes and the lessons before each task.',
               'Answer the recall question, or redo the task, from memory first. Write your answer down.',
               'Only then look at the step to check yourself.',
               'Anything you got wrong: reread that part now, then write one sentence in your notebook about what you mixed up.',
               'Come back to those notebook sentences at the start of tomorrow.'],
    'challenge': ['Read the problem twice. Write down the inputs, the output you expect, and any edge cases (0, 1, the largest value).',
                  'For a drill, write your answer on paper before opening it. No guessing aloud: write it.',
                  'For a count drill, also say what would happen if the loop limit doubled.',
                  'If you were wrong, find the exact line where your thinking and the computer split apart.',
                  'For a build, write your expected outputs before you code, then build in small pieces and run after each piece.'],
    'finish': ['Put everything away: notes, lessons, old code.',
               'Work each task from an empty file or a blank page.',
               'Compare with the answers only when you have finished all of them.',
               'Mark honestly. Anything you could not do goes on a list for extra practice.'],
}

# Days made only of the paper-and-pen "Before Java" lessons get their own, accurate briefing.
PAPER_WHAT = ('This is a learning day, and there is no computer work today. You will learn to think like a program on paper first: '
              'describe a task step by step, then follow your own steps exactly, writing down every value. '
              'Every Java lesson after this builds on that habit. Each task explains one idea, walks through a worked example, '
              'then gives you a short task with the answer right after it, so you can check yourself straight away.')
PAPER_HOW = ['Read the task from the top. Do not skim: every sentence carries one idea.',
             'Follow the worked example with your pen, writing the values yourself instead of only reading them.',
             'Do "Your turn" on paper, completely, before you open "Check it".',
             'Compare with the answer. If yours differs, find the first line where it differs and work out why.',
             'Read "Before you move on". Press "Done, next task" only when every sentence there is true for you.']

STUCK = ['Reread the step from the top. Most confusion comes from one sentence that was skimmed.',
         'Go back one step. The idea you need is usually in the step just before.',
         'Write the values of every variable after every line, in a small table. The computer does exactly this.',
         'Use the hints in the unit (they are numbered, so take one at a time), then try again before looking further.',
         'Still stuck after 20 minutes? Stop, write down exactly what you expected and what happened, and ask for help with that note.']


def step_info():
    """Goal and takeaway for every lesson step, keyed by step id, plus fallbacks for builds and Unit 03."""
    info = {}
    def walk(node):
        if isinstance(node, dict):
            if 'id' in node and ('goal' in node or 'takeaway' in node):
                info[node['id']] = {'goal': node.get('goal'), 'takeaway': node.get('takeaway')}
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)
    for path in sorted(glob.glob(str(ROOT / 'content/lessons/*.json'))):
        walk(json.loads(Path(path).read_text(encoding='utf-8')))
    variables = json.loads((ROOT / 'content/lessons/variables.json').read_text(encoding='utf-8'))
    for section in variables['sections']:
        info.setdefault(section['id'], {'goal': section['title'] + '.', 'takeaway': None})
    pilot = json.loads((ROOT / 'content/block1-pilot.json').read_text(encoding='utf-8'))
    for section in pilot['sections']:
        if section.get('goal'):
            info[section['id']] = {'goal': section['goal'], 'takeaway': section.get('takeaway')}
    builds = json.loads((ROOT / 'content/block1-builds.json').read_text(encoding='utf-8'))
    for build in builds['builds']:
        info[build['id']] = {'goal': f'Build a complete {build["title"].lower()} that uses {build["uses"]}.',
                             'takeaway': 'Every test in the table gives the expected output, the checker passes, and the work is committed.'}
    return info


def stage_list(day):
    """The tasks of a day, in order, then the drills. Each becomes one stage of the day player."""
    stages = [{'kind': 'build' if t.get('build') else 'task', 'text': t['text'], 'route': t['route'], 'extra': t.get('extra', False)} for t in day['tasks']]
    stages += [{'kind': 'drill', 'text': f'Drill {d}', 'route': f'drills/{d}', 'extra': False} for d in day['drills']]
    return stages


def stage_why(stage, day, info, drills_by_id):
    if stage['kind'] == 'drill':
        drill = drills_by_id[stage['route'].split('/')[1]]
        kinds = {'predict': 'predict exactly what a piece of code prints', 'count': 'count how many times a piece of code does its work',
                 'bug': 'find the mistake that makes a piece of code wrong'}
        return (f'This drill trains you to {kinds.get(drill["kind"], "read code exactly")}. Reading code exactly is the skill every later topic depends on.',
                'Your written answer matches, or you have found the exact line where your thinking went wrong.')
    sid = stage['route'].split('/')[1]
    found = info.get(sid, {})
    if stage['extra']:
        return ('A short mission that makes you do today\'s idea yourself, in your own file, instead of only reading about it.',
                'Your program runs and prints what the mission asks for.')
    if day['kind'] == 'review':
        return ('Bring this back from memory before you look. Remembering is what makes it stay.',
                'You answered from memory first, then checked, and repaired anything you got wrong.')
    goal = found.get('goal') or 'Work through this part carefully, predicting before you run anything.'
    return (goal, found.get('takeaway') or 'You can explain what you did, and why, without looking.')


def render_stage(n, total, stage, day, info, drills_by_id):
    why, done_when = stage_why(stage, day, info, drills_by_id)
    label = {'drill': 'DRILL', 'build': 'BUILD', 'task': 'TASK'}[stage['kind']]
    if stage['kind'] == 'drill':
        how = 'Write your answer on paper first. Then open the answer and compare.'
    elif stage['kind'] == 'build':
        how = 'Write your expected outputs before you write code. Build a little, run, then build a little more.'
    elif stage['route'].startswith('setup/thinking-'):
        how = 'Keep a pen and paper beside you. Follow the worked example, then do "Your turn" before you open the answer.'
    else:
        how = 'Work through the part below. If it has a "Pause and check" question, you must answer it correctly before you can go on.'
    view = stage['route'].split('/')[0]
    return (f'<section class="plan-stage" data-plan-stage="{n}" data-plan-route="{esc(stage["route"])}" hidden>'
            f'<span class="download-type">{label} {n} OF {total}</span>'
            f'<h2>{esc(stage["text"])}</h2>'
            f'<div class="plan-why"><p><strong>Why this task:</strong> {esc(why)}</p>'
            f'<p><strong>How:</strong> {esc(how)}</p></div>'
            f'<div class="plan-slot" data-plan-slot></div>'
            f'<p class="plan-move-on"><strong>You can move on when:</strong> {esc(done_when)}</p>'
            f'<p class="plan-gate-note" data-plan-gate-note hidden>Answer the "Pause and check" question above correctly to unlock the next task.</p>'
            f'<div class="plan-stage-buttons"><button type="button" class="button button-outline" data-plan-back>Back</button>'
            f'<button type="button" class="button button-green" data-plan-next>Done, next task</button></div>'
            f'<p class="small-note">Prefer the full page? <a href="#{esc(stage["route"])}" data-plan-open-page data-plan-view="{esc(view)}">Open this on its own page</a>.</p>'
            '</section>')


TESTS_PATH = ROOT / 'content/day-tests.json'
DAY_TESTS = json.loads(TESTS_PATH.read_text(encoding='utf-8'))['days'] if TESTS_PATH.exists() else {}


def code_html(text):
    return f'<pre class="plan-q-code"><code>{esc(text)}</code></pre>'


def render_test(day, test, count, nxt):
    """The end-of-day written test. Every answer must be right to unlock the next day."""
    n = day['day']
    qs = ''
    for i, q in enumerate(test, 1):
        rows = q.get('rows', 4 if q.get('match') in ('lines', 'code') else 2)
        qs += (f'<div class="plan-q" data-plan-q="{i - 1}"><p class="plan-q-prompt"><strong>Question {i}.</strong> {esc(q["prompt"])}</p>'
               + (code_html(q['code']) if q.get('code') else '')
               + f'<label>Your answer<textarea rows="{rows}" spellcheck="false" autocomplete="off" data-plan-answer></textarea></label>'
               f'<p class="plan-q-mark" data-plan-q-mark aria-live="polite"></p>'
               f'<div class="plan-q-model" data-plan-q-model hidden><strong>A model answer:</strong> {esc(q.get("model", q["accept"][0]))}</div></div>')
    covers = ''.join(f'<li>{esc(w)}</li>' for w in day['doneWhen'])
    return (f'<section class="plan-stage plan-finish plan-test" data-plan-stage="{count + 1}" hidden>'
            f'<span class="download-type">FINISH DAY {n} · WRITTEN TEST</span><h2>Day {n} test</h2>'
            '<p>Write your answers without looking back. You can write them your own way: extra spaces, line breaks and capital letters '
            'do not matter unless a question says so. For output, write each printed line on its own line, or separate them with commas.</p>'
            f'<p><strong>To unlock {esc(nxt)}, every answer must be correct.</strong> If any answer is wrong, you go back to the start of '
            f'Day {n} and read the whole day again, then take the test again.</p>'
            f'<details class="plan-covers"><summary>What this test checks</summary><ul>{covers}</ul></details>'
            f'<form class="plan-test-form" data-plan-test="{n}" novalidate>{qs}'
            f'<div class="plan-stage-buttons"><button type="button" class="button button-outline" data-plan-back>Back</button>'
            f'<button type="submit" class="button button-green" data-plan-finish="{n}">Mark my answers</button></div></form>'
            f'<p class="feedback" data-plan-finish-note aria-live="polite"></p>'
            f'<div class="plan-stage-buttons" data-plan-retry hidden><button type="button" class="button button-green" data-plan-restart="{n}">Read Day {n} again from the start</button></div>'
            f'<div class="plan-stage-buttons" data-plan-onward hidden><a class="button button-green" href="{"#plan/day-" + str(day["next"]) if day["next"] else "#plan"}" data-plan-go-next>Go to {esc(nxt)}</a></div>'
            '</section>')


def render_day(day, info, drills_by_id, total_days):
    stages = stage_list(day)
    count = len(stages)
    per_task = max(5, round(day['minutes'] / max(count, 1) / 5) * 5)
    goals = []
    for stage in stages:
        if stage['kind'] == 'drill' or stage['extra'] or day['kind'] != 'learn':
            continue
        goal = info.get(stage['route'].split('/')[1], {}).get('goal')
        if goal and goal not in goals:
            goals.append(goal)
    route_list = ''.join(f'<li><span>{esc(s["text"])}</span> <span class="small-note">· about {per_task} min</span></li>' for s in stages)
    before = ('Nothing. This is where everything starts.' if day['day'] == 1 else
              f'Day {day["day"] - 1} must be finished. That day prepared what today needs.')
    kit = ('A notebook and a pen. No software is needed yet.' if day['day'] <= 2 else
           'A notebook and a pen, and IntelliJ with JDK 21 open, so you can type and run every example.')
    paper = day['kind'] == 'learn' and all(s['route'].startswith('setup/thinking-') for s in stages)
    what = PAPER_WHAT if paper else KIND_WHAT[day['kind']]
    how_list = PAPER_HOW if paper else KIND_HOW[day['kind']]
    briefing = (f'<section class="plan-stage plan-briefing" data-plan-stage="0" hidden>'
                f'<span class="download-type">{KIND_LABEL[day["kind"]]} · ABOUT {day["minutes"]} MINUTES</span>'
                f'<h2>Before you start</h2>'
                f'<p>{esc(what)}</p>'
                f'<h3>Today\'s goal</h3><p>{esc(day["focus"])}</p>'
                + (f'<h3>By the end of today you will be able to</h3><ul>{"".join(f"<li>{esc(g)}</li>" for g in goals)}</ul>' if goals else '')
                + f'<h3>What you need</h3><ul><li><strong>Finished first:</strong> {esc(before)}</li><li><strong>On your desk:</strong> {esc(kit)}</li>'
                f'<li><strong>Time:</strong> about {day["minutes"]} minutes. Take a short break halfway if you need one.</li></ul>'
                f'<h3>Today, one task at a time ({count} task{"s" if count != 1 else ""})</h3><ol class="plan-route">{route_list}</ol>'
                f'<h3>How to work through each task</h3><ol>{"".join(f"<li>{esc(h)}</li>" for h in how_list)}</ol>'
                f'<details class="plan-stuck"><summary>If you get stuck</summary><ol>{"".join(f"<li>{esc(s)}</li>" for s in STUCK)}</ol></details>'
                f'<div class="plan-stage-buttons"><button type="button" class="button button-green" data-plan-next>Start task 1</button></div></section>')
    body = ''.join(render_stage(n, count, s, day, info, drills_by_id) for n, s in enumerate(stages, 1))
    checks = ''.join(f'<label class="check-label"><input type="checkbox" data-plan-donewhen><span>{esc(w)}</span></label>' for w in day['doneWhen'])
    nxt = f'Day {day["next"]}' if day['next'] else 'Block 2'
    test = DAY_TESTS.get(str(day['day']))
    finish = render_test(day, test, count, nxt) if test else (f'<section class="plan-stage plan-finish" data-plan-stage="{count + 1}" hidden>'
              f'<span class="download-type">FINISH DAY {day["day"]}</span><h2>Check yourself before you finish</h2>'
              '<p>Tick each sentence only if it is true right now, without looking anything up. If one is not true yet, go back to that task: '
              'finishing a day honestly is what makes the next day possible.</p>'
              f'<div class="plan-donewhen">{checks}</div>'
              f'<div class="plan-stage-buttons"><button type="button" class="button button-outline" data-plan-back>Back</button>'
              f'<button type="button" class="button button-green" data-plan-finish="{day["day"]}" disabled>Finish Day {day["day"]} and unlock {nxt}</button></div>'
              f'<p class="feedback" data-plan-finish-note aria-live="polite"></p></section>')
    dots = ''.join(f'<li data-plan-dot="{n}"><span class="visually-hidden">Stage {n}</span></li>' for n in range(count + 2))
    return (f'<article class="plan-day plan-{day["kind"]}" id="day-{day["day"]}" data-plan-day="{day["day"]}" data-plan-stages="{count + 2}" hidden>'
            f'<div class="plan-day-top"><a class="button button-outline" href="#plan">All days</a>'
            f'<span class="plan-day-count">Day {day["day"]} of {total_days} · Week {day["week"]}</span></div>'
            f'<h1>{esc(day["title"])}</h1>'
            f'<ol class="plan-dots" aria-label="Your progress through today">{dots}</ol>'
            + briefing + body + finish + '</article>')


def render_plan(plan, drills):
    drills_by_id = {d['id']: d for d in drills['drills']}
    info = step_info()
    total = len(plan['days'])
    weeks = {}
    for day in plan['days']:
        weeks.setdefault(day['week'], []).append(day)
    rows = []
    for week, days in weeks.items():
        first, last = days[0]['day'], days[-1]['day']
        units = sorted({u for d in days for u in d['units'] if u != '00'})
        label = f'Week {week}: days {first}-{last}' if week <= 17 else f'Finish: day {first}'
        covers = (' · Units ' + ', '.join(units)) if units else ''
        items = ''.join(f'<li><a class="plan-row plan-row-{d["kind"]}" href="#plan/day-{d["day"]}" data-plan-row="{d["day"]}">'
                        f'<span class="plan-row-status" data-plan-row-status aria-hidden="true"></span>'
                        f'<span class="plan-row-day">Day {d["day"]}</span><span class="plan-row-kind">{KIND_SHORT[d["kind"]]}</span>'
                        f'<span class="plan-row-title">{esc(d["title"].split(": ", 1)[-1])}</span>'
                        f'<span class="plan-row-state" data-plan-row-state></span></a></li>' for d in days)
        rows.append(f'<details class="plan-week" data-plan-week="{week}"><summary><strong>{label}</strong>{esc(covers)} '
                    f'<span class="plan-week-status" data-plan-week-status="{week}"></span></summary><ol class="plan-rows">{items}</ol></details>')
    overview = ('<div id="plan-overview">'
                '<span class="eyebrow">BLOCK 01 / COURSE NAVIGATION</span>'
                '<h1 id="plan-title">One day at a time.<br><em>Always know what is next.</em></h1>'
                '<p class="lead">Block 1 is 120 days of about an hour each. Open today\'s day and it walks you through everything, one task at a time.</p>'
                '<div id="plan-today" class="plain-card plan-today"></div>'
                '<div class="callout"><strong>How it works</strong><ol>'
                '<li><strong>Open your day.</strong> It starts with a short briefing: what today is for, what you will be able to do by the end, and what you need on your desk.</li>'
                '<li><strong>Do one task at a time.</strong> The lesson part, drill or build appears right inside the day. When a task has a "Pause and check" question, you answer it correctly before the next task unlocks.</li>'
                '<li><strong>Finish the day with a short written test.</strong> Write your answers in your own words or code. Every answer must be correct to unlock the next day. If any answer is wrong, you go back to the start of that day, read it all again, and retake the test.</li>'
                '<li><strong>Everything later stays locked</strong> until you reach it, so you never have to wonder what to study next, and you never meet an idea that needs something you have not learned yet.</li></ol>'
                '<p><strong>The rhythm of every week:</strong> days 1-5 learn new material, day 6 is revision of those five days, day 7 is algorithm practice using everything so far. '
                'Falling behind is fine: always continue from your next open day. Do not skip a revision day to catch up; it is what makes learning stay.</p></div>'
                '<h2>All 120 days</h2><p class="small-note"><span aria-hidden="true">✓</span> finished · <span aria-hidden="true">▶</span> your next day · <span aria-hidden="true">🔒</span> locked until the day before it is finished</p>'
                + ''.join(rows) +
                '<div class="plain-card plan-review-mode"><h2>Review mode</h2><p>Teachers, parents and reviewers can open every day and every lesson at once. '
                'Learners: leave this off. Working in order is the whole point.</p>'
                '<label class="check-label"><input type="checkbox" id="plan-open-all"><span>Open everything (review mode)</span></label></div>'
                '<p><a class="button button-outline" href="downloads/block-1-120-day-plan.md" download>Download the plan to print</a></p></div>')
    player = '<div id="plan-player" hidden>' + ''.join(render_day(d, info, drills_by_id, total) for d in plan['days']) + '</div>'
    locked = ('<div id="plan-locked" class="plain-card plan-locked" hidden><span class="download-type">LOCKED FOR NOW</span>'
              '<h2 data-plan-locked-title>This day is locked</h2><p data-plan-locked-text></p>'
              '<a class="button button-green" data-plan-locked-link href="#plan">Go to your next day</a></div>')
    return ('<section data-view="plan" class="view narrow-view" aria-labelledby="plan-title">' + overview + locked + player + '</section>'
            '<section data-view="locked" class="view narrow-view" aria-labelledby="locked-title"><span class="eyebrow">COURSE NAVIGATION</span>'
            '<h1 id="locked-title">Not yet.<br><em>This part is still locked.</em></h1>'
            '<p class="lead" id="locked-text"></p>'
            '<div class="plain-card"><p>The course opens one day at a time, so every new idea only uses things you have already learned. '
            'Keep going from your next day and this will open on its own.</p>'
            '<a class="button button-green" id="locked-link" href="#plan">Continue where you are</a> '
            '<a class="button button-outline" href="#plan">See all days</a></div></section>')


def plan_markdown(plan, drills):
    drills_by_id = {d['id']: d for d in drills['drills']}
    lines = ['# Java Marathon Block 1: your 120-day plan', '', plan['rhythm'], '',
             'Each day ends with a short written test in the course website. Every answer must be correct to unlock the next day. Always continue from the first day you have not passed.', '']
    for day in plan['days']:
        if day['day'] % 7 == 1:
            lines += [f'## Week {day["week"]}', '']
        lines += [f'### [ ] {day["title"]} ({KIND_LABEL[day["kind"]].lower()}, about {day["minutes"]} minutes)', '',
                  f'Focus: {day["focus"]}', '', 'Tasks:', ''] + [f'{n}. {t["text"]}' for n, t in enumerate(day['tasks'], 1)] + ['']
        if day['drills']:
            lines += ['Drills: ' + ', '.join(f'{d} ({drills_by_id[d]["kind"]})' for d in day['drills']), '']
        lines += ['Done when:', ''] + [f'- {w}' for w in day['doneWhen']] + ['']
    return '\n'.join(lines)
