---
name: plan-implementation
description: "Write level 4 of a design as an implementation plan in the plans directory: a contracts phase first, refactoring in phases of its own, one phase per component, integration last, with tests by name, local testing, deployment and rollout. Stops for your approval. Also revises a plan, or builds one for work that is already partly implemented."
argument-hint: "[design doc | plan] [repository that holds the plan] [answers | \"plan approved\" | change request]"
disable-model-invocation: true
---

# Plan implementation

Writes the implementation plan: level 4 of the design, split into phases. The plan is a
separate, temporary file that `close-work` deletes at the end.

The phases follow from how a person builds and understands a system. The contracts come first,
because the user decides them and reviews them as real code before any logic exists. A
refactoring of existing code gets a phase that changes no behaviour, so that a reader can
check that nothing changed. Then each component is built on its own, so that it can be
understood and reviewed on its own. Integration comes last.

## Arguments

All are optional and may come in any order.

- **Design doc or plan:** its path. Without one, the documents of the current task are used.
- **Repository that holds the plan.** When the task spans several repositories and none is
  named, the skill asks.
- On a later run: **answers**, **"plan approved"**, or a **change request** against the plan.

## Reads

- The design doc. Level 3 must be approved.
- The code that will change, in every repository of the task.
- Changes that already exist for this design, to mark what is done.
- The playbook index, and only the playbooks that match this kind of task.

## Writes

- `plans/<task key>-<short-name>.md`, from the implementation-plan skeleton.
- The plan's link and the state of level 4 in the design doc's status.
- No code. Nothing is staged or committed.

## Stops

- After the plan is written.
- After each round of answers, with the plan corrected.

## Next

`/review-design`, then `/implement-phase`, or `/implement-plan` for every phase in one go.

## Procedure

Paths are relative to this skill's directory. Open these files with the file-reading tool;
the shell may not be allowed to reach them. Read these five files first:

- [../sdlc-method/workspace.md](../sdlc-method/workspace.md): the layout, the task, the
  repository's own rules, where documents live, playbooks;
- [../sdlc-method/documents.md](../sdlc-method/documents.md): the layers, which apply to
  the plan as they do to the design doc;
- [../sdlc-method/writing.md](../sdlc-method/writing.md): how the text is written, in the
  plan as in the design doc;
- [../sdlc-method/stops.md](../sdlc-method/stops.md): the closing message, replies and
  approval;
- [../sdlc-method/qualities.md](../sdlc-method/qualities.md): the qualities, which at this
  level decide how the classes are cut and where shared code lives; when existing code calls
  for a refactoring; and how a refactoring phase is kept apart;
- [../sdlc-method/templates/implementation-plan.md](../sdlc-method/templates/implementation-plan.md):
  the skeleton of the plan.

### 1. Find out which run this is

Find the layout and the task, then the design doc and the plan (workspace.md, section 5).
Read their status blocks.

| What exists | The reply or the arguments | Do |
|---|---|---|
| No plan; level 3 awaiting approval | "level 3 approved" | Record the approval (stops.md, section 4), then write the plan: steps 2 to 6. |
| No plan; level 3 not approved | anything else | Say what is missing, and stop. |
| No plan; level 3 approved | | Write the plan: steps 2 to 6. |
| A plan "Written, awaiting approval" | answers or questions | Handle them (stops.md, section 4), and stop. |
| A plan "Written, awaiting approval" | "plan approved" | Set the plan to "Approved" and level 4 in the design doc to "Approved" with the date. Name `/review-design` as the next step, and stop. |
| A plan that is approved or in implementation | a change request, or level 4 is "Out of date" | Revise the plan: step 7. |
| A plan that is approved or in implementation | nothing else | Report where the work stands and what comes next, and stop. |

Never write a new plan over one that has phases in progress or done.

### 2. Decide where the plan lives

Use workspace.md, section 5. When the task spans several repositories and the user has not
named the one that holds the plan, ask now, in one question.

### 3. Research

Level 4 names real things, so read them. In every repository of the task:

- the classes, methods, tables, migrations and configuration that the components of the design
  touch, and the conventions of the code around them;
- for each new class or method the plan would name, the existing code that already does the
  same or nearly the same;
- how tests are written, named and run, from the instruction files;
- how the change can be tried on a local stack, and how changes reach the test, staging and
  production environments;
- the playbooks that match (workspace.md, section 6);
- changes that already exist for this design: commits on the task branch, staged and unstaged
  changes.

### 4. Split the work into phases

- **Phase 1 writes only the contracts, as real code:** table definitions, data transfer
  objects, interfaces and abstract classes, API and JSON schemas. It contains no logic. Where
  code must exist for the build to pass, it is the smallest placeholder the language allows.
- **A refactoring phase** for each refactoring the design contains: it changes structure and
  no behaviour, and by default it comes before the components that build on it
  (qualities.md, section 6). Its "done when" condition is that the existing tests pass
  unchanged; it names those tests, and any test it adds first to pin today's behaviour.
