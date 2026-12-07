/* The course works without network requests, including from an extracted folder. */
(() => {
  'use strict';
  const course = window.COURSE_DATA;
  const lesson = window.LESSON_DATA;
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => [...document.querySelectorAll(s)];
  const key = 'java-marathon-progress-v1';
  const initialUnitProgress = () => ({completedAt: null, checks: [false, false, false], assistance: false, reviewHistory: []});
  const initial = () => ({version: 1, lesson: 'variables', completedAt: null, checks: [false, false, false], predictionCorrect: false, guidedCorrect: false, assistance: false, quiz: null, reviewHistory: [], runtime: initialUnitProgress(), ide: initialUnitProgress(), arithmetic: initialUnitProgress(), types: initialUnitProgress(), input: initialUnitProgress(), booleans: initialUnitProgress(), decisions: initialUnitProgress(), boundaries: initialUnitProgress(), checkpoint: initialUnitProgress(), loops: initialUnitProgress(), forLoops: initialUnitProgress(), inputLoops: initialUnitProgress(), nestedLoops: initialUnitProgress(), debugger: initialUnitProgress(), methods: initialUnitProgress(), consoleIntegration: initialUnitProgress(), git: initialUnitProgress(), choices: initialUnitProgress(), primitiveOutput: initialUnitProgress(), algorithmPractice: initialUnitProgress(), gitSharing: initialUnitProgress(), block1Gate: initialUnitProgress(), missions: {}, plan: {done: [], steps: []}});
  const isoDate = (s) => typeof s === 'string' && /^\d{4}-\d{2}-\d{2}T/.test(s) && Number.isFinite(Date.parse(s));
  function validateUnitProgress(value, label) {
    const progress = value === undefined ? initialUnitProgress() : value;
    if (!progress || typeof progress !== 'object' || (progress.completedAt !== null && !isoDate(progress.completedAt)) || !Array.isArray(progress.checks) || progress.checks.length !== 3 || !progress.checks.every(v => typeof v === 'boolean') || typeof progress.assistance !== 'boolean' || !Array.isArray(progress.reviewHistory) || progress.reviewHistory.length > 100 || !progress.reviewHistory.every(v => v && isoDate(v.at) && typeof v.correct === 'boolean') || (progress.completedAt && !progress.checks.every(Boolean))) throw Error(`The ${label} progress is invalid.`);
    return {completedAt: progress.completedAt, checks: [...progress.checks], assistance: progress.assistance, reviewHistory: progress.reviewHistory.map(v => ({at: v.at, correct: v.correct}))};
  }
  function validate(value) {
    if (!value || typeof value !== 'object' || value.version !== 1 || value.lesson !== 'variables') throw Error('This is not a supported Java Marathon progress backup.');
    if (value.completedAt !== null && !isoDate(value.completedAt)) throw Error('The completion date is invalid.');
    if (!Array.isArray(value.checks) || value.checks.length !== 3 || !value.checks.every(v => typeof v === 'boolean')) throw Error('The completion checklist is invalid.');
    for (const field of ['predictionCorrect', 'guidedCorrect', 'assistance']) if (typeof value[field] !== 'boolean') throw Error('The progress fields are invalid.');
    if (value.quiz !== null && (!Number.isInteger(value.quiz) || value.quiz < 0 || value.quiz > lesson.questions.length)) throw Error('The quiz result is invalid.');
    if (!Array.isArray(value.reviewHistory) || value.reviewHistory.length > 100 || !value.reviewHistory.every(v => v && isoDate(v.at) && typeof v.correct === 'boolean')) throw Error('The review history is invalid.');
    if (value.completedAt && !value.checks.every(Boolean)) throw Error('Completed progress must include all three checklist items.');
    const missions = window.validateMissionProgress(value.missions);
    const plan = value.plan === undefined ? {done: [], steps: []} : {steps: [], ...value.plan};
    if (!plan || !Array.isArray(plan.done) || plan.done.length > 120 || !plan.done.every(d => Number.isInteger(d) && d >= 1 && d <= 120) || new Set(plan.done).size !== plan.done.length || !Array.isArray(plan.steps) || plan.steps.length > 2000 || !plan.steps.every(s => typeof s === 'string' && /^\d{1,3}\.\d{1,2}$/.test(s)) || new Set(plan.steps).size !== plan.steps.length) throw Error('The 120-day plan progress is invalid.');
    const runtime = validateUnitProgress(value.runtime, 'how Java runs');
    const ide = validateUnitProgress(value.ide, 'IntelliJ and debugger');
    const arithmetic = validateUnitProgress(value.arithmetic, 'arithmetic');
    const types = validateUnitProgress(value.types, 'types');
    const input = validateUnitProgress(value.input, 'input');
    const booleans = validateUnitProgress(value.booleans, 'booleans');
    const decisions = validateUnitProgress(value.decisions, 'decisions');
    const boundaries = validateUnitProgress(value.boundaries, 'boundaries');
    const checkpoint = validateUnitProgress(value.checkpoint, 'checkpoint');
    const loops = validateUnitProgress(value.loops, 'loops');
    const forLoops = validateUnitProgress(value.forLoops, 'for loops');
    const inputLoops = validateUnitProgress(value.inputLoops, 'input loops');
    const nestedLoops = validateUnitProgress(value.nestedLoops, 'nested loops');
    const algorithmPractice = validateUnitProgress(value.algorithmPractice, 'algorithm practice');
    const gitSharing = validateUnitProgress(value.gitSharing, 'Git remote sharing');
    const block1Gate = validateUnitProgress(value.block1Gate, 'full Block 1 gate');
    const primitiveOutput = validateUnitProgress(value.primitiveOutput, 'primitives and output');
    const choices = validateUnitProgress(value.choices, 'updates and choices');
    const git = validateUnitProgress(value.git, 'local Git');
    const consoleIntegration = validateUnitProgress(value.consoleIntegration, 'console project');
    const methods = validateUnitProgress(value.methods, 'methods');
    const debuggerProgress = validateUnitProgress(value.debugger, 'debugger');
    return {version: 1, lesson: 'variables', completedAt: value.completedAt, checks: [...value.checks], predictionCorrect: value.predictionCorrect, guidedCorrect: value.guidedCorrect, assistance: value.assistance, quiz: value.quiz, reviewHistory: value.reviewHistory.map(v => ({at: v.at, correct: v.correct})), runtime, ide, arithmetic, types, input, booleans, decisions, boundaries, checkpoint, loops, forLoops, inputLoops, nestedLoops, debugger: debuggerProgress, methods, consoleIntegration, git, choices, primitiveOutput, algorithmPractice, gitSharing, block1Gate, missions, plan: {done: [...plan.done].sort((a, b) => a - b), steps: [...plan.steps]}};
  }
  let state = initial();
  function storageWarning() {
    $('#storage-warning').hidden = false;
    $('.offline-status').textContent = 'Export to keep this visit’s progress';
  }
  try {
    const saved = localStorage.getItem(key);
    if (saved) state = validate(JSON.parse(saved));
    localStorage.setItem('java-marathon-storage-check', '1');
    localStorage.removeItem('java-marathon-storage-check');
  } catch (error) {
    storageWarning();
    $('#storage-warning').textContent = 'Saved progress could not be read, or browser storage is unavailable. You can keep studying and export this visit’s progress before closing.';
  }
  let toastTimer;
  function toast(message) {
    const element = $('#toast');
    element.textContent = message;
    element.classList.add('visible');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => element.classList.remove('visible'), 3500);
  }
  function save() {
    try { localStorage.setItem(key, JSON.stringify(state)); }
    catch { storageWarning(); }
    renderProgress();
  }
  function feedback(element, message, good) {
    element.textContent = message;
    element.classList.remove('good', 'bad');
    if (typeof good === 'boolean') element.classList.add(good ? 'good' : 'bad');
  }
  const runtimeUnit = window.setupLessonUnit(window.RUNTIME_DATA, {getState: () => state.runtime, save, feedback, reviewStatuses});
  const ideUnit = window.setupLessonUnit(window.IDE_DATA, {getState: () => state.ide, save, feedback, reviewStatuses});
  const arithmeticUnit = window.setupArithmetic({getState: () => state.arithmetic, save, feedback, reviewStatuses});
  const typesUnit = window.setupLessonUnit(window.TYPES_DATA, {getState: () => state.types, save, feedback, reviewStatuses});
  const inputUnit = window.setupLessonUnit(window.INPUT_DATA, {getState: () => state.input, save, feedback, reviewStatuses});
  const booleansUnit = window.setupLessonUnit(window.BOOLEANS_DATA, {getState: () => state.booleans, save, feedback, reviewStatuses});
  const decisionsUnit = window.setupLessonUnit(window.DECISIONS_DATA, {getState: () => state.decisions, save, feedback, reviewStatuses});
  const boundariesUnit = window.setupLessonUnit(window.BOUNDARIES_DATA, {getState: () => state.boundaries, save, feedback, reviewStatuses});
  const checkpointUnit = window.setupLessonUnit(window.CHECKPOINT_DATA, {getState: () => state.checkpoint, save, feedback, reviewStatuses});
  const loopsUnit = window.setupLessonUnit(window.LOOPS_DATA, {getState: () => state.loops, save, feedback, reviewStatuses});
  const forUnit = window.setupLessonUnit(window.FOR_DATA, {getState: () => state.forLoops, save, feedback, reviewStatuses});
  const inputLoopUnit = window.setupLessonUnit(window.INPUT_LOOPS_DATA, {getState: () => state.inputLoops, save, feedback, reviewStatuses});
  const nestedUnit = window.setupLessonUnit(window.NESTED_LOOPS_DATA, {getState: () => state.nestedLoops, save, feedback, reviewStatuses});
  const debuggerUnit = window.setupLessonUnit(window.DEBUGGER_DATA, {getState: () => state.debugger, save, feedback, reviewStatuses});
  const methodsUnit = window.setupLessonUnit(window.METHODS_DATA, {getState: () => state.methods, save, feedback, reviewStatuses});
  const consoleUnit = window.setupLessonUnit(window.CONSOLE_DATA, {getState: () => state.consoleIntegration, save, feedback, reviewStatuses});
  const gitUnit = window.setupLessonUnit(window.GIT_DATA, {getState: () => state.git, save, feedback, reviewStatuses});
  const choicesUnit = window.setupLessonUnit(window.CHOICES_DATA, {getState: () => state.choices, save, feedback, reviewStatuses});
  const primitiveUnit = window.setupLessonUnit(window.PRIMITIVE_DATA, {getState: () => state.primitiveOutput, save, feedback, reviewStatuses});
  const algorithmsUnit = window.setupLessonUnit(window.ALGORITHMS_DATA, {getState: () => state.algorithmPractice, save, feedback, reviewStatuses});
  const sharingUnit = window.setupLessonUnit(window.SHARING_DATA, {getState: () => state.gitSharing, save, feedback, reviewStatuses});
  const gateUnit = window.setupLessonUnit(window.GATE_DATA, {getState: () => state.block1Gate, save, feedback, reviewStatuses});
  const missionUI = window.setupMissions({getState: () => state, save});
  const planUI = window.setupPlan(window.PLAN_DATA, {getState: () => state.plan, save});
  const viewNames = {missions: 'IntelliJ missions', home: 'Overview', plan: 'Course navigation', locked: 'Locked for now', curriculum: 'Your curriculum', runtime: 'How Java runs', ide: 'IntelliJ, compiler errors & the debugger', drills: 'Drill room', builds: 'Build room', lesson: 'Variables & assignment', arithmetic: 'Arithmetic & integer division', types: 'Types, names & conversions', input: 'Keyboard input', booleans: 'Comparisons & boolean expressions', decisions: 'Decisions with if/else', boundaries: 'Boundaries & debugging', checkpoint: 'Your first independent checkpoint', loops: 'Repetition with while', 'for-loops': 'Counted loops with for', 'input-loops': 'Input loops and stopping rules', 'nested-loops': 'Nested loops and loop control', debugger: 'Debugging loops with breakpoints', methods: 'Simple methods and parameters', 'console-integration': 'Build a console program with methods', git: 'Save meaningful versions with Git', choices: 'Readable updates and menu choices', 'primitive-output': 'Primitive details and output reference', 'algorithm-practice': 'Algorithm design and bounded practice', 'git-sharing': 'Share a repository with Git remotes', 'block1-gate': 'Block 1 independent gate and recovery', setup: 'Start here', practice: 'Practice room', revision: 'Review & progress', downloads: 'Downloads', teacher: "Teacher’s guide"};
  let currentView;
  function showFoundation(section) {
    const steps = lesson.foundation.steps;
    const selected = steps.find(s => s.id === section)?.id || (section ? null : steps[0].id);
    $$('[data-foundation-step]').forEach(element => { element.hidden = element.dataset.foundationStep !== selected; });
    $$('[data-foundation-link]').forEach(link => {
      if (link.dataset.foundationLink === selected) link.setAttribute('aria-current', 'step');
      else link.removeAttribute('aria-current');
    });
    $('#multi-variable-lesson').open = lesson.sections.some(s => s.id === section);
  }
  function navigate() {
    if (location.hash === '#main') { $('#main').focus({preventScroll: true}); return; }
    const [requested, section] = location.hash.slice(1).split('/');
    let route = Object.hasOwn(viewNames, requested) ? requested : 'home';
    planUI.release();
    const lock = planUI.guard(route, section);
    if (lock) { route = 'locked'; planUI.showLock(lock); }
    $$('[data-view]').forEach(view => { view.hidden = view.dataset.view !== route; });
    $$('[data-nav]').forEach(link => {
      if (link.dataset.nav === route) link.setAttribute('aria-current', 'page');
      else link.removeAttribute('aria-current');
    });
    $('#page-label').textContent = viewNames[route];
    document.title = `${viewNames[route]} | Java Marathon`;
    $('#sidebar').classList.remove('open');
    $('.menu-button').setAttribute('aria-expanded', 'false');
    renderProgress();
    if (route === 'lesson') showFoundation(section);
    if (route === 'plan') planUI.navigate(section);
    if (route === 'runtime') runtimeUnit.navigate(section);
    if (route === 'ide') ideUnit.navigate(section);
    if (route === 'arithmetic') arithmeticUnit.navigate(section);
    if (route === 'types') typesUnit.navigate(section);
    if (route === 'input') inputUnit.navigate(section);
    if (route === 'booleans') booleansUnit.navigate(section);
    if (route === 'decisions') decisionsUnit.navigate(section);
    if (route === 'boundaries') boundariesUnit.navigate(section);
    if (route === 'checkpoint') checkpointUnit.navigate(section);
    if (route === 'loops') loopsUnit.navigate(section);
    if (route === 'for-loops') forUnit.navigate(section);
    if (route === 'input-loops') inputLoopUnit.navigate(section);
    if (route === 'nested-loops') nestedUnit.navigate(section);
    if (route === 'debugger') debuggerUnit.navigate(section);
    if (route === 'methods') methodsUnit.navigate(section);
    if (route === 'console-integration') consoleUnit.navigate(section);
    if (route === 'git') gitUnit.navigate(section);
    if (route === 'choices') choicesUnit.navigate(section);
    if (route === 'primitive-output') primitiveUnit.navigate(section);
    if (route === 'algorithm-practice') algorithmsUnit.navigate(section);
    if (route === 'git-sharing') sharingUnit.navigate(section);
    if (route === 'block1-gate') gateUnit.navigate(section);
    if (currentView !== undefined) $('#main').focus({preventScroll: true});
    if (section && route !== 'plan') {
      const target = document.getElementById(section);
      if (target && target.closest('[data-view]')?.dataset.view === route) requestAnimationFrame(() => target.scrollIntoView({behavior: 'instant', block: 'start'}));
    } else if (route !== currentView) window.scrollTo({top: 0, behavior: 'instant'});
    currentView = route;
  }
  window.addEventListener('hashchange', navigate);
  $('.menu-button').addEventListener('click', () => {
    const opened = $('#sidebar').classList.toggle('open');
    $('.menu-button').setAttribute('aria-expanded', String(opened));
    if (opened) $('#sidebar nav a').focus();
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape') {
      $('#sidebar').classList.remove('open');
      $('.menu-button').setAttribute('aria-expanded', 'false');
    }
  });
  document.addEventListener('click', event => {
    if (!event.target.closest('#sidebar, .menu-button')) {
      $('#sidebar').classList.remove('open');
      $('.menu-button').setAttribute('aria-expanded', 'false');
    }
  });
  $$('.copy-code').forEach(button => button.addEventListener('click', async () => {
    const block = button.closest('.code-box').querySelector('pre');
    const lines = [...block.querySelectorAll('.code-line')];
    const value = lines.length ? lines.map(line => line.lastElementChild.textContent).join('\n') : block.textContent;
    try {
      if (!navigator.clipboard) throw Error('Clipboard unavailable');
      await navigator.clipboard.writeText(value);
      toast('Code copied.');
    } catch {
      const field = document.createElement('textarea');
      field.value = value; field.style.position = 'fixed'; field.style.left = '-9999px'; document.body.append(field); field.select();
      const copied = document.execCommand('copy'); field.remove(); button.focus({preventScroll: true});
      toast(copied ? 'Code copied.' : 'Select the code and use your device’s copy command.');
    }
  }));
  let traceIndex = 0;
  $$('[data-foundation-check]').forEach(form => form.addEventListener('submit', event => {
    event.preventDefault();
    const step = lesson.foundation.steps.find(s => s.id === form.dataset.foundationCheck);
    const selected = form.querySelector('input:checked');
    const target = $(`#foundation-feedback-${step.id}`);
    if (!selected) { feedback(target, 'Choose an answer first. You can reread this step before trying.', false); return; }
    const index = Number(selected.value);
    feedback(target, step.question.feedback[index], index === step.question.answer);
  }));
  let modelScore = 0;
  $('#score-add').addEventListener('click', () => {
    const old = modelScore;
    if (old >= 20) return;
    modelScore = old + 1;
    $('#score-value').textContent = modelScore;
    $('#score-explanation').textContent = `Read the old score: ${old}. Calculate ${old} + 1 = ${modelScore}. Store ${modelScore} back in score.`;
    $('#score-add').disabled = modelScore === 20;
  });
  $('#score-reset').addEventListener('click', () => {
    modelScore = 0;
    $('#score-value').textContent = '0';
    $('#score-explanation').textContent = 'Restart: score = 0 stores 0. Predict the next value, then award a point.';
    $('#score-add').disabled = false;
  });
  $$('.foundation-reference').forEach(details => details.addEventListener('toggle', () => {
    if (details.open) { state.assistance = true; save(); }
  }));
  function renderTrace() {
    const step = lesson.trace[traceIndex];
    $$('#trace-code .code-line').forEach(line => line.classList.toggle('active-line', Number(line.dataset.line) === step.line));
    $$('[data-variable]').forEach(element => { element.textContent = Object.hasOwn(step.values, element.dataset.variable) ? step.values[element.dataset.variable] : '—'; });
    $('#trace-output').textContent = step.output || '—';
    $('#trace-explanation').textContent = step.explanation;
    $('#trace-count').textContent = traceIndex ? `Statement ${traceIndex} of ${lesson.trace.length - 1}` : 'Before execution';
    $('#trace-back').disabled = traceIndex === 0;
    $('#trace-next').disabled = traceIndex === lesson.trace.length - 1;
    $('#trace-reset').disabled = traceIndex === 0;
  }
  $('#trace-next').addEventListener('click', () => { traceIndex = Math.min(traceIndex + 1, lesson.trace.length - 1); renderTrace(); });
  $('#trace-back').addEventListener('click', () => { traceIndex = Math.max(traceIndex - 1, 0); renderTrace(); });
  $('#trace-reset').addEventListener('click', () => { traceIndex = 0; renderTrace(); });
  $('#prediction-form').addEventListener('submit', event => {
    event.preventDefault();
    const answer = $('#prediction').value.trim();
    const correct = /^5(?:\.0+)?$/.test(answer);
    state.predictionCorrect = state.predictionCorrect || correct;
    feedback($('#prediction-feedback'), correct ? 'Yes: 5. The calculation stored 8 - 3 before availableBooks changed. Step through the code to explain why.' : 'Trace when remainingBooks receives its value. That assignment runs before availableBooks changes to 10; it is not a live formula.', correct);
    save();
  });
  $('#guided-form').addEventListener('submit', event => {
    event.preventDefault();
    const value = $('#guided-answer').value.replace(/\s/g, '');
    const correct = value === 'totalPages-pagesRead' || value === '(totalPages-pagesRead)';
    state.guidedCorrect = state.guidedCorrect || correct;
    feedback($('#guided-feedback'), correct ? 'Correct. 12 - 4 stores 8, and the expression adapts when the starting values change.' : value === '8' ? '8 is this example’s result. Use both variable names and subtraction so the calculation works for other starting values.' : 'Use totalPages minus pagesRead, with those exact names. Supply only the expression to the right of the equals sign.', correct);
    save();
  });
  const hintIndices = {};
  $$('[data-hint]').forEach(button => button.addEventListener('click', () => {
    const id = button.dataset.hint;
    const section = lesson.sections.find(s => s.id === id);
    const next = Math.min(hintIndices[id] || 0, section.hints.length - 1);
    $(`#${id}-hint`).textContent = `Hint ${next + 1}: ${section.hints[next]}`;
    hintIndices[id] = next + 1;
    button.textContent = next === section.hints.length - 1 ? 'All hints shown' : 'Show the next hint';
    button.disabled = next === section.hints.length - 1;
    state.assistance = true;
    save();
  }));
  $('#reference-solution').addEventListener('toggle', () => { if ($('#reference-solution').open) { state.assistance = true; save(); } });
  $('#quiz-form').addEventListener('submit', event => {
    event.preventDefault();
    let score = 0, answered = 0;
    lesson.questions.forEach(q => {
      const selected = $(`input[name="${q.id}"]:checked`);
      const element = $(`[data-feedback="${q.id}"]`);
      if (!selected) { feedback(element, 'Choose an answer, then test your reasoning.', false); return; }
      answered++;
      const index = Number(selected.value), correct = index === q.answer;
      score += Number(correct);
      feedback(element, q.feedback[index], correct);
    });
    if (answered === lesson.questions.length) {
      state.quiz = score;
      feedback($('#quiz-result'), `${score} of ${lesson.questions.length} correct. ${score === lesson.questions.length ? 'Now explain the answers without looking and try the Java task.' : 'Read the feedback, trace the values, then try again.'}`, score === lesson.questions.length);
      save();
    } else feedback($('#quiz-result'), 'Please answer all three questions. Your result has not been saved yet.', false);
  });
  $('#complete-form').addEventListener('submit', event => {
    event.preventDefault();
    state.checks = $$('#complete-form input').map(input => input.checked);
    if (!state.checks.every(Boolean)) return;
    if (!state.completedAt) state.completedAt = new Date().toISOString();
    save();
    toast('Completion saved. Your review dates are ready.');
  });
  function startOfDay(date) { const result = new Date(date); result.setHours(0, 0, 0, 0); return result; }
  function dueDates(progress = state) {
    if (!progress.completedAt) return [];
    return [1, 7, 30].map(offset => {
      const date = startOfDay(progress.completedAt);
      date.setDate(date.getDate() + offset);
      return {offset, date};
    });
  }
  function reviewStatuses(progress = state) {
    const dates = dueDates(progress).map(entry => ({...entry, attempt: null}));
    // A retry can repair a missed review; one attempt never completes a future slot.
    [...progress.reviewHistory].sort((a,b) => Date.parse(a.at) - Date.parse(b.at)).forEach(attempt => {
      const slot = dates.find(entry => new Date(attempt.at) >= entry.date && !entry.attempt?.correct);
      if (slot) slot.attempt = attempt;
    });
    return dates.map(({offset, date, attempt}) => {
      return {offset, date, status: attempt ? (attempt.correct ? 'Attempt recorded' : 'Needs another try') : startOfDay(new Date()) >= date ? 'Ready to review' : 'Upcoming'};
    });
  }
  function renderProgress() {
    const summary = $('#progress-summary');
    summary.replaceChildren();
    const items = [
      [state.completedAt ? '1 of 1' : '0 of 1', 'variables lesson completed'],
      [state.quiz === null ? 'Not attempted' : `${state.quiz} / 3`, 'last practice result'],
      [state.assistance ? 'Hints / solution used' : 'No help recorded', 'assistance in this lesson']
    ];
    items.forEach(([value, label]) => { const span = document.createElement('span'), strong = document.createElement('strong'); strong.textContent = value; span.append(strong, document.createTextNode(label)); summary.append(span); });
    const dates = $('#review-dates'); dates.replaceChildren();
    if (!state.completedAt) { const p = document.createElement('p'); p.textContent = 'No reviews scheduled yet. Finish the lesson and its completion checklist when you are ready.'; dates.append(p); }
    else reviewStatuses().forEach(({offset, date, status}) => {
      const row = document.createElement('div'); row.className = 'review-item';
      const label = document.createElement('span'); label.textContent = `+${offset} day${offset > 1 ? 's' : ''} · ${date.toLocaleDateString(undefined, {day: 'numeric', month: 'short', year: 'numeric'})}`;
      const badge = document.createElement('span'); badge.className = 'status-pill'; badge.textContent = status;
      row.append(label, badge); dates.append(row);
    });
    $$('#complete-form input').forEach((input, i) => { if (state.completedAt) input.checked = state.checks[i]; });
    $('#complete-button').textContent = state.completedAt ? 'Completion saved · keep practising' : 'Complete lesson & schedule review';
    if (state.completedAt) $('#completion-feedback').textContent = 'Your self-reported completion is saved. Review dates are available in Review & progress. Repeating this action will not reset them.';
    planUI.render();
    runtimeUnit.render();
    ideUnit.render();
    arithmeticUnit.render();
    typesUnit.render();
    inputUnit.render();
    booleansUnit.render();
    decisionsUnit.render();
    boundariesUnit.render();
    checkpointUnit.render();
    loopsUnit.render();
    forUnit.render();
    inputLoopUnit.render();
    nestedUnit.render();
    debuggerUnit.render();
    methodsUnit.render();
    consoleUnit.render();
    gitUnit.render();
    choicesUnit.render();
    primitiveUnit.render();
    algorithmsUnit.render();
    sharingUnit.render();
    gateUnit.render();
  }
  $('#review-form').addEventListener('submit', event => {
    event.preventDefault();
    const answer = $('#review-answer').value.replace(/\s/g, '');
    const correct = answer === lesson.review.answer;
    state.reviewHistory.push({at: new Date().toISOString(), correct});
    state.reviewHistory = state.reviewHistory.slice(-100);
    feedback($('#review-feedback'), correct ? `Correct: ${lesson.review.explanation} Your attempt is recorded; early practice does not complete future reviews.` : 'Track loose separately from packed. The first print reads an earlier result; the second follows a new calculation. Your attempt is recorded so you can retry.', correct);
    save();
  });
  $('#export-progress').addEventListener('click', () => {
    const blob = new Blob([JSON.stringify(state, null, 2)], {type: 'application/json'});
    const url = URL.createObjectURL(blob), link = document.createElement('a');
    link.href = url; link.download = 'java-marathon-progress.json'; document.body.append(link); link.click(); link.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
    toast('Progress backup exported. Keep it somewhere safe.');
  });
  let pendingImport;
  $('#import-progress').addEventListener('change', async event => {
    const file = event.target.files[0]; if (!file) return;
    pendingImport = undefined; $('#import-preview').hidden = true;
    try {
      if (file.size > 2000000) throw Error('This file is too large to be a progress backup.');
      pendingImport = validate(JSON.parse(await file.text()));
      $('#import-description').textContent = `How Java runs: ${pendingImport.runtime.completedAt ? 'completed' : 'incomplete'}. IntelliJ and debugger: ${pendingImport.ide.completedAt ? 'completed' : 'incomplete'}. Variables: ${pendingImport.completedAt ? 'completed' : 'incomplete'}. Arithmetic: ${pendingImport.arithmetic.completedAt ? 'completed' : 'incomplete'}. Types: ${pendingImport.types.completedAt ? 'completed' : 'incomplete'}. Input: ${pendingImport.input.completedAt ? 'completed' : 'incomplete'}. Comparisons: ${pendingImport.booleans.completedAt ? 'completed' : 'incomplete'}. Decisions: ${pendingImport.decisions.completedAt ? 'completed' : 'incomplete'}. Debugging: ${pendingImport.boundaries.completedAt ? 'completed' : 'incomplete'}. Checkpoint: ${pendingImport.checkpoint.completedAt ? 'completed' : 'incomplete'}. While loops: ${pendingImport.loops.completedAt ? 'completed' : 'incomplete'}. For loops: ${pendingImport.forLoops.completedAt ? 'completed' : 'incomplete'}. Input loops: ${pendingImport.inputLoops.completedAt ? 'completed' : 'incomplete'}. Nested loops: ${pendingImport.nestedLoops.completedAt ? 'completed' : 'incomplete'}. Debugger: ${pendingImport.debugger.completedAt ? 'completed' : 'incomplete'}. Methods: ${pendingImport.methods.completedAt ? 'completed' : 'incomplete'}. Console project: ${pendingImport.consoleIntegration.completedAt ? 'completed' : 'incomplete'}. Local Git: ${pendingImport.git.completedAt ? 'completed' : 'incomplete'}. Updates and choices: ${pendingImport.choices.completedAt ? 'completed' : 'incomplete'}. Primitives and output: ${pendingImport.primitiveOutput.completedAt ? 'completed' : 'incomplete'}. Algorithm practice: ${pendingImport.algorithmPractice.completedAt ? 'completed' : 'incomplete'}. Git remote sharing: ${pendingImport.gitSharing.completedAt ? 'completed' : 'incomplete'}. Full gate study: ${pendingImport.block1Gate.completedAt ? 'completed' : 'incomplete'}. Importing replaces progress for all ${course.units.filter(unit => unit.route && !['setup', 'output'].includes(unit.id)).length} units in this browser. Lessons missing from an older backup are restored as not completed.`;
      $('#import-description').textContent += ` Mission evidence: ${Object.keys(pendingImport.missions).length} saved records; ${Object.values(pendingImport.missions).filter(m => m.completedAt).length} practice missions recorded. An older backup without missions clears current mission notes.`;
      $('#import-preview').hidden = false;
      feedback($('#import-feedback'), 'Backup checked. Confirm below to replace local progress.');
    } catch (error) { feedback($('#import-feedback'), error instanceof SyntaxError ? 'This file is not valid JSON. Choose an exported progress backup.' : error.message, false); }
    event.target.value = '';
  });
  $('#confirm-import').addEventListener('click', () => {
    if (!pendingImport) return;
    state = pendingImport; pendingImport = undefined;
    $$('#complete-form input').forEach((input, i) => { input.checked = state.checks[i]; });
    $('#completion-feedback').textContent = '';
    planUI.render();
    runtimeUnit.restore();
    ideUnit.restore();
    arithmeticUnit.restore();
    typesUnit.restore();
    inputUnit.restore();
    booleansUnit.restore();
    decisionsUnit.restore();
    boundariesUnit.restore();
    checkpointUnit.restore();
    loopsUnit.restore();
    forUnit.restore();
    inputLoopUnit.restore();
    nestedUnit.restore();
    debuggerUnit.restore();
    methodsUnit.restore();
    consoleUnit.restore();
    gitUnit.restore();
    choicesUnit.restore();
    primitiveUnit.restore();
    algorithmsUnit.restore();
    sharingUnit.restore();
    gateUnit.restore();
    missionUI.restore();
    save(); $('#import-preview').hidden = true;
    feedback($('#import-feedback'), 'Backup imported. Local progress has been replaced.', true);
  });
  $('#cancel-import').addEventListener('click', () => { pendingImport = undefined; $('#import-preview').hidden = true; feedback($('#import-feedback'), 'Import cancelled. Local progress is unchanged.'); });
  const dialog = $('#search-dialog');
  function search() {
    const query = $('#lesson-search').value.trim().toLowerCase();
    const results = $('#search-results'); results.replaceChildren();
    const matches = course.units.filter(unit => `${unit.title} ${unit.description || ''}`.toLowerCase().includes(query));
    matches.forEach(unit => {
      const row = document.createElement(unit.route ? 'a' : 'div');
      row.textContent = `${unit.number} · ${unit.title}`;
      const status = document.createElement('span'); status.textContent = unit.status; row.append(status);
      if (unit.route) { row.href = `#${unit.route}`; row.addEventListener('click', () => dialog.close()); }
      results.append(row);
    });
    if (!matches.length) { const message = document.createElement('p'); message.textContent = 'No matching lesson. Try “variables” or “output”.'; results.append(message); }
  }
  function openSearch() { dialog.showModal(); search(); $('#lesson-search').focus(); }
  $('#open-search').addEventListener('click', openSearch);
  $('#close-search').addEventListener('click', () => dialog.close());
  $('#lesson-search').addEventListener('input', search);
  document.addEventListener('keydown', event => {
    if (event.key === '/' && !event.ctrlKey && !event.metaKey && !event.altKey && !event.target.closest('input,textarea,[contenteditable=true]') && !dialog.open) { event.preventDefault(); openSearch(); }
  });
  renderTrace(); navigate();
})();
