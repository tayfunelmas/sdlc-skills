---
name: design-change
description: "Write the solution into a proposed design doc one level at a time: level 2 (high-level solution with alternatives), then level 3 (detailed design). Records your answers and decisions, and stops for approval after each level. Also applies a change request to an approved level."
argument-hint: "[design doc] [answers | \"level N approved\" | change request]"
disable-model-invocation: true
---

# Design change

Writes levels 2 and 3 of a design into the proposed design doc that `start-work` created. One
run writes one level, and the user approves it before the next one is written. Detail that
arrives before the level above it is understood cannot be judged.

## Arguments

All are optional and may come in any order.

- **Design doc:** its path. Without one, the proposed design doc of the current task is used.
- **Answers** to open questions by number, for example "Q2: the second option".
- **"Level N approved":** the explicit approval of a level. An answer alone approves nothing.
- **Change request:** a new requirement or a correction against a level that is already
  approved.

## Reads

- The design doc, starting with its status, to learn which level comes next.
- The code and the existing documents of the task's repositories.
- The playbook index, and only the playbooks that match this kind of task.

## Writes

- Level 2: the solution overview, and the approach part of the summary.
- Level 3: the detailed design sections, and the test strategy.
- At every level: decisions, open questions, boundaries, and the status.
- For a change request: a correction of the highest level it affects, then of the levels
  below it. A corrected level needs approval again.
- No code. Nothing is staged or committed.

## Stops

- After each level is written.
- After each round of answers, with the document corrected.
- It writes two levels in one run only when the user agreed that they share one stop.

## Next

`/plan-implementation`, once level 3 is approved.

## Procedure

Paths are relative to this skill's directory. Open these files with the file-reading tool;
the shell may not be allowed to reach them. Read these five files first; they hold the rules
that all design skills share:

- [../sdlc-method/workspace.md](../sdlc-method/workspace.md): the layout, the task, the
  repository's own rules, where documents live, playbooks;
- [../sdlc-method/documents.md](../sdlc-method/documents.md): the kinds of document, the
  layers, what belongs at each level;
- [../sdlc-method/writing.md](../sdlc-method/writing.md): how the text is written, for a
  reader who comes from other work;
- [../sdlc-method/stops.md](../sdlc-method/stops.md): the loop of a level, the closing message,
  replies and approval;
- [../sdlc-method/qualities.md](../sdlc-method/qualities.md): what a design is checked for
  besides meeting its goals, how the qualities work together, and when existing code calls
  for a refactoring;
- [../sdlc-method/templates/design-doc.md](../sdlc-method/templates/design-doc.md): the
  skeleton of the document.

### 1. Find out which run this is

Find the layout and the task, then the design doc: the path from the invocation, or the
proposed design doc of the task (workspace.md, section 5). Read its status block.

| Status of the design doc | The reply or the arguments | Do |
|---|---|---|
| Level 1 awaiting approval | "level 1 approved" | Record the approval (stops.md, section 4), then write level 2: step 2. |
| Level 1 awaiting approval | anything else | Say that level 1 needs approval first, and stop. |
| Level 1 approved, level 2 not started | | Write level 2: step 2. |
| Level 2 or 3 awaiting approval | answers or questions | Handle them (stops.md, section 4), and stop. |
| Level 2 awaiting approval | "level 2 approved" | Record the approval, then write level 3: step 3. |
| Level 3 awaiting approval | "level 3 approved" | Record the approval, name `/plan-implementation`, and stop. |
| Any level approved | a change request | Apply it: step 4. |
| Level 3 approved | nothing else | Say so, name `/plan-implementation`, and stop. |

### 2. Write level 2: the high-level solution

**Research.**

- Read sections 2 and 5 of the document again. The goals and the boundaries are what a
  solution is measured against.
- Find the realistic ways to solve the problem. Look at how the codebase solves similar
  problems, which components could be reused or extended, and which technologies are already
  in use. Read the playbooks that match (workspace.md, section 6).
- Search for code that already does part of what the solution needs, and check the code the
  change touches for the signs of qualities.md, section 5.
- Check each candidate for feasibility, in the code and in the documentation of the
  technology: can it do what is needed, and what does it cost in complexity, operation and
  migration?
- Choose the recommendation: the plainest candidate that meets the goals, unless it fails the
  question of a quality of qualities.md, sections 2 and 3, in a case you can name; then the
  plainest one that does not. Where two qualities ask for different candidates, follow its
  section 4. Do not design for scenarios that the boundaries exclude.

**Write** section 3 and extend section 1. Size the level to the task (documents.md,
section 8).

