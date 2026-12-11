/* Course navigation: one day at a time, one task at a time.
   Days unlock in order, tasks inside a day unlock in order, and lessons, drills and builds
   that belong to later days stay locked until the learner reaches them. */
'use strict';
/* Written-test marking. Answers are marked generously: spacing, line breaks, capital letters (unless a question needs them),
   curly quotes and a final full stop do not matter. Program output may be written one line per line, or separated by commas or "then". */
window.dayTestMatches = (() => {
  const clean = s => String(s).replace(/[‘’′]/g, "'").replace(/[“”]/g, '"').replace(/ /g, ' ').replace(/\r/g, '');
  function codeForm(s) {
    let out = '', quote = null;
    for (const ch of clean(s)) {
      if (quote) { out += ch; if (ch === quote) quote = null; }
      else if (ch === '"' || ch === "'") { quote = ch; out += ch; }
      else if (!/\s/.test(ch)) out += ch;
    }
    return out.replace(/;+$/, '');
  }
  const textForm = (s, cs) => { const t = clean(s).trim().replace(/\s+/g, ' ').replace(/[.!;]+$/, '').trim(); return cs ? t : t.toLowerCase(); };
  const lineForm = (s, cs) => clean(s).split('\n').map(l => textForm(l, cs)).filter(Boolean).join('\n');
  const flatForm = (s, cs) => textForm(s, cs).split(/[\s,]+/).filter(w => w && w !== 'then' && w !== 'and').join(' ');
  // A one-line answer typed inside quotes, such as "Ready for review", is marked without the quotes.
  const unquote = s => { const t = clean(s).trim(), m = t.match(/^(["'])([^"']*)\1$/); return m ? m[2] : t; };
  const forms = (s, match, cs) => match === 'code' ? [codeForm(s)] : match === 'lines' ? [lineForm(s, cs), flatForm(s, cs)] : [textForm(unquote(s), cs), flatForm(unquote(s), cs)];
  return (answer, q) => {
    if (!String(answer).trim()) return false;
    const mine = forms(answer, q.match, q.case);
    return q.accept.some(item => {
      if (item.startsWith('re:')) return new RegExp(item.slice(3), q.case ? '' : 'i').test(q.match === 'code' ? mine[0] : textForm(q.match === 'text' ? unquote(answer) : answer, q.case));
      const theirs = forms(item, q.match, q.case);
      return mine.some((m, i) => m === theirs[i]);
    });
  };
})();
window.setupPlan = (plan, {getState, save}) => {
  const RETAKE_KEY = 'java-marathon-retake';
  const OPEN_ALL_KEY = 'java-marathon-open-all';
  const byDay = new Map(plan.days.map(day => [day.day, day]));
  const routeDay = new Map(), viewDay = new Map();
  plan.days.forEach(day => day.stages.forEach(route => {
    if (!routeDay.has(route)) routeDay.set(route, day.day);
    const view = route.split('/')[0];
    if (!viewDay.has(view)) viewDay.set(view, day.day);
  }));
  const $ = selector => document.querySelector(selector);
  const $$ = selector => [...document.querySelectorAll(selector)];
  const article = n => document.querySelector(`[data-plan-day="${n}"]`);
  const stagesOf = n => Number(article(n)?.dataset.planStages || 0);

  function openAll() { try { return localStorage.getItem(OPEN_ALL_KEY) === '1'; } catch { return false; } }
  const done = () => new Set(getState().done);
  const steps = () => new Set(getState().steps);
  const current = () => plan.days.find(day => !done().has(day.day)) || null;
  const currentDay = () => current()?.day ?? Infinity;
  const dayOpen = n => openAll() || done().has(n) || n <= currentDay();
  const stageDone = (n, k) => done().has(n) || steps().has(`${n}.${k}`);
  const stageOpen = (n, k) => openAll() || done().has(n) || k === 0 || stageDone(n, k - 1);
  function firstOpenStage(n) {
    if (done().has(n)) return 0;
    for (let k = 0; k < stagesOf(n); k++) if (!stageDone(n, k)) return k;
    return stagesOf(n) - 1;
  }

  /* The real lesson step, drill or build is moved into the day, then put back when the learner leaves. */
  let mounted = null, showing = null;
  function release() {
    if (!mounted) return;
    mounted.placeholder.replaceWith(mounted.element);
    mounted.element.hidden = mounted.hidden;
    mounted.element.classList.remove('plan-mounted');
    mounted = null;
  }
  function mount(stage) {
    release();
    const route = stage.dataset.planRoute;
    const element = route && document.getElementById(route.split('/')[1]);
    if (!element) return;
    const placeholder = document.createComment('course-navigation');
    element.before(placeholder);
    mounted = {element, placeholder, hidden: element.hidden};
    stage.querySelector('[data-plan-slot]').append(element);
    element.hidden = false;
    element.classList.add('plan-mounted');
  }

  /* A task with a "Pause and check" question unlocks the next one only after a correct answer. */
  function checkForms(stage) {
    return [...stage.querySelectorAll('[data-plan-slot] form')].filter(form => [...form.attributes].some(a => /^data-[a-z0-9-]+-check$/.test(a.name)));
  }
  function gateOk(stage) {
    return checkForms(stage).every(form => {
      const name = [...form.attributes].find(a => /^data-[a-z0-9-]+-check$/.test(a.name));
      const result = form.querySelector('.feedback') || document.getElementById(`foundation-feedback-${name.value}`);
      return result && result.classList.contains('good');
    });
  }

  function showStage(n, k) {
    const day = article(n);
    const total = stagesOf(n);
    k = Math.max(0, Math.min(k, total - 1));
    while (k > 0 && !stageOpen(n, k)) k--;
    showing = {n, k};
    day.querySelectorAll('[data-plan-stage]').forEach(stage => { stage.hidden = Number(stage.dataset.planStage) !== k; });
    const stage = day.querySelector(`[data-plan-stage="${k}"]`);
    if (stage.dataset.planRoute) mount(stage); else release();
    renderStage();
    day.scrollIntoView({behavior: 'instant', block: 'start'});
  }
  function renderStage() {
    if (!showing) return;
    const {n, k} = showing;
    const day = article(n), total = stagesOf(n);
    day.querySelectorAll('[data-plan-dot]').forEach(dot => {
      const i = Number(dot.dataset.planDot);
      dot.className = i === k ? 'is-current' : stageDone(n, i) ? 'is-done' : stageOpen(n, i) ? 'is-open' : 'is-locked';
    });
    const stage = day.querySelector(`[data-plan-stage="${k}"]`);
    const next = stage.querySelector('[data-plan-next]');
    if (next) {
      const blocked = !stageDone(n, k) && !openAll() && !gateOk(stage);
      next.disabled = blocked;
      stage.querySelector('[data-plan-gate-note]')?.toggleAttribute('hidden', !blocked);
      if (k > 0) next.textContent = k === total - 2 ? 'Done, last check' : 'Done, next task';
    }
    const back = stage.querySelector('[data-plan-back]');
    if (back) back.disabled = k === 0;
    const test = stage.querySelector('form[data-plan-test]');
    if (test) { renderTest(n, stage, test); return; }
    if (k === 0) showRetake(n, stage);
    const finish = stage.querySelector('[data-plan-finish]');
    if (finish) {
      const boxes = [...stage.querySelectorAll('[data-plan-donewhen]')];
      if (done().has(n)) boxes.forEach(box => { box.checked = true; });
      finish.disabled = done().has(n) || !boxes.every(box => box.checked);
      if (done().has(n)) {
        finish.textContent = `Day ${n} is finished`;
        stage.querySelector('[data-plan-finish-note]').textContent = byDay.has(n + 1) ? `Day ${n + 1} is open.` : 'All 120 days are finished.';
      }
    }
  }

  function retake() { try { return JSON.parse(localStorage.getItem(RETAKE_KEY) || 'null'); } catch { return null; } }
  function showRetake(n, stage) {
    let note = stage.querySelector('[data-plan-retake-note]');
    const last = retake();
    if (!last || last.day !== n || done().has(n)) { note?.remove(); return; }
    if (!note) {
      note = document.createElement('p');
      note.className = 'plan-retake-note';
      note.dataset.planRetakeNote = '';
      stage.querySelector('h2').after(note);
    }
    note.textContent = `Your last Day ${n} test: ${last.score} of ${last.total} correct. Read every task again carefully, then retake the test.`;
  }
  function renderTest(n, stage, form) {
    const passed = done().has(n);
    const failed = !passed && stage.dataset.planFailed === '1';
    form.querySelectorAll('textarea').forEach(box => { box.disabled = passed || failed; });
    form.querySelector('[data-plan-finish]').disabled = passed || failed;
    form.querySelectorAll('[data-plan-q-model]').forEach(m => { m.hidden = !passed; });
    stage.querySelector('[data-plan-onward]').hidden = !passed;
    stage.querySelector('[data-plan-retry]').hidden = !failed;
    const note = stage.querySelector('[data-plan-finish-note]');
    if (passed && !note.textContent) {
      note.className = 'feedback good';
      note.textContent = `Day ${n} is finished. ${byDay.has(n + 1) ? `Day ${n + 1} is open.` : 'All 120 days are finished.'}`;
    }
    const back = form.querySelector('[data-plan-back]');
    if (back) back.disabled = failed;
  }
  function markTest(n, form) {
    const stage = form.closest('[data-plan-stage]');
    const questions = plan.tests[String(n)];
    let score = 0;
    form.querySelectorAll('[data-plan-q]').forEach(box => {
      const q = questions[Number(box.dataset.planQ)];
      const ok = window.dayTestMatches(box.querySelector('textarea').value, q);
      if (ok) score++;
      const mark = box.querySelector('[data-plan-q-mark]');
      mark.className = 'plan-q-mark ' + (ok ? 'good' : 'bad');
      mark.textContent = ok ? 'Correct.' : 'Not right yet.';
    });
    const note = stage.querySelector('[data-plan-finish-note]');
    if (score === questions.length) {
      const set = done(); set.add(n);
      getState().done = [...set].sort((a, b) => a - b);
      getState().steps = [...steps()].filter(s => !s.startsWith(`${n}.`));
      try { localStorage.removeItem(RETAKE_KEY); } catch {}
      save();
      note.className = 'feedback good';
      note.textContent = `All ${score} answers are correct. Day ${n} is finished. ${byDay.has(n + 1) ? `Day ${n + 1} is open.` : 'All 120 days are finished.'} Compare your answers with the model answers below.`;
    } else {
      getState().steps = [...steps()].filter(s => !s.startsWith(`${n}.`));
      try { localStorage.setItem(RETAKE_KEY, JSON.stringify({day: n, score, total: questions.length})); } catch {}
      save();
      stage.dataset.planFailed = '1';
      note.className = 'feedback bad';
      note.textContent = `You got ${score} of ${questions.length} right. Day ${n + 1 <= plan.days.length ? n + 1 : n} stays locked. The questions marked "Not right yet" show what to study. Go back to the start of Day ${n}, read every task again carefully, then take the test again.`;
    }
    render();
  }
  document.addEventListener('submit', event => {
    const form = event.target.closest('form[data-plan-test]');
    if (!form) return;
    event.preventDefault();
    markTest(Number(form.dataset.planTest), form);
  }, true);
  document.addEventListener('click', event => {
    const restart = event.target.closest('[data-plan-restart]');
    if (!restart) return;
    const n = Number(restart.dataset.planRestart);
    const stage = restart.closest('[data-plan-stage]');
    delete stage.dataset.planFailed;
    stage.querySelectorAll('textarea').forEach(box => { box.value = ''; });
    stage.querySelectorAll('[data-plan-q-mark]').forEach(mark => { mark.textContent = ''; mark.className = 'plan-q-mark'; });
    const note = stage.querySelector('[data-plan-finish-note]'); note.textContent = ''; note.className = 'feedback';
    showStage(n, 0);
  });

  document.addEventListener('click', event => {
    const next = event.target.closest('[data-plan-next]');
    const back = event.target.closest('[data-plan-back]');
    const finish = event.target.closest('[data-plan-finish]');
    if (!(next || back || finish) || !showing || finish?.closest('form[data-plan-test]')) return;
    const {n, k} = showing;
    if (back) { showStage(n, k - 1); return; }
    if (next) {
      const stage = article(n).querySelector(`[data-plan-stage="${k}"]`);
      if (!stageDone(n, k) && !openAll() && !gateOk(stage)) { renderStage(); return; }
      const set = steps(); set.add(`${n}.${k}`);
      getState().steps = [...set];
      save();
      showStage(n, k + 1);
      return;
    }
    const set = done(); set.add(n);
    getState().done = [...set].sort((a, b) => a - b);
    getState().steps = [...steps()].filter(s => !s.startsWith(`${n}.`));
    save();
    location.hash = byDay.has(n + 1) ? `#plan/day-${n + 1}` : '#plan';
  });
  /* Re-check a task's gate whenever its question is answered, and the finish button when a box is ticked. */
  document.addEventListener('submit', () => setTimeout(renderStage, 0));
  document.addEventListener('change', event => { if (event.target.matches('[data-plan-donewhen]')) renderStage(); });
  $('#plan-open-all')?.addEventListener('change', event => {
    try { if (event.target.checked) localStorage.setItem(OPEN_ALL_KEY, '1'); else localStorage.removeItem(OPEN_ALL_KEY); } catch {}
    render();
  });

  /* Which day a page belongs to: lessons, drills and builds are locked until that day. */
  function dayFor(route, section) {
    if (section && routeDay.has(`${route}/${section}`)) return routeDay.get(`${route}/${section}`);
    if (route === 'drills') {
      const element = section && document.getElementById(section);
      const group = element?.closest('.drill-group')?.id || (section?.startsWith('drills-u') ? section : null);
      const days = group && plan.unitDays[group.slice(8)];
      return days ? days[0] : viewDay.get('drills');
    }
    if (section) {
      let element = document.getElementById(section);
      while (element) {
        if (element.id && routeDay.has(`${route}/${element.id}`)) return routeDay.get(`${route}/${element.id}`);
        element = element.parentElement;
      }
    }
    return viewDay.get(route);
  }
  function guard(route, section) {
    if (openAll() || route === 'plan' || route === 'locked') return null;
    const needed = dayFor(route, section);
    const now = currentDay();
    return needed && needed > now ? {needed, now} : null;
  }
  function showLock({needed, now}) {
    $('#locked-text').textContent = `This belongs to Day ${needed}. You are on Day ${now}. Each day builds on the ones before it, so it opens when you get there.`;
    $('#locked-link').href = `#plan/day-${now}`;
    $('#locked-link').textContent = `Continue Day ${now}`;
  }

  function todayCard(target, compact) {
    if (!target) return;
    target.replaceChildren();
    const next = current();
    const finished = done().size;
    const heading = document.createElement('h2');
    const text = document.createElement('p');
    const link = document.createElement('a');
    link.className = 'button button-green';
    if (!next) {
      heading.textContent = 'All 120 days finished';
      text.textContent = 'Revisit any day whose skills feel weak, then move on to Block 2.';
      link.href = '#plan'; link.textContent = 'Open course navigation';
    } else {
      const started = [...steps()].some(s => s.startsWith(`${next.day}.`));
      heading.textContent = finished || started ? `Continue: Day ${next.day}` : 'Start here: Day 1';
      text.textContent = `${next.title.replace(/^Day \d+: /, '')} · about ${next.minutes} minutes · ${finished} of ${plan.days.length} days finished.`;
      link.href = `#plan/day-${next.day}`;
      link.textContent = compact ? `Go to Day ${next.day}` : `Open Day ${next.day}`;
    }
    target.append(heading, text, link);
  }

  function render() {
    const set = done(), now = currentDay(), all = openAll();
    if ($('#plan-open-all')) $('#plan-open-all').checked = all;
    $$('[data-plan-row]').forEach(row => {
      const n = Number(row.dataset.planRow);
      const state = set.has(n) ? 'done' : n === now ? 'next' : dayOpen(n) ? 'open' : 'locked';
      row.dataset.state = state;
      row.querySelector('[data-plan-row-status]').textContent = {done: '✓', next: '▶', open: '○', locked: '🔒'}[state];
      row.querySelector('[data-plan-row-state]').textContent = {done: 'Finished', next: 'Your next day', open: 'Open', locked: 'Locked'}[state];
      if (state === 'locked') { row.setAttribute('aria-disabled', 'true'); row.title = `Finish Day ${n - 1} first`; }
      else { row.removeAttribute('aria-disabled'); row.removeAttribute('title'); }
    });
    $$('[data-plan-week-status]').forEach(status => {
      const days = plan.days.filter(day => day.week === Number(status.dataset.planWeekStatus));
      const count = days.filter(day => set.has(day.day)).length;
      status.textContent = count === days.length ? ' · finished' : count ? ` · ${count} of ${days.length} done` : days.some(day => day.day <= now || all) ? '' : ' · locked';
    });
    $$('[data-nav]').forEach(link => {
      const needed = viewDay.get(link.dataset.nav);
      const locked = !all && needed && needed > now;
      link.classList.toggle('nav-locked', Boolean(locked));
      if (locked) link.title = `Opens on Day ${needed}`; else link.removeAttribute('title');
    });
    $$('.drill-group').forEach(group => {
      const days = plan.unitDays[group.id.slice(8)];
      group.hidden = !all && Boolean(days) && days[0] > now;
    });
    routeDay.forEach((n, route) => {
      if (!route.startsWith('builds/')) return;
      const element = document.getElementById(route.split('/')[1]);
      if (element && !element.closest('[data-plan-slot]')) element.hidden = !all && n > now;
    });
    todayCard(document.getElementById('plan-today'), false);
    todayCard(document.getElementById('home-today'), true);
    renderStage();
  }

  function navigate(section) {
    release();
    showing = null;
    const overview = $('#plan-overview'), player = $('#plan-player'), lock = $('#plan-locked');
    const wanted = section && /^day-\d+$/.test(section) ? Number(section.slice(4)) : null;
    if (!wanted || !byDay.has(wanted)) {
      overview.hidden = false; player.hidden = true; lock.hidden = true;
      const week = (current() || plan.days[plan.days.length - 1]).week;
      $$('[data-plan-week]').forEach(details => { if (Number(details.dataset.planWeek) === week) details.open = true; });
      render();
      return;
    }
    if (!dayOpen(wanted)) {
      overview.hidden = true; player.hidden = true; lock.hidden = false;
      const now = currentDay();
      lock.querySelector('[data-plan-locked-title]').textContent = `Day ${wanted} is locked`;
      lock.querySelector('[data-plan-locked-text]').textContent = `Finish Day ${now} first. Each day uses what the day before it taught, so the course opens one day at a time.`;
      const link = lock.querySelector('[data-plan-locked-link]');
      link.href = `#plan/day-${now}`; link.textContent = `Go to Day ${now}`;
      render();
      return;
    }
    overview.hidden = true; lock.hidden = true; player.hidden = false;
    $$('[data-plan-day]').forEach(day => { day.hidden = Number(day.dataset.planDay) !== wanted; });
    render();
    showStage(wanted, firstOpenStage(wanted));
  }

  return {render, navigate, release, guard, showLock};
};
