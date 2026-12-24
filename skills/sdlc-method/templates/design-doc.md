<!--
SKELETON OF A DESIGN DOC

One skeleton serves two kinds of document:
- a proposed design: a change that is not implemented yet;
- a current design: a system as it is implemented.
A document is one kind, never both.

How to fill it
- Copy the skeleton, fill the sections of the level being written, and delete the comments of
  the sections you fill.
- Keep the headings and their numbers. A section that is not written yet keeps a one-line
  placeholder: "Not written yet (level N)."
- A small task uses the same sections with a few lines each. Sections 6, 7, 10, 11 and
  Appendix A may be left out while they would be empty. Sections 1 to 5, 8 and 9 always stay.
  In a small task the subsections of 2, 3 and 4 may be merged into a few plain paragraphs.
- The task title in the status block is a few words, not the whole description.
- A deeper level is a new section that an earlier section links to. An earlier section is not
  made longer to add detail. It changes only when a decision makes it wrong.

Who writes what
- Level 1 (start-work): status, sections 1 (problem part), 2, 5, 8, 9, 10.
- Level 2 (design-change): section 3, the approach part of section 1.
- Level 3 (design-change): section 4, the test strategy in 6.1.
- Level 4 lives in the implementation plan, not here.
- Implementation (implement-phase): corrections from discoveries, the tests in section 6 and
  Appendix A.
- Closing (close-work): the document becomes a current design, sections 7 and 11 are filled.

File name: a proposed design doc is named <task key>-<short-name>.md. When the closing step
rewords it as a current design, it is renamed without the task key.
-->

# <Title in plain words: the change, or the component>

> **Proposed design.** This document describes a change that is not implemented yet. Sections 3
> and 4 describe the system as it will be after the change.

<!-- For a system as implemented, use this line instead:
> **Current design.** This document describes <component> as it is implemented.
-->

## Status

