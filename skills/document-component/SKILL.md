---
name: document-component
description: "Write a current-state design doc for a component that is already implemented, from its code, one level at a time with a stop after each. Marks what it inferred and asks you for the reasons. Documents only: it reports bugs and mismatches and does not fix them."
argument-hint: "<component path or name> [where to write the doc] [notes | answers | \"level N approved\"]"
disable-model-invocation: true
---

# Document component

Writes the design doc of an existing component as a current design, with levels 1 to 3 in
layered sections. There is no implementation plan.

## Arguments

- **Component** (required on the first run): a path, or a name the repository uses for it.
- **Where to write the doc.** The default is the repository's design-doc directory.
- **Notes:** what to leave out, what you already know about the reasons.
- On a later run: **answers** by number, **"scope confirmed"**, or **"level N approved"**.

## Reads

- The component's code and tests, and the code that calls it.
- Existing documents, commit history and tracker issues, as hints for the reasons behind
  decisions.

## Writes

- A current-state design doc from the design-doc skeleton, one level per run.
- Marks on every statement about reasons, non-goals and accepted risks that was inferred and
  not confirmed by the user. The user's answers replace the marks.
- No code changes. Bugs, and places where code and existing documents disagree, are reported
  in the closing message.
- Nothing is staged or committed.

## Stops

- Before writing: it shows what it takes to belong to the component and asks the user to
  confirm the scope.
- After each level.

## Next

`/document-tests` for the test list. Later, `/refresh-design-doc` to keep the doc current.

## Procedure

Paths are relative to this skill's directory. Open these files with the file-reading tool;
the shell may not be allowed to reach them. Read these first:

- [../sdlc-method/existing-work.md](../sdlc-method/existing-work.md): document only, what is
  inferred, and how the levels apply to a current design;
- [../sdlc-method/documents.md](../sdlc-method/documents.md): the layers;
- [../sdlc-method/writing.md](../sdlc-method/writing.md): how the text is written, for a
  reader who comes from other work;
- [../sdlc-method/stops.md](../sdlc-method/stops.md): the loop of a level, the closing message,
  replies and approval;
- [../sdlc-method/workspace.md](../sdlc-method/workspace.md): the layout, the repository's own
  rules, where documents live;
- [../sdlc-method/templates/design-doc.md](../sdlc-method/templates/design-doc.md): the
  skeleton.

### 1. Find out which run this is

Find the layout (workspace.md, section 1). Look for a current design doc of the component
that this skill has started: its status holds the level table.

| What exists | The reply or the arguments | Do |
|---|---|---|
| No such document | a component | Find the scope: step 2. |
| No such document | "scope confirmed", after step 2 in this session | Create the document and write level 1: steps 3 and 4. |
| A document with a level "Written, awaiting approval" | answers or questions | Handle them (stops.md, section 4), and stop. |
| A document with level 1 or 2 awaiting approval | "level N approved" | Record it and write the next level: step 5 or 6. |
| A document with level 3 awaiting approval | "level 3 approved" | Finish the document: step 7. |
| A finished current design | | Say so, name `/refresh-design-doc` for keeping it current, and stop. |

### 2. Find the scope, and stop

A component is given by a path or a name, and its edges are rarely where the directory ends.
Work out what belongs to it:

- its entry points: public functions and classes, endpoints, commands, scheduled jobs,
  message handlers;
- the code behind them, the data it owns (tables, files, queues), its configuration and its
  tests;
- who calls it, and what it depends on.

Then stop and show the user:

- what you take to belong to the component, as a short list of areas with their paths, and a
  rough size;
- the neighbours you leave out, and anything you are unsure about;
- where the document will live and what it will be called (workspace.md, section 5);
- when the component is too large for one readable document, a proposal for cutting it into
  several, one per part.

Ask the user to confirm or correct the scope. Write nothing yet: a document built on the
wrong scope has to be thrown away.

### 3. Create the document

Copy the skeleton. Fill the status table: "Current design", the repositories, and the level
table with levels 1 to 3 only. Fill section 11, the code map, from the confirmed scope; it
records the scope for later sessions. Every other section gets its one-line placeholder.

### 4. Write level 1: purpose and requirements

Write section 2 with the headings of a current design (existing-work.md, section 4), and the
purpose in two or three sentences in section 1.

- Say what the component is for and who or what uses it. The need it serves is often a
  "why": take it from a source, or mark it as inferred.
- Describe how it fits into the system: its callers, what it depends on, the main flows
  through it.
- Give example scenarios that the tests or the callers show.
- List what it must do, and under which constraints, as the code and the tests show.
- Start section 5: row B1, and the boundaries you can already see, marked as inferred.
- Put every inferred statement into section 9 as a question, with what you concluded and
  from what.

Check, then stop:

- Every statement about behaviour links to code that you read.
- Every reason, non-goal and accepted risk either names its source or is marked "(inferred)"
  and has its question.
- The level says what the component is for and what it must do, not how it is built inside.

### 5. Write level 2: the overview as built

Write section 3, and add the approach to section 1.

- **3.1** how the component is built, in a few paragraphs.
- **3.2** its parts, each with one sentence of responsibility, and what passes between them.
- **3.3** the technologies it uses, down to the product. The reason for a choice is a "why".
- **3.4** only alternatives that a source or the user names. Otherwise "Not recorded.".
- **3.5** the known limits and risks: what the code visibly does not handle, and what the
  comments or the tests call out.

Stay at this level: no algorithms, no schemas, no field lists.

### 6. Write level 3: the detailed design as built

Write section 4, one subsection per part of 3.2, as `design-change` does for a proposed
design: the behaviour step by step, the data as a logical model, the interfaces as a caller
sees them, what happens on failure. Explain algorithms with a worked example. Describe
behaviour in the sections; classes, files and paths belong in the code map.

Also write:

- **6.1** which kinds of test exist and what each kind proves. The list of tests is the job
  of `/document-tests`.
- **7. Operations:** configuration, feature flags and deployment notes, as far as the
  repository shows them.
- **5. Boundaries:** the boundaries of single parts, marked as inferred, each with its
  question.
- **11. Code map:** brought up to date.

### 7. Finish the document

When level 3 is approved:

- Remove the level table. The document carries no "Checked against the code" row and no date.
- Statements still marked "(inferred)" stay marked, and their questions stay in section 9.
  Name them in the closing message; the document is honest about what nobody has confirmed.
- Name `/document-tests` as the next step.

### 8. The closing message of each stop

Use the closing message of stops.md, section 3, and add "Noticed, not changed"
(existing-work.md, section 1) when there is something to report.
