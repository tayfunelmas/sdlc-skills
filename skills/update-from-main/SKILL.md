---
name: update-from-main
description: "Merge the local base branch into the task branch of every repository in the workspace, resolve conflicts including clashing identifiers, adapt the current work and its documents to what was merged, stage the result, and wait for your confirmation before committing."
argument-hint: "[design doc, plan or notes that describe the current work]"
disable-model-invocation: true
---

# Update from main

Brings the latest commits of the base branch into the task branch of every repository of the
task, and checks whether the current work must change because of what came in.

## Arguments

- **A design doc, a plan, or notes** that describe the current work. A design doc or plan
  given here is the task's own, and the skill does not search for that document; notes are
  read in addition. Without arguments, the skill finds the task's design doc and plan.

## Reads

- The git state of every repository of the task, and the commits that come in from the base
  branch. The base branch is `main` unless the repository's instruction files name another.
- The design doc and the plan of the task, and the tracker issue.
- The instruction files as they are after the merge, since new rules may apply.

## Writes

- A merge of the local base branch into each task branch, not committed.
- Conflict resolutions, including clashes git does not flag: migration versions, test and
  fixture identifiers, other unique identifiers, lock files and generated files.
- Changes to the current work that the merge makes necessary: code, tests, design doc, plan.
- All of it staged. Invoking this skill is the instruction to stage.
- Merge commits, only after the user's confirmation. It never pushes, fetches or pulls.

## Stops

- Before merging anything, when any repository of the task has uncommitted or untracked
  changes other than the plan, or an operation in progress. It refuses and names them, so that the only changes
  it stages are its own; it never stashes, resets or discards.
- Before committing, with a report per repository: what came in, each conflict and its
  resolution, what was adapted and why, and the checks that were run.
- When adapting the work would change the design or the scope of the task. It describes the
  options and asks.

## Next

Nothing. Continue with the step the task was at.

## Procedure

Paths are relative to this skill's directory. Open these files with the file-reading tool;
the shell may not be allowed to reach them. Read these first:

- [../sdlc-method/workspace.md](../sdlc-method/workspace.md): the layout, the task, the
  tracker, the repository's own rules, where documents live;
- [../sdlc-method/git.md](../sdlc-method/git.md): the git rules. This skill stages and, after
  confirmation, commits the merge; the other rules hold;
- [../sdlc-method/implementing.md](../sdlc-method/implementing.md): the rules for changing
  code, for step 4.

### 1. Find the repositories

Find the layout and the task (workspace.md, sections 1 and 2). For each repository of the
task, read the current branch. Leave out a repository that is on its base branch or has a
detached HEAD, and say so in the report.

In a task directory the worktrees share their branches with the main checkouts, so the local
base branch can be merged directly in each worktree.

### 2. Check each repository and learn the current work

- The working tree is clean (`git status --porcelain` is empty), and no merge, rebase or
  cherry-pick is in progress. The task's plan is the one exception: the skills write it as
  they go, and it is often untracked. Check every repository before merging any. When one is not
  clean, refuse: merge nothing, list each such repository with its changes, and ask the user
  to commit or remove them and invoke the skill again. Otherwise the user's changes would be
  staged and committed with the merge. Do not stash, reset or discard: a stash is shared with
  other worktrees and sessions.
- Do not fetch or pull, and do not touch the main checkouts. Merge the local base branch as
  it is. For the user's information, report when the local base branch is behind its remote
  (`git rev-list --count <base>..origin/<base>`, with the refs that are already there).
- Record, before merging:
  - the old merge base: `git merge-base HEAD <base>`;
  - the branch's own work since then: `git log --oneline <old base>..HEAD`, with its diffstat;
  - what comes in: `git log --oneline --no-merges <old base>..<base>`, with its diffstat.
- When nothing comes in, the repository is up to date. Skip its merge, but keep it in step 4
  when it has work on the branch.

Then, before merging, understand the current work. It tells you what the branch's side of a
conflict is for, and which incoming changes matter to it. Take it from:

- the design doc and the plan, as given in the arguments or found (workspace.md, section 5),
  and the notes of the invocation;
