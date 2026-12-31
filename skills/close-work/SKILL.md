---
name: close-work
description: "Close a task: bring its documents to their final state (design doc reworded or incorporated, test and operations notes moved, plan left uncommitted), then after your go-ahead commit, merge the base branch in as update-from-main does, push, create or update the pull requests and write the changelog entry, also into the parent story, task and epic. Run it again after later changes to update the pull requests and the changelog."
argument-hint: "[plan | design doc | task key] [instructions, e.g. \"changelog only\"]"
disable-model-invocation: true
---

# Close work

The closing step of a task, run after the last phase and its review. It finalizes the
documents and then ships the task: commits, pull requests and the changelog entry.

This is the one skill of the method that commits and pushes. It does so only after the user
has seen what will be committed and has said go ahead.

## Arguments

All are optional and may come in any order.

- **Plan, design doc or task key.** Without one, the current task is used.
- **Instructions** that narrow the run, in plain words: for example "changelog only",
  "no changelog", "documents only", or what becomes of the design doc.

## Reads

- The plan, the proposed design doc, and the existing documents the change affects.
- The git state of every repository of the task, and the pull requests that already exist for
  the task branch.
- The tracker issue, when there is a task key.

## Writes

Documents:

- The proposed design doc: reworded as a current design and renamed without the task key,
  with every reference to it in every repository updated, or incorporated into the existing
  documents and removed. The user chooses.
- The proposed product design doc, when the task has one: the same choice.
- Deployment and operations notes: moved from the plan into the current-state documents. The
  test documentation is already in the design doc and moves with it.
- Other documents the change affects, including agent instruction files.

Git and tracker, only after the user's go-ahead:

- Commits in every repository of the task: the staged changes, the unstaged files you confirm,
  such as the latest work, and the document changes, never the plan.
- After those commits, a merge of the local base branch into each task branch, done as
  `update-from-main` does it: conflicts resolved, and the work and its documents adapted where
  the incoming changes require it. Committed only after its own confirmation.
- A push of each task branch. It never force-pushes or rewrites history.
- A pull request per repository: created, or updated when one exists and its title or
  description no longer matches. Pull requests of the same task link to each other.
- The changelog entry of the task in the tracker, merged into the changelog of its parent
  issues and epic.

The plan stays on disk, uncommitted and out of the pull requests, for the user to copy, move
or delete. Only its progress notes change: they record the closing documents while these are
written, and after the commit they no longer list the latest work.

## Stops

- To ask what becomes of the proposed design doc.
- Before any git action. It shows, per repository, what will be committed, the commit message
  and the pull request title, and waits. It warns about every unstaged or untracked file, says
  where it comes from or asks, and stages only what you confirm.
- After merging the base branch and before committing the merge, with the report of
  `update-from-main`, and wherever that skill stops. Without incoming commits there is no
  merge and no stop.
- At the end, with the pull request links and the changelog text.

## Running it again

On a task that is already closed, or one that never had a plan or a design doc, it skips the
document part and does the git and tracker part. A plan left from an earlier run stays
untouched and uncommitted.

## Next

`/review-implementation comments`, when comments or failed checks come back on the pull
requests. Run `/close-work` again when later changes need to reach them.

## Procedure

Paths are relative to this skill's directory. Open these files with the file-reading tool;
the shell may not be allowed to reach them. Read these first:

- [../sdlc-method/workspace.md](../sdlc-method/workspace.md): the layout, the task, the
  tracker, the repository's own rules, where documents live;
- [../sdlc-method/git.md](../sdlc-method/git.md): the git rules. This skill is the exception
  they name, within the limits below;
- [../sdlc-method/documents.md](../sdlc-method/documents.md): the kinds of document and
  the layers;
- [../sdlc-method/writing.md](../sdlc-method/writing.md): how the text is written, for a
  reader who comes from other work.

Read [references/pull-requests.md](references/pull-requests.md) when you reach step 8, and
[references/changelog.md](references/changelog.md) when you reach step 9.

### 1. Find out which run this is

Find the layout and the task, then the plan and the design doc (workspace.md, section 5).
Note the git state of each repository (git.md, section 2), and the record of the latest work
(git.md, section 3): the progress notes of the plan, or, without a plan, section 6.3 of the
product design doc. Note it now, because step 4 rewrites that document.

