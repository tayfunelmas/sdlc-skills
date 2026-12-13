---
name: start-work
description: "Start a task of any size: read the tracker issue or the problem description, analyze the problem in the code, and write level 1 (problem analysis) into a new proposed design doc. Stops for your approval."
argument-hint: "[task key | \"problem description\"] [notes | answers | \"level 1 approved\"]"
disable-model-invocation: true
---

# Start work

The first step of every task. It produces level 1 of the design: an analysis of the problem,
written as the first sections of a new proposed design doc. It does not design the solution.
That starts at level 2, after the user has understood and approved the problem.

## Arguments

All are optional and may come in any order.

- **Task key**, for example `KEY-123`. Without one, the key is taken from the task directory or
  the branch name.
- **Problem description** in plain words, for work that has no tracker issue.
- **Notes:** focus, constraints, or where the design doc should live.
- On a later run: **answers** to open questions by number, or **"level 1 approved"**.

## Reads

- The tracker issue with its comments, parent and links, when there is a task key.
- Every repository of the task: instruction files, existing design docs, and the code the
  problem touches.

## Writes

- A new proposed design doc named `<task key>-<short-name>.md` in the repository's design-doc
  directory, from the design-doc skeleton: status, summary, problem, the boundaries known so
  far, open questions, glossary.
- On approval of level 1: the approval in the doc's status, and the tracker issue moved to
  In Progress.
- No code. Nothing is staged or committed.

## Stops

- After level 1 is written.
- After each round of answers, with the document corrected.
- It writes level 2 only when the user agreed that levels 1 and 2 share one stop.

## Next

`/design-change`, once level 1 is approved.

## Procedure

Paths are relative to this skill's directory. Open these files with the file-reading tool;
the shell may not be allowed to reach them. Read these four files first; they hold the rules
that all design skills share:

- [../sdlc-method/workspace.md](../sdlc-method/workspace.md): the layout, the task, the
  tracker, the repository's own rules, where documents live;
- [../sdlc-method/documents.md](../sdlc-method/documents.md): the kinds of document, the
  layers;
- [../sdlc-method/writing.md](../sdlc-method/writing.md): how the text is written, for a
  reader who comes from other work;
- [../sdlc-method/stops.md](../sdlc-method/stops.md): the loop of a level, the closing message,
  replies and approval;
- [../sdlc-method/templates/design-doc.md](../sdlc-method/templates/design-doc.md): the
  skeleton of the document.

### 1. Find out which run this is

Find the layout and the task (workspace.md, sections 1 and 2). Then look for a proposed design
doc of the task (section 5).

| What exists | Do |
|---|---|
| No proposed design doc for the task | Start the task: steps 2 to 8. |
| A design doc with level 1 "Written, awaiting approval" | Handle the reply: step 9. |
| A design doc with level 1 "Approved" | Say so, name `/design-change` as the next step, and stop. Do not create a second document. |

### 2. Read the task

With a key, read the tracker issue (workspace.md, section 3). Without one, the user's
description is the task.

When the task has a proposed product design doc (workspace.md, section 5), read it. Its
approved levels are the user's decisions about what the product does: section 2 links to
them instead of repeating them, and analyzes what its section 7 hands over.

Note what the task states: the problem or goal, the wanted outcome, acceptance criteria,
constraints, and what it puts out of scope. Treat these as claims to check in step 5, not as
facts.

### 3. Check for work that already exists

In each repository of the task, look at:

- the commits on the task branch that the base branch does not have;
- the uncommitted changes;
- earlier commits on the base branch that mention the key;
- the pull requests the tracker lists for the issue.

When part of the task is already done, the analysis covers what is done and what remains.

### 4. Decide whether you can investigate

You can investigate when you can tell roughly what outcome is wanted and which area of the
system it concerns. Most questions are then answered by the code, so investigate first.

When you cannot tell, for example with a title only, a vague "improve X", or statements that
contradict each other, take a short look first: a few searches for the key terms, so that your
questions are concrete. Then ask them and stop, before writing anything.

