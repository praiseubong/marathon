"""Build the Block 1 day-by-day plan from the lesson data.

Rhythm: every week has 5 learning days, then a revision day and an algorithm day.
17 such weeks are 119 days; day 120 is the finish line. Learning days are about one
hour each (Block 1 is 120 study hours). Run:  py -3.14 scripts/calendar_plan.py
Change DAYS_PER_WEEK_LEARNING / TOTAL_DAYS to re-pace the plan; everything else follows.
"""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'content/block1-calendar.json'
TOTAL_DAYS = 120
WEEK = 7
LEARN_PER_WEEK = 5
MINUTES_PER_LEARNING_DAY = 60


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding='utf-8'))


def words(*texts):
    return len(re.findall(r"\w+", ' '.join(t for t in texts if t)))


def step_weight(step):
    weight = words(*step.get('paragraphs', []), *step.get('after', []))
    if step.get('code') or step.get('source'):
        weight += 150
    if step.get('lab') or step.get('interactive'):
        weight += 200
    if step.get('reference') or step.get('referenceCommands') or step.get('hints'):
        weight += 500           # an independent build task takes real time
    if step.get('commands'):
        weight += 100
    return max(weight, 120)


def collect_steps():
    """Every learnable step in course order: (unit number, unit title, route, step id, title, goal, takeaway, weight, is_build)."""
    course = load('content/course.json')
    pilot = load('content/block1-pilot.json')
    steps = []
    # The thinking-first prelude comes before Unit 01.
    for section in pilot['sections'][1:4]:
        steps.append({'unit': '00', 'unitTitle': 'Thinking before Java', 'route': f'setup/{section["id"]}', 'title': section['title'],
                      'goal': section.get('goal') or section['paragraphs'][0].split('. ')[0] + '.',
                      'takeaway': section.get('takeaway', ''), 'weight': step_weight(section) + 200, 'build': False})
    files = {'lesson': None}
    for unit in course['units']:
        route = unit['route']
        if route == 'lesson':
            foundation = load('content/lessons/variables-foundation.json')
            variables = load('content/lessons/variables.json')
            raw = [(s, s.get('goal', ''), s.get('takeaway', '')) for s in foundation['steps']]
            raw += [(s, s['paragraphs'][0].split('. ')[0] + '.', '') for s in variables['sections']]
        else:
            data = load(f'content/lessons/{unit["id"]}.json')
            raw = [(s, s.get('goal', ''), s.get('takeaway', '')) for s in data['steps']]
        for step, goal, takeaway in raw:
            steps.append({'unit': unit['number'], 'unitTitle': unit['title'], 'route': f'{route}/{step["id"]}', 'title': step['title'],
                          'goal': goal, 'takeaway': takeaway, 'weight': step_weight(step),
                          'build': bool(step.get('reference') or step.get('referenceCommands') or step.get('hints') or step['id'] in ('independent',))})
    return steps


def pack(steps, days):
    """Split steps into exactly `days` consecutive groups of similar total weight, never splitting a step."""
    total = sum(s['weight'] for s in steps)
    low, high = 1, total
    best = None
    while low <= high:                      # smallest day capacity that fits into `days` days
        cap = (low + high) // 2
        groups, current, load_now = [], [], 0
        for s in steps:
            new_unit = current and s['unit'] != current[-1]['unit'] and load_now >= 0.55 * cap
            if current and (load_now + s['weight'] > cap or new_unit):
                groups.append(current); current, load_now = [], 0
            current.append(s); load_now += s['weight']
        if current: groups.append(current)
        if len(groups) <= days:
            best, high = groups, cap - 1
        else:
            low = cap + 1
    # Spread any spare days by splitting the heaviest multi-step days.
    while len(best) < days:
        i = max((i for i, g in enumerate(best) if len(g) > 1), key=lambda i: sum(s['weight'] for s in best[i]))
        g = best[i]; half = len(g) // 2
        best[i:i + 1] = [g[:half], g[half:]]
    return best


