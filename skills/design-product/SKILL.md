---
name: design-product
description: "Design a user-facing feature before its technical design: write a proposed product design doc one level at a time (users and requirements, product model and flows, screens), then build an interactive prototype in the product's own frontend on sample data, one slice per run, meant to become the final frontend. Stops for approval after each level and slice, handles feedback on the prototype, and ends with a handoff to the technical design."
argument-hint: "[task key | \"description\"] [product design doc | sources] [answers | \"level N approved\" | feedback]"
disable-model-invocation: true
---

# Design product

The step before `start-work` for a feature that users see and work with. It settles what the
product does before anyone designs how the system does it: who the feature is for, the
concepts it shows, the flows, the screens, and a prototype that makes them tangible.

The prototype is not a mock-up to throw away. It is built in the product's own frontend, with
its components and conventions, and only its data comes from a temporary sample-data
boundary. The technical design that follows replaces that boundary with real services.

## Arguments

All are optional and may come in any order.

- **Task key or description,** on the first run. Without one, the key is taken from the task
  directory or the branch name.
- **Product design doc:** its path. Without one, the product design doc of the current task is
  used.
- **Sources:** requirement documents, examples or screenshots that state what is wanted, and
  the frontend application that will hold the prototype.
- On a later run: **answers** to open questions by number, **"level N approved"**, a
  **change request**, or **feedback** on the prototype: an observation or a screenshot.

## Reads

- The tracker issue and the sources.
- Every repository of the task: instruction files, product and design documents, and the
  frontend: navigation, routes, comparable pages, the design system, localization, tests.
- The playbook index, and only the playbooks that match.

## Writes

- A new proposed product design doc, from the product-design skeleton, one level per run.
- At level 4: the prototype in the frontend application, one slice per run, and section 6.
- No backend code, no API contracts, no database changes. Nothing is committed.
- Staged: the slice before, when a slice starts, and the last slice at the handover. The latest slice stays unstaged.

## Stops

- After each of levels 1 to 3.
- After each slice of the prototype.
- After each round of answers or feedback, with the document or the prototype corrected.

## Next

`/start-work`, with the product design doc, for the technical design of what the prototype
fakes. Its level 1 takes the approved product design as given.

## Procedure

Paths are relative to this skill's directory. Open these files with the file-reading tool;
the shell may not be allowed to reach them. Read these first:

- [../sdlc-method/workspace.md](../sdlc-method/workspace.md): the layout, the task, the
  tracker, the repository's own rules, where documents live, playbooks;
- [../sdlc-method/documents.md](../sdlc-method/documents.md): the layers, decisions, open
  questions and boundaries;
- [../sdlc-method/writing.md](../sdlc-method/writing.md): how the text is written, for a
  reader who comes from other work;
- [../sdlc-method/stops.md](../sdlc-method/stops.md): the loop of a level, the closing message,
  replies and approval;
- [../sdlc-method/templates/product-design.md](../sdlc-method/templates/product-design.md):
  the skeleton of the document and its levels.

Before level 4, also read [../sdlc-method/implementing.md](../sdlc-method/implementing.md)
and [../sdlc-method/git.md](../sdlc-method/git.md).

### 1. Find out which run this is

Find the layout and the task (workspace.md, sections 1 and 2), then the product design doc
(section 5). Read its status block.

| Status of the product design doc | The reply or the arguments | Do |
|---|---|---|
| None for the task | | Write level 1: steps 2 to 4. |
| A level awaiting approval | answers or questions | Handle them (stops.md, section 4), and stop. |
| Level 1 or 2 awaiting approval | "level N approved" | Record the approval, then write the next level: step 5 or 6. |
| Level 3 awaiting approval | "level 3 approved" | Record the approval, then start the prototype: step 7. |
| Level 3 approved, level 4 not started | nothing else | Start the prototype: step 7. |
| Levels 1 to 3 approved, level 4 "Out of date" | nothing else | Revise the slices in 6.3, set level 4 to "In progress, slice k of m", and go on with step 8. Keep the entry under 6.3. |
| Level 4 in progress or built, and the entry under 6.3 is "In progress" for a change from feedback | anything | Finish that change by step 9 and stop, so that the user sees it before a slice stages it. |
| Level 4 in progress or built, awaiting approval | feedback | Handle it: step 9. |
| Level 4 in progress | nothing else | Finish the slice that is "In progress", or else build the next one: step 8. When every slice is built, set "Built, awaiting approval" and stop. |
| Level 4 built, awaiting approval | "level 4 approved" | Hand over: step 10. |
| Level 4 built, awaiting approval | nothing else | Say that it awaits approval, and stop. |
| Any level approved | a change request | Apply it (stops.md, section 4). A change to levels 1 to 3 sets level 4 to "Out of date" and names the slices it affects. A change to the prototype is recorded as feedback is (step 9). |
| Level 4 approved | nothing else | Say so, name `/start-work`, and stop. |

