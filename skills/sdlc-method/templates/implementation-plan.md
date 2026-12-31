<!--
SKELETON OF AN IMPLEMENTATION PLAN

Holds level 4 of a design (the implementation-ready detail), the phases, and the progress
notes. It is a temporary document: the closing step moves what must outlive it into the design
doc and leaves it uncommitted for the user to keep or delete.

File: plans/<task key>-<short-name>.md. The plans directory sits in the repository the same
way the directory of the design docs does. When a task spans several repositories, one of
them holds the plan.

How to fill it
- The part above section 1 is the short layer: where the work stands and what comes next. A
  session reads it first.
- Sections 1 to 5 are written once, when the plan is made. Sections "Phases", "Progress notes",
  6, 7 and 8 change during implementation, and section 9 with each review.
- A small task keeps the same sections with a few lines each. It may have only two phases:
  contracts, then the change.
- The task title in the status block is a few words, not the whole description.
-->

# Implementation plan: <title of the design>

> Level 4 of [<design doc title>](<relative path to the design doc>). Temporary: not committed
> when the work is closed.

## Status

| | |
|---|---|
| Task | `<KEY-123>` <task title> |
| Design doc | [<title>](<relative path>), level 3 approved on <YYYY-MM-DD> |
| Plan | Written, awaiting approval |
| Repositories | <repository> (holds this plan), <repository> |
| Next | Phase 1: Contracts |

<!-- States of the plan: "Written, awaiting approval", "Approved", "In implementation",
"Implemented", "Reviewed, bar <severity>". -->

## Phases

| # | Phase | Kind | Repositories | Builds on | State |
|---|---|---|---|---|---|
| | **Milestone 1: <what it delivers>** | | | | |
| 1 | Contracts | Contracts | <repositories> | | Not started |
| 2 | <Component> | Component | <repository> | 1 | Not started |
| 3 | <Component> | Component | <repository> | 1 | Not started |
| 4 | Integration | Integration | <repositories> | 2, 3 | Not started |

<!--
Kinds of phase
- Contracts: phase 1 whenever the change adds or changes a contract. Table definitions, data
  transfer objects, interfaces and abstract classes, API and JSON schemas, written as real
  code with no logic. A change that touches no contract has no such phase, and section 2 says
  so.
- Refactoring: existing code reshaped with no change of behaviour. Comes before the
  components that build on it, with the two exceptions of sdlc-method/qualities.md,
  section 6.
- Component: one component built in depth behind its contracts.
- Integration: components joined into the larger structure. Comes after its components.
- Verification: a run, not code, for example a validation on a local stack.

Milestone rows are optional and have empty cells. A large plan uses them; a verification phase
closes a milestone.

States of a phase: "Not started", "In progress", "Done" with its date.
Whether a phase is unstaged, staged or committed is read from git, not recorded here.
-->

## Progress notes

<!-- One entry about the latest work, by sdlc-method/git.md, section 3: "In progress" while it
is being done, "Last work" when it is done, or "None.". Rewritten before each piece of work and
at every checkpoint, so that a run that is cut off leaves behind what it was doing, and a fresh
or compacted session can continue from here alone. What lasts moves to section 6. -->

<!-- While work is in progress. The lines from "Earlier phases" on are for a phase; the fixes
of a review and a change to finished work need only "Now" and "Not this work". -->

**In progress:** <phase N: name, step k of m | fixes of the review of phases A-B | the answer
or request being applied>, <YYYY-MM-DD>

- **Now:** <what is being done at this moment>
- **Not this work:** <unstaged files that are not part of it, per repository, or "none">
- **Earlier phases:** <checked, not checked yet, or none to check>
- **Done:** <what is finished and verified>
- **Next:** <the next step>
- **Remaining:** <the steps after that>
- **Waiting for you:** <questions or reviews, or "nothing">

<!-- Between pieces of work: -->

**Last work:** <phase N, or the fixes of the review of phases A-B>, <YYYY-MM-DD>

- **Not this work:** <the same list>

## How to read this plan

