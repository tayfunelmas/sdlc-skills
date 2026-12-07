---
name: implement-phase
description: "Implement the next phase of an implementation plan in this session: check the workspace, review the earlier phases, build and test the phase, and update the plan, the design doc and the test documentation. Resumes from the plan's progress notes. Commits only after the user confirms at the end; stages only when told."
argument-hint: "[plan] [phase=N] [stage] [special instructions for this phase]"
disable-model-invocation: true
---

# Implement phase

One session implements one phase. Phase 1 writes only the contracts as real code; later
phases build one component each, and integration comes last. Building one part at a time is
what lets the user understand each part, and gives each part a point where it is done.

## Arguments

All are optional and may come in any order.

- **Plan:** its path. Without one, the plan of the current task is used.
- **`phase=N`:** the phase to implement. The default is the next one in the plan. A phase in
  progress is resumed from the plan's progress notes.
- **`stage`:** stage this phase's changes when the phase is done. Without it the changes stay
  unstaged, so that the user can see them apart from earlier phases that are already staged.
- **"Plan approved":** the approval of the plan, when it has not been recorded yet.
- **Special instructions** for this phase: anything else in the invocation.

## Reads

- The plan, starting with its status, phase table and progress notes.
- The design doc and the instruction files of every repository the phase touches.
- The changes of the earlier phases, for a short review before the new phase starts.
- The playbook index, and only the playbooks that match this phase's work.

## Writes

- The code and tests of this phase, and nothing beyond it.
- In the plan: the phase state, progress notes at every checkpoint, discoveries and changes
  of plan.
- In the design doc: corrections that the discoveries require, and the tests of this phase in
  section 6 and Appendix A.
- Staged changes only with `stage`. It commits only when the user confirms at the end of the
  phase.

## Stops

- When the phase is done. The closing message explains what was built and in which order to
  read it.
- At a checkpoint inside a long phase, after the progress notes are written. The user
  compacts the context and says "continue".
- At once, without implementing, when a repository the phase needs is missing from the task
  directory, or when an earlier phase has a problem that needs the user's decision.

## Next

`/implement-phase` for the next phase. After the last phase: `/review-implementation`.

## Procedure

Paths are relative to this skill's directory. Open these files with the file-reading tool;
the shell may not be allowed to reach them. Read these first:

- [../sdlc-method/workspace.md](../sdlc-method/workspace.md): the layout, the task, the
  repository's own rules, where documents live, playbooks;
- [../sdlc-method/git.md](../sdlc-method/git.md): what you may do in git, and how to read the
  state;
- [../sdlc-method/implementing.md](../sdlc-method/implementing.md): the rules for changing
  code;
- [../sdlc-method/review.md](../sdlc-method/review.md): what counts as a finding, for the
  check of the earlier phases.

What you add to the plan or the design doc follows the writing standard of
[../sdlc-method/documents.md](../sdlc-method/documents.md), section 5.

### 1. Find out which run this is

Find the layout and the task, then the plan (workspace.md, section 5). Read its status, its
phase table and its progress notes.

| State of the plan | Do |
|---|---|
| "Written, awaiting approval", and the invocation says "plan approved" | Record the approval in the plan and in level 4 of the design doc, then go on. |
| "Written, awaiting approval", otherwise | Say that the plan needs approval first, and stop. |
| Level 4 is "Out of date" in the design doc | Say that `/plan-implementation` has to revise the plan first, and stop. |
| A phase is "In progress" | Resume it from the progress notes: step 2, then step 6. |
| No phase is in progress | Start the phase named with `phase=N`, or else the first phase that is "Not started": steps 2 to 9. |
| Every phase is "Done" | Say so, name `/review-implementation`, and stop. |

A phase can start only when the phases in its "Builds on" column are done. When the design
review has not run, go on, and say so in the closing message; the order is the user's choice.

### 2. Check the workspace

- Every repository the phase names is present. In a task directory, a missing worktree means:
  stop and name the repository (workspace.md, section 1).
- Note the git state of each repository (git.md, section 2).
- The changes of every phase marked "Done" are really there: committed, staged or unstaged.
  When the plan says a phase is done and its code is missing, stop and say so.
- Changes you find that belong neither to an earlier phase nor to a phase in progress are the
  user's. Leave them alone. When they are in files this phase has to change, ask first.

### 3. Read what the phase needs

- The phase's section in the plan, the contracts in section 2 of the plan, and the design
  sections the phase implements.
- The instruction files of each repository the phase touches (workspace.md, section 4).
- The code the phase changes or calls.
- The playbooks that match (workspace.md, section 6).

### 4. Check the earlier phases

Before building on earlier work, read the changes of the phases this one builds on, once.
Look for defects and for mismatches with the design, by the rules of review.md, with the bar
at medium.