| | |
|---|---|
| Document | Proposed design |
| Task | `<KEY-123>` <task title> |
| Repositories | <repository>, <repository> |
| Implementation plan | Not written yet |
| Open questions | <n>, see [9. Open questions](#9-open-questions) |

| Level | State | Date |
|---|---|---|
| 1. Problem analysis | Written, awaiting approval | <YYYY-MM-DD> |
| 2. High-level solution | Not started | |
| 3. Detailed design | Not started | |
| 4. Implementation plan | Not started | |
| Design review | Not done | |
| Implementation | Not started | |

<!--
States of a level: "Not started", "Written, awaiting approval", "Approved", and "Out of date"
for a level whose basis changed after it was approved.
An answer to a question does not approve a level. Only an explicit approval does, and it is
recorded here with its date.
Design review: "Not done", or "Done, bar <severity>" with its date.
Implementation: "Not started", "In progress, see the plan", "Done", "Reviewed".

A current design has levels 1 to 3 only, and no level table once it is complete. Its status
table reads:
| Document | Current design |
It has no "Checked against the code" row and no review date (sdlc-method/existing-work.md,
section 4).
-->

## How to read this document

| To learn | Read |
|---|---|
| The problem and the approach, in five minutes | [1. Summary](#1-summary) |
| Whether the problem is understood | [2. Problem](#2-problem) |
| Whether the approach is right | [3. Solution overview](#3-solution-overview) |
| How one part works | Its section under [4. Detailed design](#4-detailed-design), linked from the overview |
| What this design does not try to do | [5. Boundaries](#5-boundaries) |
| What is tested and what is not | [6. Tests](#6-tests); every test is in [Appendix A](#appendix-a-test-list) |

## 1. Summary

<!-- Two short paragraphs in plain words, for a reader who comes from other work: no ID, code
name or number that the summary does not explain. Level 1 writes the problem: what goes wrong
or is missing, for whom, and why it matters. Level 2 adds the approach: what changes, and how
that solves the problem. Later levels add nothing here. -->

## 2. Problem

<!-- Level 1. An analysis of the problem, not a rephrasing of the task.
In a current design this section is named "Purpose and requirements": what the component is
for, what it must do, and how it fits into the system around it. -->

### 2.1 What is wrong or missing

<!-- Is the problem real? Who is affected, and how? What happens today, and what should happen?
When the task asks for a specific solution, state it here as given, and say which problem it
is meant to solve. -->

### 2.2 How the system works today

<!-- The control flow and the data flow that the problem touches, taken from the code. Name the
code locations or operational phases involved, with links. Describing today's behaviour here
is part of the analysis; it does not make the document a current design. -->

### 2.3 Example scenarios

<!-- Concrete cases: this input and this state lead to this outcome. -->

### 2.4 Cause

<!-- For a defect: what causes it, with the evidence. For a new capability, name this
subsection "Requirements" and list what the solution must do. -->

### 2.5 Goals

<!-- What a solution must achieve to count as done. What it must not try to do goes into
section 5. -->

## 3. Solution overview

<!-- Level 2. Short in scope, not in wording: the approach and its parts, explained in full,
without their detail. Each component links down to its section in 4. -->

### 3.1 Approach

<!-- The recommended approach in a few paragraphs: what changes, and why this way. -->

### 3.2 Components

| Component | Responsibility | Repository | New or changed | Detail |
|---|---|---|---|---|
| <name> | <one sentence> | <repository> | New | [4.1](#41-component-or-flow) |

<!-- "New or changed" is one of: "New", "Changed", "Reused" (used as it is), "Consolidated"
(one component in place of code paths that exist today: a refactoring, which the user
decides). A row that depends on an open question names it, as in "Consolidated (Q3)". -->

### 3.3 Technologies

<!-- The technologies to use, down to the specific product, each with the reason. -->

### 3.4 Alternatives considered

<!-- For each alternative: the idea, its trade-offs in terms of the qualities
(sdlc-method/qualities.md), its feasibility, and why it is not the recommendation. If there
is no realistic alternative, say so in one line. -->

### 3.5 Feasibility and risks

<!-- What could make the approach fail, and what was checked to believe it will work. -->

## 4. Detailed design

<!-- Level 3. One subsection per component or flow of 3.2. How the solution works, for a reader
who does not know the implementation: the algorithms, the logic, the data and control flows,
and the behaviour of the interfaces. A proposed design may name technologies, libraries and
data models here, but not the classes that will implement it. -->

### 4.1 <Component or flow>

<!-- Cover what applies: purpose; behaviour step by step; data it keeps or passes on; behaviour
of its interfaces as seen by a caller; what happens on failure; what it shares with other
components and what it leaves to them. Boundaries that apply only to this component are rows
in section 5 that name it. -->

## 5. Boundaries

<!-- What the design does not try to do, what it assumes, and which risks are accepted. A
review does not raise a finding that falls under a row of this table.
Kinds: "Non-goal", "Assumption", "Accepted risk", "Deferred" (left for later on purpose).
"Applies to" is "Whole design" or a component of 3.2.
"Statement" is one sentence of fact. "Reason" names what settled the row: the decision in
section 8 (D<n>), or the instruction file or code that states it. A "Deferred" row also says
where the work resumes, for example a step of the implementation plan.
Row B1 is always the deployment state: whether the code and data this change touches are
already released, and therefore whether data migration and backward compatibility are needed. -->

| ID | Kind | Applies to | Statement | Reason | Decided |
|---|---|---|---|---|---|
| B1 | Assumption | Whole design | <deployment state and what follows from it> | <reason> | <YYYY-MM-DD> |

## 6. Tests

<!-- The short layer of the test documentation, from the test-documentation skeleton:
6.1 Strategy, 6.2 Main tests, 6.3 Not covered. Level 3 writes 6.1. During implementation 6.2
and 6.3 are filled, and every test goes into Appendix A. -->

## 7. Operations

<!-- Configuration, feature flags, deployment, monitoring and operating notes. A proposed
design holds only what the design itself decides, for example that a feature flag gates the
change. The closing step fills the rest from the implementation plan. -->

## 8. Decisions

<!-- One row per decision, added when it is made. The affected sections are changed at the
same time, so the text always reflects the decisions. -->

| ID | Date | Level | Decision | Reason | Sections changed |
|---|---|---|---|---|---|
| D1 | <YYYY-MM-DD> | 1 | <what was decided> | <why> | <section numbers> |

## 9. Open questions

<!-- Numbered and never renumbered. An answered question is removed from here and becomes a
row in section 8. "None." when there are none. -->

### Q1. <The question>

- **Why it matters:** <what the answer changes>
- **Options:**
  - **(a) <option>.** <what it means>. *Gives:* <...>. *Gives up:* <...>.
  - **(b) <option>.** <what it means>. *Gives:* <...>. *Gives up:* <...>.
- **Recommendation:** <option, with the reason>

## 10. Glossary

<!-- Every term of the application's domain, and every technology or algorithm beyond standard
computer science vocabulary, that the document uses. -->

| Term | Meaning |
|---|---|
| <term> | <one or two sentences> |

## 11. Code map

<!-- Current design only. The one place where the document names classes, files and paths, so
that the sections above stay readable without the code. -->

| Component | Where it lives | Entry points |
|---|---|---|
| <component of 3.2> | <repository and path> | <classes, endpoints or commands> |

## Appendix A. Test list

<!-- Every integration and component test with its setup and its scenario, from the
test-documentation skeleton. Filled during implementation, one phase at a time. -->

