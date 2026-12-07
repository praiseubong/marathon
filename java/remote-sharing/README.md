# Repository sharing practice

Use this starter in a NEW separate folder. It contains no Git history.
Copy these four authored files, including .gitignore, into the author folder.
Do not initialise the downloaded course or an existing project as this exercise.

Compile: javac ShareWelcome.java
Run: java ShareWelcome
Baseline output: Ready to share

Read Unit 22 at #git-sharing for the ordered local rehearsal and GitHub route.
The local rehearsal uses a bare remote.git plus author and receiver clones.
It proves Git command behaviour. It does not complete hosted sharing evidence.
For GitHub create an empty private repository in your own account and use its
HTTPS URL with Git Credential Manager/browser authentication. Commit identity
is distinct from account authentication. Keep credentials out of files/URLs.

Independent tasks:
1. Test/commit/push this baseline and verify the remote main hash.
2. Clone into receiver; compile/run and inspect the same commit.
3. In author add the second output line: Shared changes are commits
   Record prediction/result, inspect named staging, commit and push.
4. In clean receiver fetch/inspect/pull --ff-only; compile/run both lines.
5. In receiver add a Receiver check section to this README with test evidence;
   commit/push it. In clean author fetch/inspect/pull --ff-only and verify it.
6. Record real hosted evidence and a fresh change with references closed.

Do recovery after the original sequence. Stop on errors; read status and both
diffs. Do not force-push or delete .git. Use the supplied recovery instructions.
Keep a separate folder backup including .git; progress export omits source.

Reference documentation (read at the point of need):
https://git-scm.com/docs/git-fetch
https://git-scm.com/docs/git-pull
https://git-scm.com/docs/git-push
https://docs.github.com/en/get-started/getting-started-with-git/about-remote-repositories
https://docs.github.com/en/get-started/git-basics/caching-your-github-credentials-in-git
