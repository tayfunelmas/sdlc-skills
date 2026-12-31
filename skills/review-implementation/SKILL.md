---
name: review-implementation
description: "Review implemented code together with its design doc and plan, for the whole work or for selected phases, capped by a severity bar and by the boundaries the design records. Fixes findings at or above the bar, each with a test, and simple ones below it, and lists the rest. Also handles the comments and failed checks of the task's pull requests."
argument-hint: "[plan | design doc] [phases=A-B | comments] [bar=low|medium|high|critical] [rounds=N] [focus | intent]"
disable-model-invocation: true
---

# Review implementation

The last step of the implementation phase. It reviews the code and the documents together,
against what the design set out to do, and it ends: it fixes what matters or is simple,
lists the rest, and stops.

## Arguments

All are optional and may come in any order.

- **Plan or design doc:** its path. Without one, the documents of the current task are used.
- **`phases=A-B`:** the phases to review. The default is every implemented phase.
- **`comments`:** review what came back on the open pull requests of the task, the comments and
  the failed checks, instead of the whole work.
- **`bar=`** the lowest severity that always gets fixed: `low`, `medium`, `high` or
  `critical`. The default is `medium`.
- **`rounds=N`:** the most review rounds to run. The default is 2: one full review, then one
  check of the fixes.
- **Focus:** a part or a concern to look at first.
- **Intent:** for a change that has no design doc, what it is meant to do and which decisions
  are settled. The review measures the code against that.
- On a later run: **answers** to the review's questions, or a request to fix a finding that
  was left below the bar, for example "fix F4". After a run with `comments`: which of the
  drafted replies to post.

## Reads

- The design doc and the plan, with the boundaries the design records and the findings of
  earlier reviews in section 9 of the plan.
- The changes of the selected phases in every repository: committed on the task branch,
  staged and unstaged.
- The tests and the test documentation.
- The running change, by the steps of section 4 of the plan, where the session can run them.
- With `comments`: the open pull requests of the task, their comments and their failed checks.

## Writes

- Fixes for findings at or above the bar, and for simple ones below it: code, a test that fails
  without the fix, and the documents the fix affects.
- A finding that needs the user's decision becomes a question, not a fix.
- Every finding in section 9 of the plan, before the first fix: the fixed ones with their
  fixes, and those turned into questions, declined or left below the bar. A later review
  builds on that record.
- The review result in the plan's status: date, bar and scope.
- The entry of its fixes in the plan's progress notes, before the first one.
- Staged: the work before the review, before the first fix. The fixes stay unstaged. It always asks before committing.
- With `comments`: replies on the pull requests, only after the user's go-ahead.

## Stops

After the last round. The closing message lists every finding with its scenario and severity:
fixed, turned into a question, declined with its reason, or below the bar and left alone. It
also reports the checks that were run and their results. With `comments`, it also shows the
outcome of each comment and the drafted reply, and nothing is posted before the user agrees.

## Next

`/close-work`, also after `comments`, to commit and push the fixes. After a review of selected
phases: the next `/implement-phase`.

## Procedure

Paths are relative to this skill's directory. Open these files with the file-reading tool;
the shell may not be allowed to reach them. Read these first:

- [../sdlc-method/review.md](../sdlc-method/review.md): what counts as a finding, the bar, the
  boundaries, fixing, rounds, fresh eyes, and the closing message;
- [../sdlc-method/workspace.md](../sdlc-method/workspace.md): the layout, the task, the
  repository's own rules, where documents live;
- [../sdlc-method/git.md](../sdlc-method/git.md): what you may do in git, and how to read the
  state;
- [../sdlc-method/implementing.md](../sdlc-method/implementing.md): the rules for changing
  code, which hold for every fix.

### 1. Find out which run this is

Find the layout and the task, then the plan and the design doc (workspace.md, section 5).