- **Then one phase per component.** Each component is built in depth behind its contracts,
  with its tests. Order the phases by dependency.
- **Integration comes after the components** it joins: wiring, end-to-end tests,
  configuration, deployment files.
- **A verification phase** is added when the design calls for a run that is not code, such as
  a validation on a local stack with the user taking part.

A phase fits into one session and can be reviewed in one sitting. When a component is too
large for that, split it by behaviour, for example the normal path first and failure handling
second. Do not split by technical layer; a layer alone cannot be understood or tested.

Every phase leaves each repository building and its tests passing.

When a component spans repositories, so does its phase. Name the repositories of each phase,
and keep the order that separately released parts need, for example a server contract before
its client.

**Milestones.** When the design defines milestones, or the plan has more than about eight
phases, group the phases under milestone rows in the phase table. Each milestone is a result
the user can check, and its phases run in this order: components, then an integration phase
(guides, wiring), then a verification phase when the design calls for a run. Contracts stay in
phase 1 and serve all milestones. Name each milestone after what it delivers, and state in the
overview what it ends with. A small plan has no milestones.

A small task may need only two phases: the contracts, then the change. Do not add phases to
match the skeleton.

When the change adds or changes no contract, there is no contracts phase. Section 2 of the
plan then says so in one line and names the contracts that stay as they are. Point this out
in the closing message, so that the user confirms it with the plan.

**Work that is already partly implemented.** Map the existing changes to the phases. Mark a
phase "Done" only when its code exists and you checked its "done when" conditions. At most one
phase is "In progress": the first unfinished one that has code. Write what remains of it into
the progress notes, and list under "Not this work" the unstaged files that hold none of the
task's work ([git.md](../sdlc-method/git.md), section 3). Note in the sections of later phases
what already exists for them. Say in the closing message how you
worked out the state.

### 5. Write the plan

Copy the skeleton and fill it. Size the plan to the task (documents.md, section 8): the plan
of a small fix is short, and sections that do not apply say so in one line.

- **Status, Phases, Progress notes:** the short layer. Progress notes are "None." in a new
  plan, unless work is already partly implemented.
- **1. Overview:** what gets built, where, in what order, and why in that order.
- **2. Contracts:** exact and complete: names, types, constraints, required fields, error
  cases. The user decides contracts. Where the design leaves a name, a type or a constraint
  open, recommend one and make it an open question in section 8.
- **3. Phases in detail,** for each phase:
  - the design sections it implements;
  - the contracts it builds behind and what it exposes to later phases;
  - the changes per repository: new classes with their methods and fields, and changes to
    existing classes and methods, named exactly;
  - every test by name, with its scenario in the form "the system does X when Y happens";
  - "done when" conditions that can be checked, using the repository's own check and test
    commands;
  - a suggested commit message in the repository's convention.
- **4. Testing on a local stack** and **5. Deployment and rollout.** Keep them consistent with
  boundary B1 of the design. When the change is not released yet and needs no migration or
  rollback, say so in one line and give the reason.
- **7. Known unrelated failures:** "None known." unless your research found some.

Write signatures and behaviour, not method bodies. The plan tells an implementer what to
build; it is not the code. Someone who does not know the existing system should be able to
follow it, so say where things are and how they connect.

**Check the plan against the design:**

- Every subsection of section 4 of the design is implemented by some phase. List in the
  closing message any that is not.
- Every phase names the design sections it implements. The plan contains nothing that the
  design does not call for.
- The classes keep the cut of the design: each has one responsibility, and none reaches past
  a contract (qualities.md, section 2).
- No two phases build the same helper or rule. What several phases need is built once, in the
  earliest of them, and listed there under "Exposes".
- Each named test can run as the plan says: what it has to replace, such as an external
  service or the clock, is passed in.
- Every "done when" condition is something that can be run or observed.

**When the research shows that the design is wrong or incomplete,** do not repair it silently.
Correct a plain factual slip, such as a wrong name of something that exists, in the design
doc, and say so. A refactoring the design does not contain, which the research now calls for
(qualities.md, section 5), is an open question in section 8 when it stays inside one
component. Anything that changes behaviour, the approach or the components is a change
request: stop and name `/design-change`.

### 6. Update the design doc, then stop

In the status of the design doc, link the plan and set level 4 to "Written, awaiting approval"
with today's date. Then stop with the closing message (stops.md, section 3). Give this reading
order: the status and the phase table, the overview, the contracts, then the phases. Point out
that the contracts are where the user's decisions are.

### 7. Revise a plan

- Change the sections the request affects, and record the change in section 6.
- Do not rewrite a phase that is "Done". When finished work has to change, add a phase for
  the change and say so.
- Set the plan and level 4 in the design doc to "Written, awaiting approval", and say in the
  closing message which phases changed.
- When the request changes the design itself, stop and name `/design-change`; the design
  comes first.