- Fix a finding at or above the bar when the fix is clear, and record it in section 6 of the
  plan. Keep these fixes apart from the phase's own work in your closing message.
- A finding that needs a decision is a question to the user. When this phase cannot be built
  correctly without the answer, stop here.

This is a short check, not the implementation review: one pass, and no second round. Phase 1
has nothing to check.

### 5. Decide whether to split the phase into steps

A phase that is small enough to build and verify in one go has no steps.

Split a larger phase into steps. A step is a part that can be finished and verified on its
own: when it ends, the code builds and the tests of the finished steps pass. Write the steps
into the phase's section of the plan, and mark the steps after which you will stop for a
checkpoint. Plan a checkpoint after each step, unless the steps are small enough to do two or
three in a row.

Then set the phase to "In progress" and the plan to "In implementation". In the design doc,
set the Implementation row to "In progress, see the plan".

### 6. Build the phase

Follow implementing.md throughout. What the phase is depends on its kind.

- **Contracts.** Write exactly the contracts of section 2 of the plan as real code: table
  definitions, data transfer objects, interfaces and abstract classes, API and JSON schemas.
  Write no logic. Where code has to exist for the build to pass, use the smallest placeholder
  the language allows. The build passes at the end.
- **Refactoring.** Change the structure and not the behaviour, by
  [qualities.md](../sdlc-method/qualities.md), section 6. Run the tests the plan names before
  you start and after you finish, and do not change what they assert.
- **Component.** Build the component in depth behind its contracts, with the tests the plan
  names. Do not reach into other components beyond their contracts.
- **Integration.** Join the components: wiring, configuration, deployment files, end-to-end
  tests. Change a component's inside only to fix what integration reveals, and record that.
- **Verification.** Carry out the run the plan describes, and change nothing while it runs.
  Do the parts you can do yourself. Hand the parts that need the user to them, each with what
  to do and what to look for, and wait for the result. When the run shows a defect, stop and
  report it; fixing it is a separate decision.

Apply the special instructions of the invocation. When one of them contradicts the plan, say
so and ask.

While you work, keep the documents true (implementing.md, section 7).

### 7. At a checkpoint

When you reach a step that ends in a checkpoint:

1. Bring the code to a state that builds, with the tests of the finished steps passing.
2. Rewrite the progress notes of the plan: what is done and verified, the next step, the
   remaining steps, and what is waiting for the user. Write them for a session that knows
   nothing of this one.
3. Stop with a short message: which step is done, which is next, and that the user can
   compact the context and say "continue".

Stop for a checkpoint earlier than planned when the session has grown long. It is better to
stop at the end of a step than to have the context compacted in the middle of one.

When you resume, trust the progress notes and git over what you remember.

### 8. Finish the phase

1. Run the "done when" conditions of the phase, and the repository's checks for what changed.
   The phase is done only when they hold. When they do not and you cannot make them hold,
   leave the phase "In progress", write progress notes, and say what is in the way.
2. In the plan: set the phase to "Done" with the date, set "Next" in the status, empty the
   progress notes to "None.", and make sure what lasts is in section 6.
3. After the last phase: set the plan to "Implemented" and the Implementation row of the
   design doc to "Done".
4. With `stage` in the invocation, stage this run's changes by path (git.md, section 1).
   Without it, stage nothing.
5. Always ask before committing. Offer to: propose a commit message (git.md, section 1) and ask whether to
   commit. When earlier phases' changes are staged and this phase's are unstaged, warn that
   a plain commit takes only the staged part, and name which files belong to which phase, so
   that the user can pick what to commit. Commit only after the user confirms, and only the
   files they chose.

### 9. The closing message

The user reads this message to rebuild their picture of the system, so explain the component;
do not list files.

1. **Outcome:** which phase, done or not, in one or two sentences.
2. **How it works:** a few sentences on how the part works inside and how it meets its
   contracts, with links to the design sections it implements.
3. **How to read the changes:** the files in reading order, usually the contracts and
   interfaces, then the core logic, then the wiring, then the tests. Say how to see the diff:
   unstaged or staged.
4. **Checks:** the commands and their results, and what was not run.
5. **Earlier phases:** what the check in step 4 found and what you fixed.
6. **Discoveries and decisions:** what changed in the plan and in the design doc.
7. **Waiting for you:** questions, each put so that it can be decided from the chat alone
   ([stops.md](../sdlc-method/stops.md), section 3).
8. **Noticed, not touched:** leave this out when there is nothing.
9. **Git:** what is staged and what is not; nothing is committed. Propose the commit message
   and ask whether to commit (step 8).
10. **Next:** the next command.

After a contracts phase, say that this is the stop for reviewing the contracts, and that
section 2 of the plan is best read beside the code.
