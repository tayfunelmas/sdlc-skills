# Git: the user controls it

The user follows the work by reading diffs: what is unstaged, what is staged, what is
committed. That only works when the agent moves changes between those places in one
predictable way and no other. So the rules are few and strict.

## 1. Rules

- **Always ask before committing.** Never commit on your own: show what will be committed,
  propose the message, and commit only after the user has confirmed it in this session. When
  the changes serve different purposes (code, design documents, a copied or generated
  file), propose one commit for each and say which files go into which.
- **Stage the earlier work when new work starts.** A run leaves what it changes unstaged, so
  that the user can read the latest work apart from the rest. The run that starts the next
  piece of work, such as a phase, a slice or the fixes of a review, first stages the latest
  one, by its record (section 3). Starting the next piece is the user's sign to go on, so do
  not ask.
- **Stage the latest work as a whole, less what is not part of it.** Look at `git status` first,
  then `git add -A -- . ':(exclude)<path>'`, with one exclusion for each file the record lists
  as not this work, for the plan, and for each secret, local environment file, build output or
  scratch file; say what you left out. Exclude only paths that `git status` shows: naming an
  ignored file makes the command fail. The plan is never staged: it is never committed, and a
  staged plan blocks a merge. Elsewhere, name each file you stage.
- **Leave everything else in git alone.** Do not push, fetch or pull. Do not create, switch or
  delete branches. Do not stash, reset, rebase or amend, and do not discard changes. Never
  rewrite history and never force-push. A skill that pushes says so, and pushes only after
  the user's go-ahead.
- **Keep the user's changes.** A change in the working tree that this run did not make stays
  as it is. When one is in your way, ask.
- **Leave the staged area as you found it,** except in a step that stages on purpose. Delete
  and move files with plain file operations, not with `git rm` or `git mv`, which change what
  is staged. Do not use `git rm --cached` or `git reset` to tidy up.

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

The plan records which phases are done, and the record below holds the latest work. Where changes
sit, whether committed, staged or unstaged, is read from git each time and never written into
a document, because it changes without the documents changing.

## 3. The record of the latest work

The progress notes of the plan, or section 6.3 of a product design doc, hold one entry about
the latest work. It tells the next run, and the user, what is finished and what a run that was
cut off left half done. It does not list the files of the work, which can be hundreds: every
unstaged or untracked file belongs to the latest work, except the plan and the files the entry
lists as not part of it.

| Entry | Meaning |
|---|---|
| "In progress" | What is being done. A phase, a slice, the fixes of a review, and a change that answers or feedback make to finished work each have this entry before their first edit. The unstaged files are half done. |
| "Last work" | The latest work, now finished. The unstaged files are its changes. |
| "None." | Nothing to stage: before the first work, and once a commit or a handover has taken it. |

An entry has this shape; the progress notes of a phase add the lines of the plan's skeleton:

```markdown
**In progress:** <what is being done>, <date>

- **Now:** <what is being done at this moment>
- **Not this work:** <unstaged files that are not part of it, per repository, or "none">

**Last work:** <what was done>, <date>

- **Not this work:** <the same list>
```

- **Not this work.** When you write an entry for new work, or where the record said "None.",
  list the files that are still unstaged or untracked, the plan and the task's documents
  aside. They are the user's or someone else's. A whole folder can be one line when nothing in
  it belongs to the work. When the work has to change a listed file, ask first, and take it off
  the list.
- **New work** stages the latest work of "Last work" (section 1). With "None.", or no entry,
  it stages nothing, and lists what is unstaged as not this work.
- **Half-done work** is never staged or committed, unless the user asks for it. A run that
  resumes it stages nothing. A run that finds the half-done fixes of a review, or a half-done
  change to finished work, does not start other work: it says what is half done and stops,
  unless its skill says how to finish it.
- **A change to finished work** turns "Last work" back into "In progress", keeps the list, and
  stages nothing. When it is done and checked, the entry is "Last work" again.
- **While a phase or a slice is in progress,** every other change to the code goes into its
  entry: say it under "Now".
