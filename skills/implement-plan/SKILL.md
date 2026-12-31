---
name: implement-plan
description: "Implement every phase of an approved implementation plan in one go, then review the implementation. Each phase and the review run in a sub-agent with a fresh context, following implement-phase and review-implementation. Answers the open questions that stay inside the approved design, asks the user only the rest, and reports once at the end. Never commits; /close-work comes next."
argument-hint: "[plan] [bar=low|medium|high|critical] [rounds=N] [special instructions for every phase]"
disable-model-invocation: true
---

# Implement plan

Does what the user does between `/plan-implementation` and `/close-work`: it runs
`implement-phase` for each phase of the plan, then `review-implementation`, and handles the
questions in between. It is meant for a simple change, where the user has approved the design
and the plan and does not need to read each phase on its own. For a complex change, run
`/implement-phase` one phase at a time: the stop after each phase is where the user learns
what was built.

The skill orchestrates and builds nothing itself. Each piece of work is a **run**: one
sub-agent with a fresh context that follows one skill and ends at that skill's next stop. A
fresh context per run is what a new session per phase gives today: the run learns where the
work stands from the documents, and the review is done by eyes that did not write the code.

## Arguments

All are optional and may come in any order.

- **Plan:** its path. Without one, the plan of the current task is used.
- **`bar=`, `rounds=`:** passed to the review. The defaults are those of
  `review-implementation`.
- **"Plan approved":** the approval of the plan, when it has not been recorded yet. The first
  run records it.
- **Special instructions:** anything else in the invocation. Passed to every phase run.
- On a later turn: **answers** to the questions the skill asked.

## Reads

- The plan: its status, phase table, progress notes, contracts (section 2), and sections 6
  and 8.
- The design doc: its status, its boundaries (section 5) and its decisions (section 8), to
  judge which questions stay inside the design.
- The closing message of each run, and the git state of each repository.

## Writes

- Nothing itself. The runs write code, tests and documents by their own skills.
- Each decision the skill makes reaches section 6 of the plan through the next run, marked as
  the agent's.
- A run log in the session's scratch directory, not in a repository.
- A run that starts new work stages the work before it, without asking (git.md, section 1). Nothing is
  committed: `/close-work` commits, after the user's go-ahead.

## Stops

- When a question needs the user and the remaining work depends on the answer. The message
  holds only the questions and where the work stands.
- When a verification phase has parts that only the user can do.
- When the work cannot go on: the plan is not approved or is out of date, a repository is
  missing, a phase cannot meet its "done when" conditions, a verification shows a defect, or a
  run made no progress.
- At the end, after the review, with one report of the whole work.

## Next

`/close-work`.

## Procedure

Paths are relative to this skill's directory. Open these files with the file-reading tool;
the shell may not be allowed to reach them. Read these first:

- [../sdlc-method/workspace.md](../sdlc-method/workspace.md): the layout, the task, where
  documents live;
- [../sdlc-method/git.md](../sdlc-method/git.md): what you may do in git, and how to read the
  state;
- [../sdlc-method/implementing.md](../sdlc-method/implementing.md), section 2: who decides
  what. This skill does not cross that line;
- [../sdlc-method/stops.md](../sdlc-method/stops.md), section 3: the form of a question to
  the user.

### 1. Find out which run this is

Find the layout and the task, then the plan and the design doc (workspace.md, section 5).
Read the plan's status, phase table, progress notes and section 8, and the design doc's
status.

| State | Do |
|---|---|
| Plan "Written, awaiting approval", and the invocation says "plan approved" | Go on. The first run records the approval. |
| Plan "Written, awaiting approval", otherwise | Say that the plan needs approval first, and stop. |
| Level 4 is "Out of date" in the design doc | Say that `/plan-implementation` has to revise the plan first, and stop. |
| This session stopped with questions, and the reply answers them | Take the answers as the user's decisions and continue the loop of step 3, or the review of step 5, where it stopped. |
| The progress notes say "In progress" for the fixes of a review or a change being applied (git.md, section 3) | Step 2, then finish it: the review of step 5 for its fixes, a follow-up run (step 7) for a change. Then take the row that fits. |
| A phase is not "Done" | Step 2, then the loop of step 3. |
| Every phase is "Done", and the plan is not reviewed | Step 2, then the review of step 5. |
| The plan is "Reviewed" | Say so, name `/close-work`, and stop. |

Questions that an earlier session left in section 8 of the plan go through step 4 before the
first run. When the design review has not run, go on, and say so in the final report.

### 2. Before the first run

- Note the git state of each repository (git.md, section 2), so that the final report can
  tell the changes of this work from what was there.
- Read section 2 of the plan, and sections 5 and 8 of the design doc. They are the frame for
  judging questions in step 4.
- Start the run log in the session's scratch directory. After each run, append its closing
  message and your decisions. The final report is written from it, and it survives a
  compacted context.

Do not read the code: the runs read it, and your context is kept for the whole work.

### 3. The loop of the phases

Start one run at a time and wait for it to end. Runs never overlap, because two builds in one
working tree break each other.

1. Start a run for the next phase: the phase "In progress", or else the plan's "Next". Its
   brief is described in step 7.
2. When the run ends, read what it did from the plan and git, not from its report alone: the
   phase state, the progress notes, section 8, and what changed in git.
3. Act on the outcome:

| Outcome | Do |
|---|---|
| The phase is "Done" | Handle its questions (step 4), then start the next phase. |
| A checkpoint | Handle its questions, then start a run that resumes the phase from the progress notes. |
| Stopped for a question | Step 4, then a run that resumes the phase with the answers. |
| A verification phase waits for parts that need a person | Stop and hand them to the user, each with what to do and what to look for. Their result goes to a run that resumes the phase. |
| A repository is missing, the "done when" conditions do not hold, or a verification shows a defect | Stop and tell the user what is in the way, with the run's evidence and the options. |
| No progress: the same phase and step as before the run, and no new question | Do not start the same run again. Stop as in the row above. |