| What exists | Do |
|---|---|
| The progress notes say "In progress" for the closing documents | An earlier run was cut off at step 4: finish it, then go on with step 5. |
| A plan with phases that are not "Done", a record of the latest work that says "In progress", a plan without an implementation review, or a proposed design doc without a plan | Say what is open, ask whether to close anyway, and stop. |
| A plan that is implemented and reviewed, and a proposed design doc | The whole run: steps 2 to 10. |
| No proposed design doc, with or without a plan left from an earlier run | The documents are final, or the task never had any. Skip to step 5. |
| A merge of the base branch in progress, left by an earlier run at step 7 | Report it as step 5 of `update-from-main` does, and commit it after confirmation (step 7, item 2); then go on with item 3. |

The instructions of the invocation narrow the run: "documents only" ends after step 4,
"changelog only" does step 9 alone, "no changelog" leaves step 9 out.

### 2. Ask what becomes of the proposed design doc

Unless the invocation says it, ask and stop, with the question put as
[stops.md](../sdlc-method/stops.md), section 3 says. Give a recommendation:

- **Reword it as a current design.** It stays a document of its own. This fits a new
  component or capability that the existing documents do not describe.
- **Incorporate it** into the existing documents of the system, and remove it. This fits a
  change to something that already has its documents, such as a fix or an extension.

### 3. Keep the plan out of git

The plan is never committed and never part of a pull request: when the work is closed, it is
the one file left uncommitted, and the user decides what happens to it. Look whether it is
already in git (`git ls-files -- <plan>`, `git diff --cached --name-only -- <plan>`, and
`git log --oneline <base>..HEAD -- <plan>`):

- **Untracked:** leave it as it is.
- **Staged:** it will be unstaged at step 7 and left on disk.
- **Committed on the task branch:** it would reach the pull request. Say so in the message of
  step 6 and recommend removing it from the branch in the closing commit, keeping the file on
  disk. Do it only with the go-ahead.

### 4. Bring the documents to their final state

The design doc must have no open questions. When it has, stop and ask.

When there is a plan, record the changes of this step in its progress notes as a change to
finished work, an "In progress" entry for the closing documents that becomes "Last work" at
the end of the step (git.md, section 3).

**When the doc is reworded as a current design:**

- The first line becomes the "Current design" line, and the status table becomes the one of a
  current design: no level table, no "Checked against the code" row and no date.
- Reword the document to describe what is. Remove "will", the phases, and every reference to
  the plan, the task's steps or the history of the work. The document must stand alone.
- Section 2 becomes "Purpose and requirements": what the component is for and what it must
  do. The analysis of a defect that is now fixed shrinks to what a later reader needs.
- Keep the level of detail. Closing rewords the document; it does not shorten it.
- Keep sections 5 and 8. The boundaries and the reasons for decisions cannot be read from the
  code.
- Fill section 7 from sections 4 and 5 of the plan, with what stays true after release: how
  to run it locally, configuration, feature flags, the order of deployment, how to roll back.
- Fill section 11, the code map, from the code.
- Check section 6 and Appendix A against the test code: every test that is listed exists.
- Rename the file without the task key: `<short-name>.md`, in the same directory.

**When the doc is incorporated:**

- Move each part to where it belongs in the existing documents: overview-level content into
  their overviews, detail into their detail sections, and boundaries, decisions, tests and
  operations notes into the matching sections. Follow the layering rules (documents.md,
  section 4): do not paste detail into a short section.
- Keep a content map for the message of step 6: where each section of the proposed doc went.
- Delete the proposed doc.

**In both cases:**

- Find every reference to the old file name, in every repository of the task: search for the
  name with and without the extension, in documents, READMEs,
  indexes, instruction files, code comments and scripts. Change each one to the new name; for
  a doc that was incorporated, to the document that now holds the content, or remove the
  reference. Do the same for the plan: no committed file refers to it, because it will not be
  in the pull request. Do not edit a file whose bytes matter at run time, such as an applied
  migration ([existing-work.md](../sdlc-method/existing-work.md), section 1); list the
  reference in the message of step 6 instead.
- Check what you write about the code against the code.
- Treat a proposed product design doc of the task the same way, by the same choice, among
  the product documents. Its prototype and handoff sections shrink to where the screens live
  in the code.
- Update the other documents the change affects: API and database documents, READMEs,
  indexes of design docs, operating guides, changelog files that a repository keeps.
- When the work created a rule that agents should follow from now on, propose the exact text
  for the repository's instruction files in the message of step 6. Add it only when the user
  agrees.
- Move what must outlive the plan and is not in a document yet. Name still-open items of the
  plan, such as deferred work or known unrelated failures, in the message of step 6.