### 5. Investigate

The aim is to be able to say whether the problem is real, what causes it or what is required,
and which parts of the system are involved. Stop investigating when you can say that.

- **Orient.** Read the instruction files and the design docs of the repositories that look
  involved (workspace.md, section 4).
- **Trace the flows the problem touches, end to end:** where a request or event enters, how it
  is processed, what is stored or sent on, which contracts are involved and who consumes them.
  For a task across repositories, find where they meet: APIs, messages, shared types, storage
  paths, configuration, database schema. Read both sides of each contract, the producer and
  every consumer; one side alone does not tell you what the contract is.
- **For a defect,** find the cause and the evidence: the code path that produces the wrong
  outcome, and a scenario that triggers it. If you cannot confirm that the problem is real,
  say so plainly.
- **For a new capability,** work out the requirements: what the system must do, for whom, and
  under which constraints. Look for what already exists that does part of it.
- **Note what will shape the solution,** without designing it: existing patterns, the tests
  around the area, configuration and deployment, database migrations, compatibility between
  components that are released separately, security and permissions, performance and cost.

When several repositories need independent sweeps and the session can run sub-agents, give
each a precise read-only brief. Their reports are leads, not facts: read the key code yourself
before it enters the document.

Level 1 does not design the solution; that is level 2, with its alternatives and trade-offs.
Two things are still welcome here:

- **A solution the task asks for.** Some tasks are about applying a specific solution. State
  it in section 2 as what the task asks for, say which problem it is meant to solve, and say
  whether your analysis supports it or speaks against it.
- **An obvious direction.** When the analysis points to one, name it in a sentence or two in
  the closing message, so that the user knows where level 2 is likely to go.

### 6. Place the document

Choose the repository, the directory and the file name by workspace.md, section 5. Use the
place the user named in the notes, if any. When no place is clear, ask now, in one question.

### 7. Write level 1

Copy the skeleton and fill these parts. Leave every other section with its one-line
placeholder. Size the level to the task (documents.md, section 8).

- **Status:** "Proposed design", the task, the repositories, and level 1 as "Written, awaiting
  approval" with today's date.
- **1. Summary:** the problem in two or three sentences.
- **2. Problem:** all its subsections. This is an analysis, not a rephrasing of the task. Check
  each statement of the task that matters against the code: confirm it with a link, correct
  it, or label it as an assumption.
- **5. Boundaries:** row B1, the deployment state. Record what the task itself puts out of
  scope as a non-goal, with the task as its source. Propose any other boundary as an open
  question.
- **8. Decisions:** what the user decided in this session, for example in step 4.
- **9. Open questions:** each with the reason it matters, the options and a recommendation.
- **10. Glossary:** the terms of the domain that the document uses.

### 8. Check, then stop

Before you stop, check the document:

- Section 2 says whether the problem is real, and shows the evidence.
- The flows in 2.2 link to the code, and the scenarios in 2.3 are concrete.
- The document designs no solution: it names no components and weighs no alternatives. A
  solution the task asks for is stated as given.
- Every term beyond standard vocabulary is explained.
- Every open question has a recommendation, and B1 is filled or asked.

Then stop with the closing message (stops.md, section 3). When the analysis says that the
problem is not real, or not worth solving, lead with that: the user may end the task here and
delete the document.

When the task is small, propose in the closing message that levels 1 and 2 share this stop
(stops.md, section 5).

### 9. Handle the reply

Handle answers, questions and approval as stops.md, section 4 says.

- After answers, correct the document and stop again.
- On approval of level 1, record it, move the tracker issue as stops.md says, name
  `/design-change` as the next step, and stop.
- When the user agrees that levels 1 and 2 share a stop, or asked for it in the invocation,
  write level 2 as step 2 of [../design-change/SKILL.md](../design-change/SKILL.md) describes,
  and stop once for both levels.
