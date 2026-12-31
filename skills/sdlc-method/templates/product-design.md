<!--
SKELETON OF A PRODUCT DESIGN DOC

Describes what users see and do in a feature, before its technical design: who it is for,
the concepts it shows them, the flows and the screens, and the prototype that makes them
tangible. It decides no API, schema or service: that is the technical design doc's work, and
section 7 hands over to it.

One skeleton serves two kinds of document, as the design doc does:
- a proposed product design: a feature that is not built yet;
- a current product design: a feature as users find it in the product.

How to fill it
- Copy the skeleton, fill the sections of the level being written, and delete the comments of
  the sections you fill.
- Keep the headings and their numbers. A section that is not written yet keeps a one-line
  placeholder: "Not written yet (level N)." Sections 5, 8, 9 and 10 have the same numbers and
  rules as in the design doc.
- A small feature uses the same sections with a few lines each.

Who writes what (design-product)
- Level 1: status, sections 1 (need part), 2, 5, 8, 9, 10.
- Level 2: section 3, the approach part of section 1.
- Level 3: section 4.
- Level 4: section 6 and the prototype, one slice at a time; section 7 when the prototype is
  approved.
- Closing (close-work): the document becomes a current product design.

File name: <task key>-<short-name>.md, where the repository keeps its product documents.
-->

# <Title in plain words: the feature>

> **Proposed product design.** This document describes a feature that is not built yet:
> what users will see and do. The technical design is in a separate design doc.

<!-- For a feature as built, use this line instead:
> **Current product design.** This document describes <feature> as users find it in the
> product.
-->

## Status

