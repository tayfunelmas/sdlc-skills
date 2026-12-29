---
name: review-design
description: "Review a design doc and its implementation plan for correctness, completeness and readability, capped by a severity bar and by the boundaries the design records. Fixes findings at or above the bar, and simple ones below it, in the documents and lists the rest."
argument-hint: "[design doc | plan] [bar=low|medium|high|critical] [focus]"
disable-model-invocation: true
---

# Review design

The last step of the design phase. It reviews the documents only, before any code is written:
a mistake found here costs a paragraph, and the same mistake found after implementation costs
a component.

## Arguments

All are optional and may come in any order.

- **Design doc or plan:** its path. Without one, the documents of the current task are used.
  The plan is included when it exists.
- **`bar=`** the lowest severity that always gets fixed: `low`, `medium`, `high` or
  `critical`. The default is `medium`.
- **Focus:** a part or a concern to look at first.
- On a later run: **answers** to the review's questions, or a request to fix a finding that
  was left below the bar, for example "fix F4".

## Reads

- The design doc and the plan.
- The boundaries the design records: non-goals, assumptions, accepted risks, deferred work.
- The code, as far as needed to check what the documents claim about the existing system.

## Writes

- Fixes for findings at or above the bar, and for simple ones below it, in the documents.
- A finding that needs the user's decision becomes an open question in the document, not a
  fix.
- The review result in the design doc's status: date and bar.
- No code. Nothing is staged or committed.

## Stops

After one review and one check of its own fixes. The closing message lists every finding with
its scenario and severity: fixed, turned into a question, or below the bar and left alone.

## Next

`/implement-phase`, or `/implement-plan` for every phase in one go. When the review ran
before the plan existed: `/plan-implementation`.

## Procedure

Paths are relative to this skill's directory. Open these files with the file-reading tool;
the shell may not be allowed to reach them. Read these first:

- [../sdlc-method/review.md](../sdlc-method/review.md): what counts as a finding, the bar, the
  boundaries, fixing, rounds, and the closing message;
- [../sdlc-method/documents.md](../sdlc-method/documents.md): the standard the documents are
  measured against: kinds, levels, layers;
- [../sdlc-method/writing.md](../sdlc-method/writing.md): the writing standard they are
  measured against;
- [../sdlc-method/qualities.md](../sdlc-method/qualities.md): the qualities a design is
  checked for;
- [../sdlc-method/workspace.md](../sdlc-method/workspace.md): the layout, the task, where
  documents live.

### 1. Find out which run this is

Find the layout and the task, then the design doc and the plan (workspace.md, section 5).
Read their status blocks.

| What exists | Do |
|---|---|
| This session already reviewed, and the reply holds answers or asks for a fix | Apply them: an answer becomes a decision with its text changes; a requested fix is made. Then stop. |
| Level 3 is not approved | Say that the design levels come first, and stop, unless the invocation names what to review. |
| Level 3 is approved, and there is no plan | Review the design doc alone. |
| A plan exists | Review the design doc and the plan together. When the invocation says "plan approved", record that first. |
| Phases of the plan are already implemented | Say that `/review-implementation` is the review for this stage, and stop, unless the invocation asks for a review of the documents alone. |

### 2. Read

- Read section 5 (boundaries) and section 8 (decisions) of the design doc first. What they
  settle is not reopened by this review.
- Read the design doc and the plan in full, in their own order: the way their reader does.
- Check what the documents say about the existing system against the code.

### 3. Look for issues

A finding in a document needs a realistic scenario like any other (review.md, section 2).
Here the scenario is one of: what the system would do wrong in operation, what an implementer
who follows the document would build wrong, or what a reader would wrongly conclude.

**Correctness**

- A statement about the existing system that the code does not bear out: a flow, a name, a
  behaviour the design relies on.
- A part of the design that cannot work as described: a step that fails under one of the
  design's own scenarios, a failure nobody handles, an order of events that breaks it, a
  security hole.
- A contradiction: between the levels, between the design doc and the plan, between a
  section and a recorded decision or boundary, between a diagram and its text, or in how a
  term is used.
- A defect in a quality, with its scenario (review.md, section 1): a rule the design places
  in two components; a component with two responsibilities that change for different
  reasons; a mechanism that no goal and no question of a quality needs; a plan phase that
  mixes a refactoring with a change of behaviour.
- A blocker for implementation or release: something the plan needs that does not exist, an
  order of phases that cannot build, a migration that cannot run, a rollout order that breaks
  compatibility given boundary B1.

**Completeness**

- A goal or requirement of section 2 that the solution does not meet.
- A quality whose trigger holds (qualities.md, section 3) and whose question the design does
  not answer.
- A component of 3.2 without detailed design; a design section that no phase of the plan
  implements; a phase without tests or without a "done when" condition that can be checked.
- A decision the implementer would have to make alone, although it is the user's to make.

**Readability**

The documents exist to be understood, so a document that cannot be read in layers has a
defect.

- The layers do not hold: the summary or the overview carries detail, a detail section has no
  link from the overview, a reader who stops after section 3 holds a wrong picture.
- A level contains what belongs to another: algorithms at level 2, implementing classes at
  level 3.
- A term beyond standard vocabulary is not explained, or the text assumes knowledge of the
  domain or of the system's history.
- A passage that a reader who comes from other work cannot follow: steps of the reasoning
  left out, note-form sentences, an ID or code name used before its meaning (writing.md).
- Proposed and current design are mixed, and the document does not name the parts that are
  implemented.
- Someone who does not know the existing system could not follow the plan.

Use the focus of the invocation to decide where to look first, not to leave the rest out.

### 4. Read with fresh eyes

Follow review.md, section 7. For documents, one check is worth a sub-agent whenever the
session can run one: give a fresh sub-agent only the design doc and the plan, with no other
context, and ask it for three things:

1. the design explained back in ten lines;
2. everything it would have to guess in order to implement the plan;
3. every term it did not understand.

Where its explanation differs from the design, a passage misleads. Its guesses are leads for
completeness findings or for questions to the user. Its unknown terms are leads for
readability findings.

### 5. Verify and rate

Check each lead yourself. Give each finding a severity and write it in the finding format
(review.md, sections 2 to 4). Drop what falls under a boundary, and what is only an idea for
an improvement.

A passage that is hard to follow but not wrong is a readability finding of severity low, not
an idea for an improvement. It is simple (review.md, section 2) when its meaning is clear:
the fix rewrites the passage by writing.md and keeps the content. When the passage can be
read in two ways and nothing settles which one is meant, the user has to say. A passage that
leaves the reader with a wrong picture is rated like any other finding that misleads.

### 6. Fix

Fix the findings at or above the bar and the simple ones below it (review.md, section 2) in the
documents, most severe first, by the rules of review.md, section 5.

- Correct, do not grow: a fix keeps the level of detail of the section it changes, and new
  detail goes where its level belongs (documents.md, section 4).
- A fix that would change the approach, a contract, a boundary or a recorded decision is not
  yours to make. It becomes an open question: in section 9 of the design doc, or in section 8
  of the plan.
- The levels stay approved. The closing message lists every change, so that the user's
  approval covers what the documents now say.

### 7. Check the fixes

One more pass, over the fixes only (review.md, section 6): is each correct, does the text
around it still agree with it, do the links still work? Fix what this pass finds. Do not
start a second review of the documents.

### 8. Record and stop

Set the Design review row in the status of the design doc to "Done, bar <severity>" with
today's date. Then stop with the closing message of review.md, section 8.