- **3.1 Approach:** what changes, and why this way, in a few paragraphs.
- **3.2 Components:** one row per component, with one sentence of responsibility, and
  whether it is new, changed, reused as it is, or consolidated from code paths that exist
  today. Under the table, say in a few lines what passes between the components: calls,
  messages, shared data.
- **3.3 Technologies:** down to the specific product, each with its reason.
- **3.4 Alternatives considered:** the realistic ones, usually one or two. For each: the idea,
  its trade-offs in terms of the qualities, its feasibility, why it is not the
  recommendation, and when it would be the better choice. When the recommendation is not the
  plainest of the candidates, the plainest one is listed here, with the goal or the quality
  it fails. Do not invent an alternative to fill the section.
- **3.5 Feasibility and risks:** what could make the approach fail, and what you checked.
- **1. Summary:** add the approach in two or three sentences.
- **5. Boundaries:** record assumptions you confirmed. Propose non-goals and accepted risks as
  open questions.
- **9. Open questions:** a choice between alternatives that is the user's to make becomes a
  question with a recommendation. So does each refactoring of existing code that the research
  calls for (qualities.md, section 5).

Stay at this level. It names the components and what each is responsible for, not how they
work inside: no algorithms, no schemas, no field lists, no class names. When you need a detail
to judge feasibility, check it, and keep it for level 3.

**Check, then stop:**

- A reader of sections 1 to 3 can say what will be built, from which parts, with which
  technologies, and why not another way.
- Each component of 3.2 has one responsibility, and no two of them do the same work. Each
  component, technology and mechanism is needed by a goal of section 2 or by the question of
  a quality; what is not is removed, or proposed as deferred (qualities.md, section 2).
- Section 3 fits on about two screens.
- Sections 1 and 2 are unchanged, apart from the addition to the summary and corrections that
  a decision required.
- Every open question has a recommendation.

Set level 2 to "Written, awaiting approval" and stop with the closing message.

### 3. Write level 3: the detailed design

**Research.** Read the code that each component will touch, extend or replace, closely enough
to describe the behaviour exactly: the flows it joins, the data it reads and writes, the ways
it can fail, and every consumer of a contract it changes. Read the playbooks that match.

**Write** section 4, one subsection per component of 3.2 that is new, changed or consolidated,
in an order a reader can follow. When the components only make sense together, start with a
subsection that walks through the flow from end to end. Size the level to the task
(documents.md, section 8).

Each subsection opens with two or three sentences on what it covers, then describes what
applies:

- the behaviour, step by step;
- the data it keeps or passes on, as a logical model: the entities, the fields that matter,
  the states with the first and the final ones, and the transitions with what triggers them;
- its interfaces as a caller sees them: the operations, what goes in and comes out, the
  errors;
- what happens on failure, and the answer to the question of each quality of qualities.md,
  section 3, whose trigger holds for this component;
- what it shares with other components, which of them owns the shared part, and what it
  leaves to them.

For a refactoring, the subsection describes the structure after it and states that the
behaviour does not change. One that this closer reading of the code calls for is an open
question (qualities.md, section 5).

Explain an algorithm so that the reader can follow it without code: the steps, and one worked
example.

Also write:

- **6.1 Strategy:** which kinds of test will exist and what each kind proves, including the
  end-to-end suites or evaluation tools that the repository's instructions name.
- **7. Operations:** only what the design itself decides, such as a feature flag that gates
  the change or a new configuration value.
- **3.2:** the link from each row to its subsection. Do not make section 3 longer.
- **5. Boundaries:** propose the boundaries of single components as open questions.

Stay at this level. A proposed design may name technologies, libraries and data models, but
not the classes that will implement it. Exact types, constraints and signatures are level 4
and belong in the implementation plan.

**Check, then stop:**

- Every new, changed or consolidated component of 3.2 has its subsection and links to it.
- A reader who does not know the implementation could explain the algorithms, the flows and
  the behaviour of the interfaces from section 4 alone.
- Every failure leaves the data in a state that section 4 names.
- No rule or computation is described in two components, and each component can be tested
  without the others.
- The level is no longer than the task needs.
- Section 4 names no implementing class, and no exact column type or method signature.
- Every term beyond standard vocabulary is explained.
- Every open question has a recommendation.

Set level 3 to "Written, awaiting approval" and stop with the closing message.

### 4. Apply a change request

Follow stops.md, section 4. Find the highest level the request affects, correct it without
adding detail, then correct the levels below it. Record the request and its effect as a
decision in section 8.

When an implementation plan exists, do not edit it here. Set level 4 to "Out of date" in the
status, and say in the closing message which phases the change affects and that
`/plan-implementation` revises the plan.