- the branch's commits recorded above, in every repository;
- the tracker issue (workspace.md, section 3).

### 3. Merge and resolve

Run `git merge --no-ff --no-commit <base>` in each repository with incoming commits. The
merge stays uncommitted even when it is clean, so that the user confirms every merge commit.
When git refuses to merge because of the plan, stop and report it; do not move or stash the
plan.

**Conflicts git reports.** Resolve each by understanding both sides: read the incoming
commits that touched the file, the branch's commits that touched it, and what the design doc
and the plan say that part of the work is for. Produce a result that keeps the intent of
both. Do not take one side wholesale for a file that really changed on both.

**Clashes git does not report.** The base branch is shared and may already be released, so
when an identifier collides, the branch's side moves.

- **Versioned database migrations,** for example with Flyway. Compare the versions the branch
  added with those that came in. When a version exists twice, or a branch migration is now
  numbered below an incoming one, renumber the branch's migrations above the highest version
  on the base branch with `git mv`. Keep their order and the repository's naming rule, update
  everything that refers to the old version, and run the repository's migration checks if it
  has any.
- **Test and fixture identifiers.** When tests, fixtures, seed data or expected-output files
  added on the branch use an identifier that the base branch now uses too, give the branch's
  items new ones and update every reference.
- **Other unique identifiers:** enum values, error codes, message and event names,
  translation keys, permission names, routes, configuration keys, ports. The same rule
  applies.
- **Lock files and generated files.** Do not merge them by hand. Take the base branch's
  version and regenerate with the project's tool, so that the branch's own dependency changes
  are included.
- **Code that builds on each side but not together.** Something renamed, removed or changed
  on the base branch that the branch's code still uses, or the reverse. Search the branch's
  new code for every name the incoming changes renamed or removed.

Keep a list of every conflict and clash: the file, what each side did, and how you resolved
it. It goes into the report.

### 4. Check whether the current work must change

A merge can leave the branch's work building and still wrong: based on something the base
branch has since changed.

Against the current work learned in step 2, understand what came in from the incoming
commits: their subjects, the task keys they name, and their diffs in the areas the branch
touches. Read the instruction files as they are after the merge; a new rule may apply to the
branch's work.

Look for overlap:

- incoming changes to the modules, flows, contracts, schemas or configuration that the branch
  changes or relies on;
- new conventions or shared helpers that the branch should now follow or use;
- incoming work that makes part of the branch obsolete, duplicates it, or conflicts with its
  design;
- sections of the design doc or the plan that describe behaviour the base branch has changed.

Where the current work must change, change it: code, tests, the design doc, the plan. Keep
the changes small and inside the task. Record in section 6 of the plan what changed and which
incoming change caused it. When a change would alter the design or the scope of the task, or
the right choice is not clear, do not guess: describe the options and ask.

Then check what changed with the narrowest checks that mean something: build the affected
modules, run the tests of the areas you touched, and run the migration checks when migrations
moved. Report failures with their output, and fix those the merge caused.

### 5. Stage, report and wait

1. In each repository, look at `git status` and stage the merge result and your changes. Look
   at untracked files first, and leave out secrets, local environment files, build output,
   scratch files and an untracked plan.
2. Make sure no conflict markers are left: `git diff --cached --check`, and a search for
   `<<<<<<<` and `>>>>>>>`.
3. Report, per repository:
   - what came in: the number of commits and their subjects or task keys, and whether the
     local base branch is behind its remote;
   - each conflict: the file, what each side changed, the resolution;
   - each clash that git did not report and what you renamed or renumbered, old to new;
   - what you changed in the current work and which incoming change made it necessary, or
     that nothing had to change and why;
   - the checks you ran and their results;
   - open questions, and anything left undone.
4. Show `git status` and `git diff --cached --stat` per repository. Then stop and wait for the
   user's confirmation. Do not commit.

### 6. Commit after confirmation

In each repository with a merge in progress, commit with a message in the style of the
repository's history, for example `Merge main (<incoming task keys or a short summary>) into
<branch>`, and a short body that lists the conflict resolutions and the changes to the work.
Do not push.