After the contracts phase, check in the plan and git that the run wrote the contracts of
section 2 and no logic. Do not stop for the user: they approved the contracts with the plan,
and the next phase's check of the earlier phases reads them in depth.

When the context was compacted, trust the plan, git and the run log over what you remember.
When every phase is "Done", go on with the review.

### 4. Answer the questions

Questions come from a run's closing message and from section 8 of the plan.

**Decide a question yourself** when both of these hold:

- It stays inside the approved design: it changes no contract of section 2 of the plan, no
  behaviour the design describes, no boundary in section 5 and no decision in section 8 of
  the design doc, and not the scope of the task.
- One option is clearly better by simplicity, robustness and maintainability, as
  [qualities.md](../sdlc-method/qualities.md), section 2, defines them, and none of the three
  speaks for another option. When they pull apart, there is no clear answer.

Write the decision and its reason in one or two sentences. It goes into the brief of the next
run, which records it.

**The user decides** every other question, however clear the answer looks to you, and always
these:

- a contract, a described behaviour, a boundary, a recorded decision or the scope;
- changes in the working tree that no phase made;
- a declined finding proposed as a new boundary or decision
  ([review.md](../sdlc-method/review.md), section 5);
- a boundary that looks like it leads to critical harm.

When a remaining run depends on the answer to a user's question, stop now and ask. Ask every
such question of this point at once, each in the form of stops.md, section 3. Before them,
say in one line where the work stands, for example "phases 1 to 3 of 5 are done"; after them,
how to reply. Say nothing else: your own decisions go into the final report. When nothing
that remains depends on the answer, keep the question for the final report and go on.

You do not apply an answer yourself. It goes into the brief of the next run that fits: the
run that resumes the phase, or the next phase run, which checks the earlier phases first.
When the next run is the review and the answer still needs a change, start a follow-up run
for it first (step 7).

### 5. The review

Start one run that follows `review-implementation` for every phase, with `bar=` and `rounds=`
from the invocation. Its brief asks for the path of its findings file.

When it ends, handle its questions by step 4. Answers that need a change go to one more run of
`review-implementation`, with the answers and the path of the findings file, so that it
applies them and does not review again. Its own questions go through step 4 once more. Do not
start another full review; that is the user's decision (review.md, section 6).

Findings that the review left below the bar are not fixed. They go to the final report, and the
user decides.

### 6. The final report

Stop with one message. The user reads it in place of every closing message they did not see,
to rebuild their picture of the work, so explain; do not list files.

1. **Outcome:** the phases done, the review's result, and that nothing is committed, in two
   or three sentences.
2. **How it works:** a few sentences on the whole change, then one or two per phase, with
   links to the design sections it implements.
3. **How to read the changes:** the contracts first, with section 2 of the plan beside the
   code, then each phase in reading order, then the review's fixes. Say what is staged and
   what is unstaged; the unstaged changes are the latest work, usually the review's fixes.
4. **Decisions made by the agent:** each with the question, the choice and the reason, and
   where it was recorded. These are the ones to check.
5. **Review:** the result, the fixed findings in one line each, the declined ones with their
   reason, and those below the bar.
6. **Checks:** the commands and their results from every run, and what was not run.
7. **Discoveries and changes:** what changed in the plan and the design doc.
8. **Questions for you:** the ones nothing depended on, each in the form of stops.md,
   section 3.
9. **Noticed, not touched:** leave this out when there is nothing.
10. **Left for you:** the steps of the change that the review could not run, reading the
    diff, and the design review when it has not run.
11. **Next:** answer the questions, if any; then `/close-work`.

When the user answers the questions of the final report, pass the answers to a follow-up run,
then report what changed in a few lines.

### 7. The brief of a run

A run knows only its brief. Give it:

- **Its role:** one run of an orchestrated implementation. No one answers during the run.
- **The skill to follow:** the absolute path of `../implement-phase/SKILL.md` or
  `../review-implementation/SKILL.md`, worked out from this skill's directory. The run opens
  it with the file-reading tool and follows it step by step, with the paths in it relative to
  that file. A sub-agent cannot start a skill as a command.
- **The working directory and the plan's path.**
- **The arguments** as the user would type them: `bar=`, `rounds=`, "plan approved", and the
  special instructions.
- **The answers:** each question with its answer and who decided it, the user or the agent.
  The run records each answer as a row in section 6 of the plan, starting with
  "Agent decision:" when the agent decided it, removes the question from section 8, and acts
  on it.
- **What changes under orchestration:**
  - A stop of the skill ends the run. Write what the skill writes at that stop, then end with
    its closing message. Do not wait for a reply.
  - Ask no one. Put each question into the closing message, in the form of stops.md,
    section 3, and into section 8 of the plan, so that it outlives the run.
  - Do not commit, and do not propose or offer to commit.
  - Parts of a verification that need a person go into the progress notes, each with what to
    do and what to look for. Leave the phase "In progress" and end the run.
  - End with one line: `Result: done | checkpoint | stopped · phase <N>, step <k> ·
    questions <n>`, and for a review, the path of its findings file.

**A follow-up run** applies answers that no run of a skill can take. Its brief names the
answers, the phase or the review they concern, and the rules to follow: git.md, implementing.md,
including section 7 on keeping the documents true, and for a finding, review.md, section 5.
It records its change in the progress notes as git.md, section 3 says, and stages nothing. It
runs the checks for what it changed and ends with what changed, the checks and the result
line.