| To learn | Read |
|---|---|
| Where the work stands | [Status](#status), [Phases](#phases), [Progress notes](#progress-notes) |
| What gets built, and in what order | [1. Overview](#1-overview) |
| The contracts to review before any logic exists | [2. Contracts](#2-contracts) |
| What one phase builds | Its section under [3. Phases in detail](#3-phases-in-detail) |
| How to try it and how it ships | [4](#4-testing-on-a-local-stack) and [5](#5-deployment-and-rollout) |
| What earlier reviews found and how it was fixed | [9. Review findings](#9-review-findings) |

## 1. Overview

<!-- At most fifteen lines: what gets built, in which repositories, in what order, and why in
that order. -->

## 2. Contracts

<!-- The exact contracts that phase 1 writes as code. Complete enough to review before any
logic exists. Leave out the subsections that do not apply. -->

### 2.1 Database

<!-- Each new or changed table: columns with data types, constraints, indexes, and the
migration that creates them, with any backfill of existing rows. -->

### 2.2 Data transfer objects and messages

<!-- Each object: fields with types, which are required, and validation rules. A field that
holds a nested structure, such as "metadata" or "config", has its shape defined too. -->

### 2.3 Interfaces and abstract classes

<!-- Each interface or abstract class: its methods with parameters and return types, and what
each method promises to its caller. -->

### 2.4 API and JSON schemas

<!-- Each endpoint or schema: path and method, request, response, error cases, and who may
call it. -->

## 3. Phases in detail

<!-- One subsection per row of the phase table. Someone who does not know the existing system
should be able to follow it. -->

### Phase 1: Contracts

<!-- Lists the files that hold the contracts of section 2, per repository. No logic. -->

### Phase <N>: <name>

- **Implements:** <links to the design doc sections>
- **Builds behind:** <the contracts of section 2 it implements or calls>
- **Exposes:** <what later phases use from it>

#### Changes

<!-- Per repository. New classes with their methods and fields. Changes to existing classes
and methods, named exactly. Configuration and build changes. -->

#### Tests

<!-- Every test by name. The scenario has the form "the system does X when Y happens". -->

| Test | Kind | Scenario |
|---|---|---|
| `<TestClass.testName>` | Unit | <the system does X when Y happens> |

#### Done when

<!-- Checkable conditions: a command and the result it must give, or a behaviour to observe. -->

#### Commit message

<!-- A suggested message in the repository's convention. The user commits. -->

## 4. Testing on a local stack

<!-- How to start the stack, what to configure, and the steps that show the change working end
to end, each with what to expect. The review of the implementation carries them out. -->

## 5. Deployment and rollout

<!-- How the change reaches the test, staging and production environments: order between
repositories, migrations, configuration, feature flags, any phased rollout, and how to roll
back. -->

## 6. Decisions, discoveries and changes of plan

<!-- One row per decision the user made about level 4, and per discovery or change of plan
during implementation, added as it happens. A row that changes the design is also applied to
the design doc, and the last column says where. -->

| Date | Phase | What was found or decided | Changed in this plan | Changed in the design doc |
|---|---|---|---|---|
| <YYYY-MM-DD> | <N> | <discovery or decision> | <section> | <section, or "no change"> |

## 7. Known unrelated failures

<!-- Checks or tests that fail without this change, each with the evidence that it fails on a
clean checkout. A session does not fix these; it confirms that the list is unchanged.
"None." when there are none. -->

## 8. Open questions

<!-- Questions about level 4 and about the implementation. Numbered P1, P2, ... and never
renumbered, so that they cannot be confused with the questions of the design doc. An answered
question is removed from here and becomes a row in section 6. "None." when there are none. -->

### P1. <The question>

- **Why it matters:** <what the answer changes>
- **Options:** <a>, <b>
- **Recommendation:** <option, with the reason>

## 9. Review findings

<!-- Written by each review of the implementation, so that a later review knows what was
found and how it was fixed. One subsection per review, the newest last, written before the
first fix. Every finding is listed, not only the fixed ones. Numbers F1, F2, ... continue
across reviews and are never reused. Statuses: "To fix", "Fixed", "Question", "Declined",
"Below the bar", and "Gone" for a finding that later changes removed. "None." before the first
review. -->

### <YYYY-MM-DD>: phases <A-B>, bar <severity>, <N> rounds

| # | Severity | Place | What is wrong, and its scenario | Status | Fix, or the reason it was not fixed |
|---|---|---|---|---|---|
| F1 | <severity> | `<file:line>` or <document section> | <what is wrong>; <scenario> | Fixed | <what changed, and the test that covers it> |