| | |
|---|---|
| Document | Proposed product design |
| Task | `<KEY-123>` <task title> |
| Repositories | <repository that holds this doc>, <frontend repository> |
| Prototype | Not built yet |
| Design doc | Not written yet |
| Open questions | <n>, see [9. Open questions](#9-open-questions) |

| Level | State | Date |
|---|---|---|
| 1. Users and requirements | Written, awaiting approval | <YYYY-MM-DD> |
| 2. Product model and flows | Not started | |
| 3. Screens | Not started | |
| 4. Prototype | Not started | |

<!--
States of levels 1 to 3: "Not started", "Written, awaiting approval", "Approved",
"Out of date".
States of level 4: "Not started", "In progress, slice <k> of <m>", "Built, awaiting
approval", "Approved", "Out of date".
Prototype row: the application and the route where it runs, once slice 1 exists.
Design doc row: a link to the technical design doc, once start-work has created it.
-->

## How to read this document

| To learn | Read |
|---|---|
| Who the feature is for and what it does, in five minutes | [1. Summary](#1-summary) |
| Whether the need is understood | [2. Users and requirements](#2-users-and-requirements) |
| What users will work with, and how they move through it | [3. Product model and flows](#3-product-model-and-flows) |
| What one screen shows and does | Its section under [4. Screens](#4-screens), linked from 3.4 |
| How to open the prototype, and what in it is sample data | [6. Prototype](#6-prototype) |
| What the technical design has to provide | [7. Handoff to the technical design](#7-handoff-to-the-technical-design) |

## 1. Summary

<!-- Two short paragraphs in plain words, for a reader who comes from other work. Level 1:
who needs what, and why. Level 2 adds the product approach. -->

## 2. Users and requirements

<!-- Level 1. An analysis of the need, not a copy of the source requirements. No concepts, no
screens yet. -->

### 2.1 Users and their need

<!-- The people who use the feature, by role, what each is trying to get done, and why it
matters to them. -->

### 2.2 What the product offers today

<!-- The surfaces that already touch this need: pages, navigation entries, related features,
with links to their code or documents. What users do today without the feature. -->

### 2.3 Example scenarios

<!-- Concrete cases: this user, in this situation, wants this outcome. -->

### 2.4 Requirements

<!-- What the feature must let users do. "Source" keeps the label of the source requirement,
so that each row traces back to it, also when the product uses a different name. -->

| ID | Requirement | Source |
|---|---|---|
| R1 | <what a user must be able to do> | <source document and its label> |

### 2.5 Goals and success measures

<!-- What the first version must achieve, and how the team will tell that it does. What it
leaves out goes into section 5. -->

## 3. Product model and flows

<!-- Level 2. What users work with, and how they move through it. No screen layouts, no
copy. -->

### 3.1 Concepts

<!-- The things users see and act on. "Is not" names the concept it could be confused with. -->

| Concept | Name users see | What it is | Is not |
|---|---|---|---|
| <internal term> | <customer-facing name> | <one sentence> | <the nearby concept> |

### 3.2 Rules that always hold

<!-- Invariants a user can rely on, for example "an edit to a shared item never changes a
customer's copy". -->

### 3.3 States

<!-- For each concept with a lifecycle: its states, the first and the final ones, what moves
it from one to the next, and who can. -->

### 3.4 Screens and navigation

<!-- Where the feature sits in the product's navigation, and each screen with one sentence of
purpose. Each row links to its section in 4. -->

| Screen | Purpose | Reached from | Detail |
|---|---|---|---|
| <name> | <one sentence> | <navigation entry or screen> | [4.1](#41-screen) |

### 3.5 User flows

<!-- The main flows as numbered steps or a diagram, each from where it starts to the outcome.
A failure or edge path is a flow of its own. -->

### 3.6 Alternatives considered

<!-- Other product models or placements, each with its trade-offs and why it is not the
recommendation. If there is no realistic alternative, say so in one line. -->

## 4. Screens

<!-- Level 3. One subsection per screen of 3.4, for a reader who has not seen the
prototype. -->

### 4.1 <Screen>

<!-- Cover what applies:
- purpose, and the question the screen answers for its user;
- the data it shows, and whether the product has that data today;
- the actions, and what each one changes;
- filters, and what they leave unchanged;
- states: empty, loading, error, and partial or uncertain data;
- status indicators and how each reads in words;
- links to other screens and existing pages;
- the existing page it follows, and where it departs from it;
- behaviour on a narrow screen, and with the keyboard;
- what is deferred. -->

## 5. Boundaries

<!-- As in the design doc: "Non-goal", "Assumption", "Accepted risk", "Deferred". A review
does not raise a finding that falls under a row of this table.
Row B1 is always the state of the backend: which data and actions the product can already
serve for this feature. It decides what the prototype fakes. -->

| ID | Kind | Applies to | Statement | Reason | Decided |
|---|---|---|---|---|---|
| B1 | Assumption | Whole design | <what the backend already serves, and what it does not> | <reason> | <YYYY-MM-DD> |

## 6. Prototype

<!-- Level 4. Written when the prototype starts, updated with every slice. -->

### 6.1 Where it runs

<!-- The application, the route, and how to start it locally with sample data. -->

### 6.2 Sample data

<!-- The one boundary behind which the prototype fakes the backend: its operations in product
terms, and what the sample data covers, including the uncertain and failing cases. Everything
outside this boundary is meant to stay in the product. -->

### 6.3 Slices

| # | Slice | Screens or flows | State |
|---|---|---|---|
| 1 | Sample data and entry point | <route, navigation entry> | Not started |
| 2 | <screen or flow> | <4.n> | Not started |

<!-- States of a slice: "Not started", "In progress", "Built" with its date. -->

<!-- Below, one entry about the latest work, by sdlc-method/git.md, section 3: "In progress"
while a slice or a change from feedback is being built, "Last work" when it is done. "None."
before slice 1. -->

**Last work:** <slice k>, <YYYY-MM-DD>

- **Not this work:** <unstaged files that are not part of it, per repository, or "none">

## 7. Handoff to the technical design

<!-- Written when the prototype is approved. What the technical design has to provide,
in product terms; no API, schema or service design. -->

- **Data each screen needs:** <per screen of 4, the data the sample-data boundary returns
  today>
- **Actions that need backend behaviour:** <per action, what must happen and persist>
- **Rules the backend must enforce:** <rules of 3.2 a client cannot guarantee>
- **To replace:** <the sample-data boundary of 6.2, and what else is temporary>
- **Open technical questions:** <for the design doc's level 1>

## 8. Decisions

| ID | Date | Level | Decision | Reason | Sections changed |
|---|---|---|---|---|---|
| D1 | <YYYY-MM-DD> | 1 | <what was decided> | <why> | <section numbers> |

## 9. Open questions

<!-- Numbered and never renumbered. An answered question becomes a row in section 8. "None."
when there are none. -->

### Q1. <The question>

- **Why it matters:** <what the answer changes>
- **Options:** <a>, <b>
- **Recommendation:** <option, with the reason>

## 10. Glossary

<!-- Every term of the domain the document uses. Where users see a different name than the
team uses, give both, and use the user's name in the product. -->

| Term | Name users see | Meaning |
|---|---|---|
| <term> | <customer-facing name> | <one or two sentences> |