### 2. Read the task and its sources

With a key, read the tracker issue (workspace.md, section 3). Read every source the
invocation names. Note each requirement with the label its source gives it, so that the
document can trace back to it.

The sources state what is wanted. Where they contradict each other, or an example contradicts
a rule, that is an open question; do not choose silently.

### 3. Learn the product as it is

Do not start by inventing screens. First learn what users already have, closely enough that
the feature will look like it was always part of the product:

- the navigation and the grouping of pages, and where neighbouring features sit;
- the pages that touch the same need, and the pages most like the ones the feature needs;
- the design system: its components, its tokens for colour, spacing and type, its patterns
  for lists, forms, dialogs, and empty, loading and error states;
- localization, roles and permissions, and how pages are tested;
- which data and actions the backend already serves for this need. That becomes boundary B1.

When a repository the feature needs is not in the task, name it and go on with what you have.

### 4. Write level 1: users and requirements

Place the document by workspace.md, section 5. Copy the skeleton and fill:

- **Status:** "Proposed product design", the task, the repositories, level 1 as "Written,
  awaiting approval" with today's date.
- **1. Summary:** who needs what, and why.
- **2. Users and requirements:** all subsections. Check what the sources claim about today's
  product against the product, and link to what you found.
- **5. Boundaries:** B1, the state of the backend. What the sources leave out is a non-goal.
  Propose deferring what the requirements do not need, as open questions: the smallest
  feature that works end to end comes first.
- **8, 9, 10:** decisions so far, open questions with recommendations, and the terms, with the
  name users see beside the team's term where they differ.

Check before you stop: the document names no concept model and no screen; every requirement
has its source; every open question has a recommendation; B1 is filled or asked. Stop with
the closing message.

### 5. Write level 2: product model and flows

**Research.** Look at how comparable features model the same kind of thing, and read the
matching playbooks.

**Write** section 3, and add the approach to section 1.

- **3.1 Concepts.** Keep concepts apart that differ in meaning, even when they look alike.
  What a thing is defined to be, where and when it is switched on, what happened when it
  ran, what a person did about it, and who was told are five different concepts in most
  features. Merge two only when the requirements show that they behave the same. Name each by
  what its users call it; the source labels stay in 2.4.
- **3.2 Rules that always hold.** Including the ones that keep concepts apart, for example
  that a notification sent does not mark a problem as solved.
- **3.3 States.** Where an outcome can be good, bad, uncertain or not computed, those are four
  states, not two: a missing result is never shown as a good one.
- **3.4 Screens and navigation.** Place the feature in the existing navigation, grouped the
  way neighbouring features are. Take only the screens the requirements need. A typical set:
  an entry point, a list or dashboard, a create and edit flow, a plain-language preview of
  what a setting will do, a detail view with its evidence, a minimal follow-up action.
- **3.5 User flows,** and **3.6 Alternatives considered.**

Prefer one shared screen frame with fields per type over a general-purpose builder: a builder
is a second product to design and test, and the requirements rarely need one.

Stay at this level: no layouts, no labels, no components. Check before you stop: a reader of
sections 1 to 3 can say what users will work with and how they move through it; section 3
fits on about two screens; every requirement of 2.4 is met by a flow. Stop with the closing
message.

### 6. Write level 3: screens

**Research.** For each screen, find the existing page it should follow and the components it
can use.

**Write** section 4, one subsection per screen of 3.4, with what the skeleton lists. Link each
row of 3.4 to its subsection.

- **Filters** are structured fields that can be combined and reset. They change what is shown,
  never what is stored or how anything behaves. Add free-text search only when a list cannot
  be used without it. A chart gives orientation and follows the filters; it shows what is
  stored and computes no results of its own.
