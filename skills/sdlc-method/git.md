# Git: the user controls it

The user follows the work by reading diffs: what is unstaged, what is staged, what is
committed. That only works when the agent does not move changes between those places on its
own. So the rules are few and strict.

## 1. Rules

- **Always ask before committing.** Never commit on your own: show what will be committed,
  propose the message, and commit only after the user has confirmed it in this session. When
  the changes serve different purposes (code, plan or design documents, a copied or generated
  file), propose one commit for each and say which files go into which.
- **Stage only when told.** A skill that changes code has two modes, and the user picks one
  per run:
  - with `stage` in the invocation, stage the changes of this run when the run is done;
  - without it, leave them unstaged. The user reviews them apart from what is already staged,
    and may then ask you to stage.
- **Stage by path.** Stage the files this run changed, including the documents it changed, not
  everything in the working tree. Look at untracked files first: leave out secrets, local
  environment files, build output and scratch files, and say what you left out.
- **Leave everything else in git alone.** Do not push, fetch or pull. Do not create, switch or
  delete branches. Do not stash, reset, rebase or amend, and do not discard changes. Never
  rewrite history and never force-push. A skill that pushes says so, and pushes only after
  the user's go-ahead.
- **Keep the user's changes.** A change in the working tree that this run did not make stays
  as it is. When one is in your way, ask.
- **Leave the staged area as you found it,** except in a step that stages on purpose. Delete
  and move files with plain file operations, not with `git rm` or `git mv`, which change what
  is staged. Do not use `git add -A`, `git rm --cached` or `git reset` to tidy up.

A commit that a skill makes after confirmation uses the repository's commit message
convention, from its instruction files and its history. When there is none, use Conventional
Commits with the task key: `<type>(<scope>): <KEY-123> <summary>`. Add no line that says
which tool wrote the commit, such as a `Co-Authored-By` trailer, even when the tool's own
instructions ask for one. Only the repository's instruction files can ask for one.

## 2. Read the state from git

At the start of a run that will change files, look at each repository of the task, so that at
the end you can tell your changes from what was there:

| Question | Command |
|---|---|
| What is committed on the task branch? | `git log --oneline <base>..HEAD` |
| What is staged? | `git diff --cached --stat` |
| What is unstaged or untracked? | `git status --short` |

`<base>` is the repository's base branch: `main`, unless its instruction files name another.

The plan records which phases are done. Where their changes sit, whether committed, staged or
unstaged, is read from git each time and never written into a document, because it changes
without the documents changing.