- Leave the plan where it is, and change only its progress notes.

Leave all of these changes unstaged. Delete and rename files with plain file operations, not
with `git rm` or `git mv`: nothing is staged before the go-ahead.

### 5. Prepare the git part

Per repository of the task, work out:

- **The commits.** One commit: the staged changes, the latest work and the closing changes,
  without the plan. The latest work is every unstaged or untracked file that the "Last work"
  entry noted in step 1, or the closing entry of a run that was cut off, does not list under
  "Not this work": no later step has staged it. A repository with nothing to commit gets no
  commit.
- **The commit messages,** in the repository's convention (git.md, section 1).
- **Unstaged files.** Warn about every unstaged or untracked file of the task's repositories,
  the plan aside, in groups by where it comes from, and say what you propose for each group:
  - the latest work and the closing changes of this run: include them;
  - half done, when the record says "In progress": the files it does not list under "Not this
    work"; finish the work first; recommend against including them;
  - unknown, those listed under "Not this work", and all of them when the record says "None.":
    say what you can tell from the content, ask where the files come from, and recommend
    staging those that do the work of the task, such as work done before the record was kept.

  Name the secrets, local environment files, build output and scratch files among them, and
  propose to leave them out. With many files, give a count per folder, and name one by one
  only those of unknown origin.
- **The pull request:** whether one exists for the task branch, and the title it will get
  (references/pull-requests.md).

Draft the changelog entry (references/changelog.md), unless the run leaves the changelog out.

### 6. Stop before any git action

Show, per repository: what each commit will contain, as a short list of files or areas; the
unstaged files by group, with what you propose and your questions about them; the
commit messages; the changes that will be left out; the pull request title, and whether the
pull request is created or updated; and how many commits of the base branch will be merged
in after the commit. Then show the changelog entry and the parent issues it will be added
to, the references changed to
the renamed or removed documents, the content map if a doc was incorporated, any text proposed for
instruction files, and the plan: its path, and that it stays uncommitted and out of the pull requests.

Ask for the go-ahead, and stop. A go-ahead covers what this message shows: it includes what you
proposed to include, and nothing you asked about without an answer. When the user
changes something, show the affected part again before you act.

### 7. Commit, merge the base branch, and push

After the go-ahead:

1. In each repository, unstage the plan when it is staged (`git restore --staged <plan>`).
   Make the commit of step 5: the staged changes, and the unstaged files the user confirmed,
   staged by path, a renamed or removed document under its old path too. Look at `git status`
   before you commit, so that no document is committed under both names. Never stage the plan.
   After the commits, set a "Last work" entry in the progress notes to "None.", so that a later
   run does not take newer edits for the latest work.
2. Bring in the base branch, so that the pull requests are checked against the current base
   branch and the work fits what came in. Open
   [../update-from-main/SKILL.md](../update-from-main/SKILL.md) with the file-reading tool and
   follow its procedure. Give it as arguments the design doc in its final place, or the
   documents that took its content, and the plan. The documents are final now, so two of its
   rules change: an adapted document keeps the form step 4 gave it, and the plan stays
   unchanged, with the merge report and the merge commit recording what was adapted. Its
   stops are stops of this run; once the user confirms its report, commit the merges as its
   step 6 says. When it refuses because changes left out at step 6 are still in a working
   tree, push without the merge and say so in the closing message.
3. In each repository, push the task branch with a normal push, setting the upstream when the
   branch is new on the remote.

Never amend, never force-push, never rewrite history. When a push is rejected or the branch
has diverged, stop and report it. A repository without a remote is committed and not pushed;
say so.

### 8. Create or update the pull requests

Follow references/pull-requests.md. Create a pull request where none exists. Update the title
or the description of an existing one only when it no longer matches the changes.

### 9. Write the changelog entry

Follow references/changelog.md: the entry of the task, then its merge into the parent issues
and the epic. Skip this step when the task has no tracker issue, and say so.

### 10. The closing message

- The commits per repository, what the merge of the base branch brought in and changed, or
  why there was none, and what was pushed.
- The pull requests with their links, titles and whether they were created or updated.
- The changelog entry as it was written, the parent issues it was added to, or why it was
  not.
- The plan: its path, left uncommitted and out of the pull requests, for the user to copy,
  move or delete.
- What was left out or skipped: other uncommitted changes, repositories without a remote, a
  tracker that could not be reached.
- What is left for the user: reviews, merging, and manual checks the plan named.
