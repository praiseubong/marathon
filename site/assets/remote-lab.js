window.setupRemoteLab = data => {
  'use strict';
  const $ = key => document.getElementById(`${data.id}-remote-${key}`);
  let author, server, receiver, cached, parents, a, r;
  function ancestor(old, current) {
    while (current) { if (current === old) return true; current = parents.get(current); }
    return false;
  }
  function render(message) {
    for (const [key, value] of Object.entries({author, server, receiver, cached})) $(key).textContent = value;
    $('history').textContent = [...parents].map(([commit, parent]) => `${commit} <- ${parent || '(root)'}`).join('\n');
    $('feedback').textContent = message;
  }
  function reset() {
    author = server = receiver = cached = 'A'; a = r = 0; parents = new Map([['A', null]]);
    render('Baseline A is present everywhere. Predict which column changes after a local commit.');
  }
  $('author-commit').addEventListener('click', () => {
    const commit = ++a === 1 ? 'B' : `B${a}`; parents.set(commit, author); author = commit;
    render('Author committed locally. Server and receiver references are unchanged.');
  });
  $('receiver-commit').addEventListener('click', () => {
    const commit = ++r === 1 ? 'R' : `R${r}`; parents.set(commit, receiver); receiver = commit;
    render('Receiver committed locally. Server and cached origin/main are unchanged.');
  });
  $('author-push').addEventListener('click', () => {
    if (!ancestor(server, author)) return render('Push refused: author does not contain the server history. Inspect and preserve both versions.');
    server = author; render('Author push updated server main. Receiver has not fetched; its references are unchanged.');
  });
  $('receiver-fetch').addEventListener('click', () => {
    cached = server; render('Fetch updated receiver origin/main. Receiver main and working source are unchanged.');
  });
  $('receiver-pull').addEventListener('click', () => {
    cached = server;
    if (ancestor(receiver, server)) { receiver = server; return render('Pull fetched and fast-forwarded receiver main. Recompile the received source in real Git.'); }
    if (ancestor(server, receiver)) return render('Pull fetched; receiver is already ahead and retains its local commits. Push is a separate action.');
    render('Pull --ff-only refused divergence after fetching. Both histories remain; inspect them before integration.');
  });
  $('receiver-push').addEventListener('click', () => {
    if (!ancestor(server, receiver)) return render('Push refused: receiver does not contain the server history. Neither branch was overwritten.');
    server = cached = receiver; render('Receiver push updated server main and its cached reference. Author main is unchanged.');
  });
  $('reset').addEventListener('click', reset);
  reset();
};