- **Status** is always readable as text. Colour supports a label and never replaces it, and a
  colour that marks a type does not also mean severity.
- **Labels** use the names users see, from 3.1 and the glossary, and nothing else. Labels
  and messages follow [../sdlc-method/ui-text.md](../sdlc-method/ui-text.md).

Stay at this level: a screen names the existing page it follows and the design system
components it uses, but no new code. Check before you stop: every screen of 3.4 has its
subsection; every screen has its empty, loading and error states; no screen offers the same
action twice or repeats a heading. Stop with the closing message.

### 7. Start the prototype

Read the frontend application's instruction files and how its pages are built. Note the git
state of each repository (git.md, section 2).

Write section 6: where the prototype runs, the sample-data boundary, and the slices. Slice 1
is the boundary and the entry point; then one slice per screen or flow, in the order of the
main flow. When section 6 exists already, revise it and keep the entry under 6.3.

Build slice 1, by the rules of step 8: the sample-data boundary with its sample data, and the
route and navigation entry that lead to the feature. Then stop: the boundary is the
prototype's contract with the backend that does not exist yet, and the user reviews it before
screens are built on it.

The boundary follows these rules:

- It is one place, such as a service or a provider, that the screens call. It returns data in
  the shape the screens need, and its operations are named in product terms.
- It is marked as sample data, and nothing outside it fakes anything.
- It calls no backend endpoint that does not exist, and guesses no API. Data the backend
  already serves (B1) comes from the frontend's existing services instead.
- Its sample data covers the cases the screens must show: empty, many, uncertain, failed.

### 8. Build a slice

Build the screens of the next slice as production code, by the frontend's own conventions:

- its components, state handling, routing, permissions, localization and test identifiers;
- the design system and its tokens: no new visual language, and no colour, spacing or type
  written by hand where a token exists;
- keyboard access, visible focus and labels on every control; a layout that works in every
  mode of the application shell and on a narrow screen.

Before you change any code, stage the latest work by the entry under 6.3 (git.md, sections 1
and 3), mark the slice "In progress" and level 4 "In progress, slice k of m", and write the "In
progress" entry under 6.3 in its place. A slice that is already "In progress" was cut off: go
on with it, stage nothing, and keep the "Not this work" list of an entry of this slice.

The prototype has to be interactive enough to judge the flow. Every primary control changes
what the user sees; a change of type changes the fields; filters combine and reset; an action
moves the item through its states in the sample data. A button that does nothing, a repeated
heading or a placeholder layout makes the flow impossible to judge, so none is left in.

**Check the slice.**

1. Run the narrowest build, lint and tests that cover it, with the repository's commands.
2. When the session can drive a browser, open the slice and walk its flows, wide and narrow.
3. Compare what you see with section 4 and with the existing page each screen follows. Fix
   dead actions, repeated navigation, labels that differ from the glossary, route mismatches,
   translations missing in any locale, colours or spacing that bypass the tokens, and state
   that does not change as section 3.3 says.

**Keep the document true.** A term that changes is changed everywhere at once: the document,
the labels, the routes, the translation keys and the tests. A discovery that changes what the
product does is an open question, not a quiet fix.

Turn the entry under 6.3 into "Last work", then mark the slice "Built" in 6.3 and the status
as "In progress, slice k of m", or "Built, awaiting approval" after the last slice. Stop with
the closing message, adding: how to open the slice, the commands you ran and their results,
and what is sample data.

### 9. Handle feedback on the prototype

Find the template and the state that produce what the user describes before you change
anything. Record the feedback in the entry under 6.3 before your first edit, and stage
nothing (git.md, section 3). Make the smallest change that fixes it, and check
it as step 8 does.

Feedback that changes what the product does, rather than how a screen does it, is a change
request: correct the highest level it affects first (stops.md, section 4), then the
prototype. Stop with what changed.

### 10. Hand over to the technical design

Finish what is "In progress" under 6.3 first. Stage the latest work and set the entry to
"None." (git.md, sections 1 and 3). Write section 7 from section 6.2 and the screens: what
the technical design has to provide, in product terms. Do not design the API, the schema or
the services; that is the design doc's work, and its level 1 starts from this section. Record
the approval of level 4 last, so that a handover that was cut off is run again.

Stop with the closing message: the product decisions made, the screens built, what is sample
data and what needs the backend, and `/start-work` with this document as the next step.