| What exists | Do |
|---|---|
| The progress notes say "In progress" for a change to finished work (git.md, section 3) | Finish it by the entry, run the checks for it, close the entry, and stop, so that the user sees it before anything stages it. |
| The progress notes say "In progress" for the fixes of a review | A review was cut off. Do step 2, finish every finding marked "To fix" by step 6, also those outside what this run was asked for, then take the row below that fits. |
| This session already reviewed, or the invocation names the findings file of an earlier review or a finding of section 9 of the plan, and the reply holds answers or asks for a fix | Apply them as a change to finished work (git.md, section 3), update their rows in section 9 of the plan, run the checks for what changed, and stop. |
| The user asks to post the replies that were drafted, also together with `comments` | Follow section 5 of [references/pull-request-comments.md](references/pull-request-comments.md), and stop. |
| `comments` in the invocation | Do step 2, then follow sections 1 to 4 of that file, which says where it departs from the steps below. |
| A plan, and `phases=` in the invocation | Review those phases. |
| A plan, and no `phases=` | Review every phase that is "Done". When some phases are not done, say which ones the review leaves out. |
| No plan and no design doc | Review against the intent in the invocation. Restate it first: what the change is meant to do, and which decisions are settled. When it is too thin to measure code against, ask, and stop. |

### 2. Set up

- Note the git state of each repository (git.md, section 2). Work out what is under review:
  the changes of the task against the base branch, whether committed, staged or unstaged.
- Start a findings file in the session's scratch directory, not in a repository: one line per
  finding with its number, severity, place, summary and status. Number the findings on from
  the last one in section 9 of the plan. Bring the file up to date after every round. A long
  review outlives its context, and this file is what survives.
- Read section 7 of the plan, the known unrelated failures. They are not findings.

### 3. Fix the reference

"Correct" means: as the design says. Read, for the phases in scope:

- section 5 (boundaries) and section 8 (decisions) of the design doc first. What they settle
  is not reopened;
- section 9 of the plan, the findings of earlier reviews. Do not raise one again as new. A
  finding marked "To fix" is from a review that was cut off: take it up again, and when its
  fix is already in the code, check its test and documents and mark it "Fixed". A
  recorded fix that no longer holds is a finding under its old number; so is a finding left
  below an earlier bar that is simple, or at or above this one. A declined finding is not
  raised again. Check that each earlier finding that was not fixed still exists in the code;
- the design sections the phases implement, the contracts in section 2 of the plan, and
  section 6 of the plan, where the implementation recorded what it found and changed.

Then write down, from the design, where this change can do real harm: data it deletes or
overwrites, lines between users or tenants, input that callers supply, state that several
instances share, steps that can be interrupted, migrations, feature flags. These are reviewed
first and most closely. A review that spreads its attention evenly spends most of it where
nothing can go wrong.

### 4. Round 1: the review

Go component by component, in the order of the plan's phases: the design section, then the
code, then its tests. Then look across the components.

What to look for, most important first:

1. **Harm.** Data lost or corrupted; data shown to the wrong user or tenant; an operation
   that lacks its permission check; secrets in responses or logs; a migration that can fail or
   block; a feature flag that does not gate what it should; one failure that stops the work
   for everyone.
2. **Defects.** Wrong logic or wrong state changes; a race between instances; a crash between
   two steps that leaves things inconsistent; wrong error handling or retrying; a resource
   that is not released; a missing timeout; the edge cases the design's own scenarios name.
3. **Gaps, in both directions.** Behaviour the design promises and the code lacks. Behaviour
   in the code that neither the design nor section 6 of the plan mentions. For each departure
   that section 6 records: is it acceptable?
4. **Contracts between components and repositories.** Field names, enumerations, routes,
   error codes and schemas, each consumer against its provider. A contract written for people
   outside the system, against the code that implements it.
5. **Duplication and structure the change introduced.** Logic the change wrote a second time
   although it exists, or wrote in two places; a refactoring phase that changed behaviour or
   what a test asserts; a caller that reaches past a contract. Each needs its scenario
   (review.md, section 1).
6. **Tests.** A main behaviour without a test; a test that cannot fail, or passes for the
   wrong reason; a test that depends on timing or on state left by another test; a claim in
   section 6 or Appendix A of the design doc that the test code does not bear out.
7. **Documents and configuration.** The design doc and the other documents say what the code
   does, and agree with each other. Configuration, deployment files and the local stack are
   in step with the code.
8. **The repository's rules,** from its instruction files.