def main():
    steps = collect_steps()
    last_step = {}
    for s in steps:
        last_step[s['unit']] = s['route']           # each unit's final step holds its Prove it task
    weeks = TOTAL_DAYS // WEEK                      # 17 full weeks
    learning_days = weeks * LEARN_PER_WEEK          # 85
    groups = pack(steps, learning_days)
    average = sum(s['weight'] for s in steps) / learning_days

    course = load('content/course.json')
    descriptions = {u['number']: (u['title'], u['description']) for u in course['units']}
    bank = load('content/block1-drills.json')['drills']
    missions = {}
    mission_file = ROOT / 'content/block1-missions.json'
    if mission_file.exists():
        for m in load('content/block1-missions.json')['missions']:
            missions.setdefault(f'{m["route"]}/{m["step"]}', []).append(m)
    builds = load('content/block1-builds.json')
    used = set()

    def pick(units, count, kinds=None, prefer=None):
        # Preferred kinds first, but fall back to any drill from a learned unit rather than leave the day empty.
        pool = [d for d in bank if d['unit'] in units]
        order = sorted(pool, key=lambda d: (d['id'] in used, kinds is not None and d['kind'] not in kinds, d['unit'] not in (prefer or units), d['id']))
        chosen = order[:count]
        used.update(d['id'] for d in chosen)
        return [d['id'] for d in chosen]

    plan, learned_units, learned_steps, finished_units = [], [], [], set()
    unit_days = {}
    for week in range(1, weeks + 1):
        week_groups = groups[(week - 1) * LEARN_PER_WEEK: week * LEARN_PER_WEEK]
        week_units, week_builds_done, week_steps = [], [], []
        for offset, group in enumerate(week_groups):
            day = (week - 1) * WEEK + offset + 1
            units_today = list(dict.fromkeys(s['unit'] for s in group))
            for s in group:
                unit_days.setdefault(s['unit'], []).append(day)
                learned_steps.append(s)
                if s['build']:
                    week_builds_done.append(s)
            week_units += [u for u in units_today if u not in week_units]
            learned_units += [u for u in units_today if u not in learned_units]
            weight = sum(s['weight'] for s in group)
            minutes = max(30, min(90, round(MINUTES_PER_LEARNING_DAY * weight / average / 5) * 5))
            names = [f'Unit {u}: {descriptions[u][0]}' if u != '00' else 'Thinking before Java' for u in units_today]
            focus = ' '.join((descriptions[u][1] if u != '00' else
                              'Plan and hand-trace small tasks in plain English before touching any Java.') for u in units_today)
            tasks = [{'text': (f'Unit {s["unit"]} · ' if s['unit'] != '00' else '') + s['title'], 'route': s['route'], 'build': s['build']} for s in group]
            for s in group:
                for m in missions.get(s['route'], []):
                    label = 'Warm-up mission' if m['kind'] == 'mini' else 'Main mission'
                    tasks.append({'text': f'{label}: {m["title"]} (write it in your own file and run it)', 'route': s['route'], 'build': True, 'extra': True})
            if any(s['route'] == 'runtime/runtime-build' for s in group):
                tasks.append({'text': 'Set up Git with steps 1-6 of the early Git guide, then commit DayOnePlan.java as your first commit', 'route': 'git/git-setup', 'build': True, 'extra': True})
            plan.append({
                'day': day, 'week': week, 'kind': 'learn',
                'title': f'Day {day}: ' + ' and '.join(names),
                'focus': focus,
                'minutes': minutes,
                'tasks': tasks,
                'doneWhen': [t for t in dict.fromkeys(s['takeaway'] for s in group) if t][:4] or ['You can explain each step above in your own words, without looking.'],
                'drills': pick(set(learned_units), 2, prefer=set(units_today)),
                'units': units_today,
            })
            week_steps += group
        # Units whose last step was learned by the end of this week.
        for u in week_units:
            if all(s['unit'] != u or s in learned_steps for s in steps):
                finished_units.add(u)
        review_day = week * WEEK - 1
        builds_this_week = [s for s in week_builds_done if s['unit'] != '00']
        plan.append({
            'day': review_day, 'week': week, 'kind': 'review',
            'title': f'Day {review_day}: Revision of week {week}',
            'focus': 'Bring back everything from days ' + f'{(week - 1) * WEEK + 1}-{(week - 1) * WEEK + 5}' + ' without notes, and repair anything that has slipped.',
            'minutes': 60,
            'tasks': [{'text': 'Recall: answer each "Pause and check" question again, without looking: ' + s['title'], 'route': s['route'], 'build': False}
                      for s in week_steps if s['unit'] != '00'][:6]
                     + [{'text': f'Prove it (Unit {s["unit"]}): the changed task from an empty file, with the lesson and reference closed', 'route': last_step.get(s['unit'], s['route']), 'build': True}
                        for s in builds_this_week[-2:]],
            'doneWhen': ['You answered the recall questions without looking, or went back to the step you missed.',
                         'You predicted every drill before checking, and can say why any wrong prediction was wrong.',
                         'You rebuilt a task from an empty file without opening the reference.'],
            'drills': pick(set(week_units), 4, prefer=set(week_units)) + pick(set(learned_units) - set(week_units) or set(learned_units), 2),
            'units': week_units,
        })
        challenge_day = week * WEEK
        build_cards = [b for b in builds['builds'] if b['after']['number'] in finished_units and b['after']['number'] in week_units]
        algo_kinds = {'count', 'bug'} if '21' not in learned_units else {'count', 'bug', 'predict'}
        algo_units = set(learned_units) if '21' not in learned_units else set(learned_units)
        plan.append({
            'day': challenge_day, 'week': week, 'kind': 'challenge',
            'title': f'Day {challenge_day}: Algorithm day {week}',
            'focus': 'Use everything learned so far to count work, find off-by-one mistakes and design small algorithms.',
            'minutes': 60,
            'tasks': [{'text': f'Build {b["number"]}: {b["title"]}. Write your expected outputs first, then build, check and commit.', 'route': f'builds/{b["id"]}', 'build': True} for b in build_cards]
                     + ([{'text': 'Design before code: write the plan for one drill below in plain English (input, steps, output), then trace it.', 'route': 'setup/thinking-sequence', 'build': False}]
                        if any(d['unit'] in learned_units for d in bank) else [])
                     + ([{'text': 'No-code challenge: redo the three thinking-first tasks with new numbers of your own, tracing every value in a table', 'route': 'setup/thinking-repetition', 'build': False}]
                        if not any(d['unit'] in learned_units for d in bank) else []),
            'doneWhen': ['For every drill you wrote the answer before opening it.',
                         'For each count drill you can say what happens when the loop limit doubles.',
                         'Any build listed above passes its checker and is committed.'],
            'drills': pick(algo_units, 6, kinds=algo_kinds, prefer=set(week_units)),
            'units': week_units,
        })
    final = TOTAL_DAYS
    plan.append({
        'day': final, 'week': weeks + 1, 'kind': 'finish',
        'title': f'Day {final}: Block 1 finish line',
        'focus': 'Check you are truly ready for Block 2: every gate skill, on fresh problems, with everything closed.',
        'minutes': 90,
        'tasks': [{'text': 'Redo the gate review with everything closed', 'route': 'block1-gate/gate-review', 'build': True},
                  {'text': 'Write DayOnePlan again from an empty file in under five minutes', 'route': 'runtime/runtime-build', 'build': True},
                  {'text': 'Hand-trace a nested loop and predict its exact output before running it', 'route': 'nested-loops/nested-trace', 'build': False}],
        'doneWhen': ['You can trace code by hand exactly. This is the one skill Block 2 assumes completely.',
                     'You can write, compile, run, debug and commit a program from a plain-English description.',
                     'You can say which loop and which type you chose for a problem, and why.'],
        'drills': pick(set(learned_units), 8, kinds={'bug', 'count', 'predict'}),
        'units': [],
    })
    plan.sort(key=lambda d: d['day'])
    assert [d['day'] for d in plan] == list(range(1, TOTAL_DAYS + 1))
    assert sum(len([t for t in d['tasks'] if not t.get('extra')]) for d in plan if d['kind'] == 'learn') == len(steps), 'every step is scheduled exactly once'
    for i, d in enumerate(plan):
        d['next'] = plan[i + 1]['day'] if i + 1 < len(plan) else None
    unit_ranges = {u: [min(v), max(v)] for u, v in unit_days.items()}
    result = {'title': 'Block 1: 120-day plan', 'days': plan, 'unitDays': unit_ranges,
              'rhythm': 'Five learning days, then a revision day and an algorithm day. About one hour a day.',
              'stepsScheduled': len(steps)}
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    counts = {k: sum(1 for d in plan if d['kind'] == k) for k in ('learn', 'review', 'challenge', 'finish')}
    print(f'{len(plan)} days written to {OUT.relative_to(ROOT)}: {counts}; {len(steps)} steps; drills used {len(used)} of {len(bank)}')
    for u, r in unit_ranges.items():
        print(f'  Unit {u}: days {r[0]}-{r[1]}')


if __name__ == '__main__':
    main()