**Run the change.** Tests can pass while the change does not work once it is started. When the
review covers the whole work, carry out the steps of section 4 of the plan, within
implementing.md, section 5, and try the one or two existing flows closest to the change. Compare
a screen with the approved product design when the task has one. Change nothing while it runs:
what goes wrong is a lead for step 5. Leave out steps that a verification phase already carried
out on this code. A step you cannot do, for example because it needs an account or a person's
judgement, is left for the user; say why. Without a plan, run what the intent says the change
does.

For a large change, share the reading among sub-agents (review.md, section 7). Cut the work
along the components of the plan, and add slices that cut across them: one that follows each
contract from provider to consumer, and one that maps the tests the design lists to the test
code.

A small change needs no sub-agents: read it, run it, check it against the design, and report.

### 5. Verify, rate and sort

Check each lead in the code yourself. Give each finding a severity and write it in the
finding format (review.md, sections 2 to 4). Drop what falls under a boundary or a recorded
decision, and what is only an idea for an improvement. Remove duplicates. Bring the findings
file up to date.

### 6. Fix

Fix the findings at or above the bar and the simple ones below it (review.md, section 2), in
order of severity, by review.md, section 5, and implementing.md.

Before the first fix, so that a review that is cut off can be followed:

1. Stage the latest work and write the "In progress" entry for the fixes of this review
   (git.md, sections 1 and 3). When the notes already hold that entry, a review was cut
   off: stage nothing and go on with it. While a phase is in progress, stage nothing: the
   fixes go into its entry. Without a plan, stage nothing.
2. Add the subsection of this review to section 9 of the plan, which you create when an older
   plan lacks it (templates/implementation-plan.md), with every finding of the findings file:
   its severity, place, what is wrong and its scenario, its status ("To fix" for the ones you
   are about to fix), and the reason for those you will not fix.

- Write the test that shows the defect before the fix (implementing.md, section 3).
- Change the documents the fix affects in the same step, including section 6 and Appendix A
  of the design doc when tests change.
- Run builds and tests one at a time.
- A fix that would change a contract, the design's approach or the scope is a question for
  the user, not a fix.

Bring the findings file and section 9 up to date after each fix.

### 7. Later rounds

Up to the limit of `rounds=`, each later round checks the fixes of the round before it and
nothing else (review.md, section 6). With `rounds=1` no fix is checked; say so in the closing
message. A finding of a later round goes into section 9 as "To fix" before you fix it.

To see the fixes: when the work under review is committed or staged, `git diff` and the new
files in `git status` show what the review changed. Otherwise go by the findings file.

### 8. Run the checks

After the last round, run the repository's check and test commands (implementing.md,
section 4):

- for a review of the whole work, the full check and test run that the instruction files
  name, in every repository of the task;
- for a review of selected phases or of comments, the checks of the areas those phases and
  your fixes touched.

Repeat the steps of "Run the change" that a fix touches.

A failure your fixes caused is yours to fix. A failure that exists without the change goes to
section 7 of the plan with its evidence.

### 9. Record and stop

- When the review covered the whole work: set the plan to "Reviewed, bar <severity>" with
  the date, and the Implementation row of the design doc to "Reviewed".
- Complete the subsection of this review in section 9 of the plan (step 6, or add it now when
  nothing was fixed): every finding of the findings file, its status, and the fix with its
  test or the reason it was not fixed. Set the status of earlier findings that this review
  fixed, or found gone from the code. Without a plan, the closing message is the only record;
  say so.
- Leave the fixes unstaged. Turn an "In progress" entry for the fixes of a review into "Last
  work" once no finding is left "To fix", whether this run or a cut-off one wrote it, also
  when this run fixed nothing. With no such entry, keep the one there is. While a phase is in
  progress, leave its entry. Do not commit without asking (git.md, section 1).

Then stop with the closing message of review.md, section 8. Under questions, declined and
below the bar, list the earlier findings of section 9 that are still not fixed beside the new
ones, each with its number and the date of its review, so that the user can ask for any of
them to be fixed. Under checks, say what you ran of the change itself and what you saw. Add
what is left for a person: the steps you could not run, and reading the diff of the fixes.
