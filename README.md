# sdlc-skills

Skills for AI coding agents that make an agent design and build software in a way a person
can follow and steer. They are written for Claude Code and use few of its special features.

An agent produces design and code faster than a person can understand them. These skills set
the pace by the person: the agent finishes one level of detail, stops, and waits for approval
before it goes deeper. You invoke a skill with only what is specific to the task, and the
skill carries the method.

- [The method in one page](#the-method-in-one-page)
- [The lifecycle at a glance](#the-lifecycle-at-a-glance)
- [A task from start to close](#a-task-from-start-to-close)
- [Existing code and documents](#existing-code-and-documents)
- [UI text](#ui-text)
- [Improving the skills](#improving-the-skills)
- [Skill reference](#skill-reference)
- [Install](#install)
- [What the skills expect from a repository](#what-the-skills-expect-from-a-repository)
- [Repository layout](#repository-layout)

## The method in one page

### The problems it answers

| Problem | Answer |
|---|---|
| Detail arrives before understanding. The agent writes low-level design while you are still absorbing the approach. | One level of detail at a time, with a stop. |
| Documents cannot be read in layers. Each round rewrites every section with more detail. | Detail goes into new sections. Earlier sections stay short and link down. |
| Documents read like notes: every sentence is correct, but too compressed to follow without the writer's context. | Every document is written for a reader who comes from other work, with the reasoning written out in full sentences, and read back as that reader before each stop. |
| Code arrives as one piece. | Contracts first, then one component per phase, then integration. |
| The solution works but is hard to live with: logic written twice, a component with two jobs. | Every design is checked for a fixed set of qualities, and refactoring gets phases of its own. |
| Reviews do not converge. Every review finds something more. | A finding needs a realistic scenario and a severity, and the design's recorded boundaries are not reopened. |

### Principles

- **One level of detail at a time, with a stop.** The agent finishes a level and waits. It
  goes deeper only when you have approved the level. An answer to a question is not an
  approval; "level 2 approved" is.
- **Add detail in new sections; do not rewrite.** A later decision may correct an earlier
  section, but it does not make it longer.
- **Proposed or current, never both.** A design doc describes a change that is proposed, or a
  system as it is implemented.
- **Contracts before logic, components before the system.** You review tables, data transfer
  objects, interfaces and schemas as real code before any logic exists.
- **Check every design for the same qualities, and keep refactoring apart.** The qualities
  are simplicity, modularity, code sharing, maintainability, testability and robustness, and
  further ones such as concurrency or compatibility when the change calls for them. A
  refactoring of existing code is your decision, and it is built in a phase that changes no
  behaviour.
- **Record the boundaries and review against them.** The design states its non-goals,
  assumptions and accepted risks, so a review has a place to stop.
- **The same flow at every size.** A one-line fix and a new subsystem go through the same
  levels. Only the length differs.
- **The documents hold the state.** They record which level is approved and which phase is
  next. A new session learns where the work stands from the documents, not from an earlier
  conversation.
- **You control git.** The agent commits only after you confirm.
  It stages by one fixed rule: [what is staged](#what-is-staged).

### Four levels

| Level | Name | Lives in | Contains |
|---|---|---|---|
| 1 | Problem analysis | Design doc | Whether the problem is real, its cause, the flows and code locations involved, example scenarios, requirements. |
| 2 | High-level solution | Design doc | The approach, the main components, the technologies down to the product, the alternatives with their trade-offs. |
| 3 | Detailed design | Design doc | How the solution works: algorithms, logic, data and control flows, behaviour of interfaces. No implementing classes. |
| 4 | Implementation-ready design | Implementation plan | Classes with methods and fields, tables with types and constraints, tests by name, local testing, deployment and rollout. |

### Two documents

- **The design doc** holds levels 1 to 3. It lives inside the repository, next to the
  component it describes. New work always starts a new proposed design doc, also when the
  system it changes already has design docs. It also holds the boundaries, the decisions with
  their reasons, the open questions, and the test documentation.
- **The implementation plan** holds level 4, the phases and the progress notes. It lives in a
  `plans/` directory beside the design docs. Closing the work leaves it uncommitted, for you
  to keep or delete.

A feature that users work with can start one step earlier, with a **product design doc**:
what users see and do, in levels of its own, and a prototype in the product's frontend. The
design doc then takes the approved product design as given.

Both open with a status block and short sections that point to the deeper ones, so a reader
can stop at the depth they need. Both are written for a reader who comes from other work and
knows neither the application's domain nor the system's history: in full sentences, with the
reasoning written out, and with every name explained before it is used.

## The lifecycle at a glance

```
/design-product KEY-123      optional, for a feature users see:
                             users, product model, screens        stop after each
                             prototype on sample data             stop after each slice
/start-work KEY-123          level 1: problem analysis            stop
/design-change               level 2: high-level solution         stop
                             level 3: detailed design             stop
/plan-implementation         level 4: plan with phases            stop
/review-design               review of the documents              stop
/implement-phase   (repeat)  phase 1: contracts only              stop
                             one phase per session                stop after each
/review-implementation       review of code and documents         stop
  or, for a simple change:
/implement-plan              every phase, then the review         stops only for
                             one sub-agent per phase              your decisions
/close-work                  documents final                      stop
                             commit, merge main, push, pull requests,
                             changelog
/review-implementation comments
                             when comments come back on the pull  stop
                             requests; then /close-work again

work committed:  /update-from-main      at the end of a session:  /retro
```

Every skill ends its turn at a stop with the same kind of closing message: what was written,
what to read and in what order, what you need to decide, and the next command. Each question
explains the situation, the options and the recommendation well enough that you can decide
without reading the document first.

## A task from start to close

You type only what is specific to the task. In the same session you answer in plain words. In
a new session you type the command again, and the skill reads the documents to find out where
the work stands.

### 0. Optional: the product and its screens

```
/design-product KEY-123 docs/requirements/alerts.md
```

For a feature that users see and work with, decide what the product does before the system is
designed. The skill writes a product design doc one level per stop: the users and their
requirements, then the concepts users work with and the flows through them, then each screen.
Then it builds a prototype in the product's own frontend, with its components and
conventions, one slice per stop. Only the data is fake, behind one sample-data boundary. The
latest slice stays unstaged until the next one starts.

Give feedback on the prototype in plain words or as a screenshot. When it is right, reply
"level 4 approved". The skill writes what the technical design has to provide, and
`/start-work` takes it from there and designs what the prototype fakes.

### 1. Start: the problem

```
/start-work KEY-123
/start-work "Customers who order exactly 10 items do not get the bulk discount."
```

The skill reads the tracker issue, checks for work that already exists, investigates the
code, and writes level 1 into a new proposed design doc. You get an analysis, not a rephrasing
of the task: is the problem real, what causes it, which flows are involved. It does not design
a solution, although it states a solution that the task itself asks for.

You read section 2 of the document, answer the open questions by number, and reply
"level 1 approved" when the analysis is right. If the analysis shows the task is not worth
doing, you stop here and delete the document.

### 2. Design: the solution

```
/design-change
/design-change level 1 approved
```

One run writes one level. Level 2 gives the approach, the components and the alternatives.
After "level 2 approved", level 3 describes how each component works, without naming
implementing classes.

At both levels the agent checks the design for the qualities in `sdlc-method/qualities.md`.
When it finds existing code that should be reshaped first, for example two code paths that do
the same thing, it proposes the refactoring as an open question. You decide whether it is
part of the task.

At each stop you can also ask a question about what you read. The agent answers, and when
the document itself was unclear, it corrects the passage without adding detail.

For a small task, the agent may propose that two levels share one stop. You decide.

To change a level that is already approved, describe the change:
`/design-change the export must also support CSV`. The agent corrects the highest level the
change affects and the levels below it, and those levels need your approval again.

### 3. Plan: level 4 and the phases

```
/plan-implementation level 3 approved
```

The skill writes the implementation plan. Phase 1 holds the contracts and nothing else. A
refactoring you approved gets a phase of its own, which changes no behaviour and is proven by
the existing tests. Then comes one phase per component, and integration last. Each phase
names its changes, its tests and conditions that show it is done. When the task spans several
repositories, the skill asks which one holds the plan.

You read the contracts section first; that is where your decisions are. Reply
"plan approved".

### 4. Review the design

```
/review-design
/review-design bar=high
```

The skill reviews both documents for correctness, completeness and readability. It fixes
findings at or above the bar in the documents, turns findings that need your decision into
questions, and lists the rest without fixing them. The default bar is medium.

A simple finding is fixed also below the bar, here and in the review of the implementation, and
the closing message names it. Simple means that the fix is clear and needs no input from you,
stays inside the design, and is a document fix, a test fix, or a code fix small enough to need
no review of its own. A small finding that does need your input is listed and not fixed. To
have only the bar count, say so when you start the review.

### 5. Implement, one phase per session

```
/implement-phase
/implement-phase phase=3 Use the staging database snapshot for the migration test.
```

Start a new session for each phase. The skill checks the workspace, takes a short look at the
earlier phases, builds and tests the phase, and updates the plan, the design doc and the test
documentation. It never commits.

- **Phase 1** writes only the contracts as real code, and stops for your review.
- **The phase is marked "In progress" first,** and the agent writes into the plan what it is
  about to do before each piece of work. When a run is cut off, for example because your
  credits ran out, the plan shows what was half done, and the next run resumes it.
- **A long phase** is split into steps with checkpoints. At a checkpoint the agent stops; you
  compact the context and say "continue".
- **Anything else you type** is a special instruction for this phase.

The closing message explains how the component works and in which order to read the changes.

#### What is staged

A run leaves its changes **unstaged**, so `git diff` shows the latest work, and `git status`
its new files. The run that starts the next piece of work first stages the piece before it,
without asking: the next phase stages the last one, the review stages the last phase before
its first fix, the next prototype slice stages the last slice, and the handover of the
prototype stages the final one.

A phase, a prototype slice, the fixes of a review and a change from answers or feedback say so
before they change code: the progress notes of the plan, or for a prototype the product design
doc, read "In progress", and "Last work" once it is done. Half-done work is never staged or
committed unless you ask, and a resumed run stages nothing.

The record does not list the files of the work, which can be hundreds. Every unstaged file is
part of the latest work, except those it lists as "Not this work": files that already held
other changes when the work started. So an edit you make yourself after a phase is done is
staged with that phase. The plan is never staged. `/close-work` warns about every unstaged
file, asks where it comes from when it cannot tell, and stages what you confirm.

### 6. Review the implementation

```
/review-implementation
/review-implementation phases=1-3 bar=high
```

The skill reviews the code and the documents against the design, and for the whole work it
also runs the change by the steps in section 4 of the plan, because tests can pass while the
change does not work. What it cannot run is left for you. It fixes findings at or above the
bar, each with a test that fails without the fix, and simple ones below it, and lists the
rest. It records every finding, and the fix of each fixed one, in section 9 of the plan, so
that a later review does not raise them again and checks that the fixes still hold. Its
closing message lists the earlier findings that are still not fixed beside the new ones, so
that you can ask for any of them to be fixed, for example "fix F4". It runs two rounds by
default: one full review, then one check of its own fixes. It does not start another full
review on its own; that is a new invocation and your decision.

### 5 and 6 in one go, for a simple change

```
/implement-plan
/implement-plan bar=high
```

When the change is simple and you do not need to read each phase on its own, this skill does
what you would do between the phases. It runs each phase, and then the review, in a sub-agent
with a fresh context, as a new session per phase would.

After each run it answers the open questions that stay inside the approved design, when one
option is clearly better by simplicity, robustness and maintainability. Contracts, behaviour the
design describes, boundaries and scope stay yours. It stops only for a question whose answer
the remaining work depends on, for the manual parts of a verification phase, or when the work
is stuck. Each question explains itself, so you can decide from the chat alone.

At the end you get one report: how the change works, how to read it, the decisions the agent
made, the review's result, the checks, and the questions that could wait. The agent's
decisions are also in the plan, marked "Agent decision:". It never commits; `/close-work` is
yours to run.

### 7. Close

```
/close-work
```

The skill first asks what becomes of the proposed design doc: reworded as a current design, or
incorporated into the existing documents and removed. It brings the documents to their final
state and leaves the plan alone.

Then it stops and shows, per repository, what will be committed, the commit messages and the
pull request titles. After your go-ahead it commits, then merges the base branch in the way
`/update-from-main` does: it resolves conflicts, adapts the work where the incoming changes
require it, and waits for your confirmation of the merge. Then it pushes, creates or updates
the pull requests, and writes the changelog entry of the task in the tracker, merging it into
the changelog of the parent issues and the epic. The plan is never
committed and never part of a pull request: it stays on disk as the one uncommitted file, and
you copy, move or delete it.

Run `/close-work` again when later changes need to reach the pull requests and the changelog.
It also works for a task that never had a plan.

### 8. When comments come back

```
/review-implementation comments
```

The skill reads the comments and the failed checks on the task's pull requests. It treats
each one as a lead: it checks it in the code and against the design, then fixes a confirmed
defect that is at or above the bar or simple, declines what the design settled, with the
reason, or asks you. A wish for an improvement is your decision. The closing message shows
the outcome of every comment, with a drafted reply unless the comment waits for your
decision.

Nothing is posted until you say which replies to post. A reply that says something is fixed
waits until the fix is pushed, so run `/close-work` first, then say "post the replies", or
in a new session `/review-implementation comments post the replies`. The skill never
resolves a thread, requests a review or merges.

### During a task

- **`/update-from-main`** merges the base branch into the task branch of every repository,
  and refuses when any of them has uncommitted changes other than the plan. It resolves conflicts, including
  clashing migration versions and test identifiers, adapts the work and its documents, stages
  the result, and waits for your confirmation before it commits the merge.
- **A new session** needs no briefing. Type the next command; the next section explains how
  the skill finds out where the work stands.

### Where the state is kept

The agent remembers nothing between sessions. The state of a task is written into its two
documents, and every skill reads it before it does anything.

**The design doc** opens with its kind ("Proposed design" or "Current design") and a status
block:

| Row | Records |
|---|---|
| Task, Repositories | Which task the document belongs to, and where it touches the code. |
| Implementation plan | A link to the plan, once it exists. |
| Open questions | How many are waiting for you. |
| Levels 1 to 4 | Each level's state: "Not started", "Written, awaiting approval", "Approved" with its date, or "Out of date" when a change overtook it. |
| Design review | "Not done", or done with its date and bar. |
| Implementation | "Not started", "In progress, see the plan", "Done", or "Reviewed". |

**The implementation plan** opens with the same kind of block, with the details of the
implementation:

- **the plan's own state,** from "Written, awaiting approval" to "Reviewed";
- **the phase table,** with the state of each phase and a "Next" row;
- **the progress notes,** one entry about the latest work. "In progress": what is being done,
  and for a phase what is done, what remains and what is waiting for you. A session that was
  compacted or cut off, or a new one, continues from here. "Last work": the latest finished
  work, whose unstaged changes the next one stages.

Decisions, open questions and discoveries go into the documents when they happen, not at the
end. An approval is recorded only when you give it explicitly.

**How a skill uses this.** It finds the task from the task directory or the branch name, and
the documents from the task key. Then it reads the status blocks and picks what to do from
them. If you type the wrong command, it says what is missing and which command comes first:
`/implement-phase` with an unapproved plan, for example, stops and asks for the approval.

Where the changes sit (committed, staged or unstaged) is never written into a document. The
skills read it from git each time, because it changes without the documents changing.

A status block is only as good as its last edit. When the status and the content of a
document clearly disagree, the skill says so and asks before it writes.

## Existing code and documents

These skills bring work that was built before the method to the same standard. They write
documents only, except that `/refresh-design-doc` also corrects code comments that are wrong.
When they find a bug, or a place where code and a document disagree, they report it and do
not fix it.

Code shows what a system does, not why. Reasons, non-goals and accepted risks that the agent
concluded by itself are marked "(inferred)" in the document and asked as open questions. Your
answers replace the marks.

### Document a component that has no design doc

```
/document-component services/billing/invoicing
```

The skill first works out what belongs to the component and stops for you to confirm the
scope. Then it writes a current-state design doc, one level per stop: what the component is
for and what it must do, how it is built, and how each part works. You rebuild your picture of
the component level by level.

### Restructure a design doc that cannot be read in layers

```
/restructure-design-doc docs/design/ingestion.md
/restructure-design-doc docs/design/ingestion.md docs/design/ingestion-extension.md
```

The skill takes stock of the content and stops with a new outline, a map of where every piece
goes, the list of leftover plan material it would remove, and the places where proposed and
implemented design are mixed. After your decisions it writes the layered document in a draft
beside the original: levels 1 and 2 with one stop, then level 3, and it replaces the original
after the last approval. Detail that another document holds is cut to a sentence with a link,
after the skill has looked for each cut sentence there; a fact that the other document lacks
is added to it after the last approval. A guide, a catalogue, a reference or a runbook keeps
its own form and is only tidied. The skill moves content; it does not check it against the
code.

### Make a design doc easier to follow

```
/clarify-design-doc docs/design/ingestion.md
/clarify-design-doc docs/design/ingestion.md 2 4.3 "the cases in 2.2 are hard to follow"
```

The skill rewrites the language of a document that is correct but hard to follow: compressed
sentences, steps of the reasoning left out, IDs and names used without their meaning. It
keeps the sections, the content and the level of detail. It first rewrites the summary and one
section and stops, so that you can judge the style; after "sample approved" it rewrites the
rest. A bundled script compares the headings, links, code names, IDs and numbers of the two
versions, so that a detail that disappeared is found. The document must have no uncommitted
changes when the skill starts, so that the diff shows only the rewrite. It changes no facts:
statements that look wrong are reported, for `/refresh-design-doc`, which then checks them
and the facts the rewrite added from outside the document.

### Bring a design doc back in line with the code

```
/refresh-design-doc docs/design/stock.md
```

The skill checks the document statement by statement and reports the drift: what differs,
what the code does not have, and what the document leaves out. Where the code looks like the
mistake, it lists a possible bug and does not investigate it further. After you confirm, it
corrects the document, and the code comments that state what the code does not do. It changes
nothing else in the code, and no file whose bytes matter at run time, such as an applied
migration. The one exception is a plain SQL comment in an applied migration, when you accept
the checksum repair that the change needs.

### Document the tests

```
/document-tests services/billing/src/test docs/design/invoicing.md
```

The skill lists every integration and component test with its setup and its scenario, in the
form "the system does X when Y happens", and says what is not covered. The list goes into the
component's design doc: a short part in section 6 and every test in Appendix A. It runs to
the end without a stop.

## UI text

Two skills look after the text users read: labels, buttons, messages, notifications, and their
translations. They work on translation files, one file per language, wherever they are; you
name them. Both measure text by the same rules: what happened and what the user can do next,
in the user's words and not the system's, one term for one concept, and translations that say
the same thing as a native speaker would.

Product terms belong to the product, so they live in a glossary in its repository. It records
which word names each concept in each language, and whether a term such as "tenant" is
translated or kept in English, because its dictionary translation may suggest something else.
These choices are yours; the skills propose them as questions.

### Review the existing text

```
/review-ui-text src/assets/i18n
/review-ui-text src/assets/i18n settings. bar=low
```

The skill checks that the files are valid and that every language has the same keys and
placeholders. Then it settles the glossary and stops when a term needs your decision. After
your answers it reviews every message in its place in the code, fixes findings at or above
the bar in every language at once, and lists the rest. It changes text only, never keys or
code.

### Write new text

```
/write-ui-text "an error when the export fails, and a notification when it is done" src/assets/i18n
/write-ui-text "polish: 'Cannot delete, item in use'" languages=en,de,tr
```

From a description of the situation or from drafts, the skill writes each message in the
reference language and in every other language, reuses existing messages where they fit, and
adds the new ones to the translation files. Give feedback in plain words, or reply "approved".

## Improving the skills

The skills will not be right the first time, and a way of working changes.

```
/retro
/retro KEY-123
/retro last 3
/retro "plan-implementation: categorize each phase as Contracts, Refactoring, Component, Integration or Verification"
/retro docs/design/payments.md "the categories of the phases in the plan"
```

`/retro` reads sessions from the transcripts on disk, so it also sees what compaction removed
from the context. It looks for the places where you corrected the agent, instructions you
gave that a skill should have carried, questions that were needless or missing, and decisions
that reveal a general preference. It proposes changes and stops. It edits nothing in the
skills before you approve.

You can also give it the change directly: a note in your words, or a document whose structure
you like, with the section or the structure to capture. It learns the structure, not the
content, and asks when it is not clear what to capture.

**Each lesson has one of three homes:**

| Lesson | Home |
|---|---|
| About the method | A skill in this repository |
| A procedure that comes back, or a design preference for it | A playbook |
| A fact or decision about one system | That system's repository, not this one |

**Rules that keep the skills from growing without limit:**

- **Evidence.** Every proposal cites the moment in the session that motivates it.
- **Recurrence.** A lesson seen once goes into the lessons log,
  `~/.sdlc-skills/lessons.md`. It becomes a proposal when it is seen again, or at once
  when you state it as a standing rule.
- **Replace before adding.** A proposal removes, narrows or rewords text before it adds any.
- **Generalize.** Company content is removed before a lesson enters this repository.
- **Change the source.** Changes are made in the checkout named by `SDLC_SKILLS_DIR`. You
  review the diff and commit.

Claude Code deletes transcripts after 30 days by default. To look further back, raise
`cleanupPeriodDays` in `~/.claude/settings.json`.

**Playbooks** are step-by-step procedures for a kind of task that comes back, with the design
preferences that go with it. The ones about public technologies are in
[skills/sdlc-playbooks/](skills/sdlc-playbooks/); a skill loads one only when the task calls
for it. Playbooks about one project live in that project's repository.

## Skill reference

Every skill is a command that only you can start. Arguments are optional unless marked, and
may come in any order.

**New work**

| Command | What it does |
|---|---|
| `/design-product [task key or "description"] [sources]` | Writes a product design doc level by level, then builds a prototype on sample data, one slice per run. |
| `/start-work [task key or "description"]` | Analyzes the problem and writes level 1 into a new proposed design doc. |
| `/design-change [design doc] [answers, "level N approved", or a change request]` | Writes level 2, then level 3, one per run. Applies a change request to an approved level. |
| `/plan-implementation [design doc] [repository for the plan]` | Writes level 4 as an implementation plan with phases. Revises a plan. |
| `/review-design [bar=…] [focus]` | Reviews the design doc and the plan; fixes at or above the bar, and simple findings below it. |
| `/implement-phase [plan] [phase=N] [instructions]` | Implements one phase; resumes from the plan's progress notes. |
| `/review-implementation [phases=A-B or comments] [bar=…] [rounds=N]` | Reviews code and documents, and runs the change; fixes at or above the bar with tests, and simple findings below it. With `comments`, handles what came back on the pull requests. |
| `/implement-plan [plan] [bar=…] [rounds=N] [instructions]` | Implements every phase, then reviews, each in a sub-agent; asks you only what it cannot decide inside the design. |
| `/close-work [instructions]` | Finalizes the documents, then commits, merges the base branch in, pushes, handles pull requests and the changelog after your go-ahead. |

**Existing code and documents**

| Command | What it does |
|---|---|
| `/document-component <path or name>` | Writes a current-state design doc from the code, level by level. |
| `/restructure-design-doc <doc> [more docs]` | Rewrites design docs into the layered structure without losing content. |
| `/refresh-design-doc <doc>` | Reports where a design doc and the code disagree, and corrects the doc and wrong code comments after you confirm. |
| `/clarify-design-doc <doc> [sections] [notes]` | Rewrites the language of a design doc so that it can be followed, without changing its content or its detail. |
| `/document-tests <tests or module> [design doc]` | Writes the test documentation into the design doc. |

**UI text**

| Command | What it does |
|---|---|
| `/review-ui-text <translation files> [reference language] [keys] [bar=…] [glossary]` | Settles the product's terms in a glossary, then reviews the messages and fixes at or above the bar in every language. |
| `/write-ui-text "request" [translation files] [languages] [keys]` | Writes new messages, or polishes drafts, in every language, and adds them to the translation files. |

**Improving, and git**

| Command | What it does |
|---|---|
| `/retro [session id, task key, "last N", a note, or a document and what to capture]` | Proposes changes to skills, playbooks or project documents from what happened in sessions, or from a note or a document you give it. |
| `/update-from-main [design doc, plan or notes]` | Merges the base branch into every task branch and adapts the work. |

`bar=` takes `low`, `medium`, `high` or `critical`. The default is `medium`.

## Install

The skills are installed at user level, in `~/.claude/skills/`, so that they are available in
every project under their plain names.

### Link the skills (recommended)

Clone this repository, then run the link script from its root, on the `main` branch:

```sh
cd ~/GitHub/sdlc-skills        # where you cloned this repository
git switch main && git pull
scripts/link-skills.sh --dry-run   # see what would change
scripts/link-skills.sh
```

The script links every entry of `skills/` into `~/.claude/skills/`: eighteen skills and the
two shared folders, `sdlc-method` and `sdlc-playbooks`. The shared folders are not skills. The
skills read their common rules, the document skeletons and the playbooks from them, so they
must be linked too. A change to a file in the checkout takes effect without running the script
again.

Run it again after you pull, so the links follow the checkout:

- a new skill gets its link;
- the link of a skill that was deleted or renamed is removed, and a renamed skill is linked
  under its new name;
- links that are already right are left as they are.

The script touches only links that point into this checkout. Your other skills and links are
left alone. If one of them has the name of a skill in this repository, the script reports it
and does not replace it. A personal skill takes precedence over any other skill of the same
name, so remove or rename the old one, then run the script again. `--target DIR` links into
another folder.

### Or copy them

```sh
cp -R skills/* ~/.claude/skills/      # from the root of the checkout
```

A copy does not follow the checkout. Copy again after every change, including after `/retro`
has applied a change.

### Set the environment variables

| Variable | Meaning | Needed by |
|---|---|---|
| `SDLC_SKILLS_DIR` | The checkout of this repository. | `/retro`, which makes its changes there. |
| `GITHUB_DIR` | The directory that holds `main/` and the task directories (see [workspace layouts](#workspace-layouts)). | Only when a skill is started outside a task directory and has to find one by its task key. |

A skill that needs a variable that is not set stops and says which one. Work in a single
repository needs neither.

Set them in the `env` block of `~/.claude/settings.json`. Claude Code started from an editor
or the desktop does not reliably see variables from a shell profile.

```json
{
  "env": {
    "SDLC_SKILLS_DIR": "/Users/you/GitHub/sdlc-skills",
    "GITHUB_DIR": "/Users/you/work"
  }
}
```

### Allow the skills to read their shared files

With linked skills, a shared file is reached through a link in `~/.claude/skills/` that
points into the checkout. Claude Code checks both places, so without a permission it asks
before each read. Allow reading in both, in `~/.claude/settings.json`, and allow `/retro` to
write its lessons log:

```json
{
  "permissions": {
    "allow": [
      "Read(~/.claude/skills/**)",
      "Read(~/GitHub/sdlc-skills/**)",
      "Edit(~/.sdlc-skills/**)"
    ]
  }
}
```

Replace the second path with the place of your checkout. Both read rules are needed; the
rule for the checkout alone is not enough. The lessons log is kept in `~/.sdlc-skills/` and
not under `~/.claude/`, because Claude Code asks for approval at every write there.

### Check the install

Start a new session and type `/start-work`; the command should be offered. If it is not, run
`/reload-skills`, or reload the editor window.

## What the skills expect from a repository

The skills carry the method. Each repository carries its domain and its conventions, and the
skills read and follow them.

- **Instruction files** for agents, such as `AGENTS.md` or `CLAUDE.md`: test and check
  commands, comment standard, commit message and pull request title format, where design docs
  live, and whether the system is already released.
- **A place for design docs,** for example `docs/design/` or a `design-docs/` directory beside
  a service. Plans go into a `plans/` directory beside it. `/design-product` also needs a
  place for product documents, such as `product-docs/`.
- **A glossary of UI terms,** for `/review-ui-text` and `/write-ui-text`. When there is none,
  `/review-ui-text` creates one beside the translation files.
- **A tracker integration** in the session, when tasks have tracker keys: tools or a
  command-line client for reading issues and for writing the changelog field.
- **The `gh` command,** for pull requests on GitHub.

Where a repository says nothing, the skills use defaults: Conventional Commits with the task
key for commit messages and pull request titles, and `main` as the base branch.

### Workspace layouts

A skill works out by itself which of two layouts it is in.

- **A task directory** with one git worktree per repository, each on a branch named after
  the task, beside the main-branch checkouts:

  ```
  <root>/main/<repository>      main-branch checkout
  <root>/<task>/<repository>    worktree of the task
  ```

  A skill then works across all repositories of the task. This repository does not ship a
  tool that creates the layout.

- **A single repository,** a plain checkout with nothing around it.

## Repository layout

```
skills/
  design-product/  start-work/  design-change/  plan-implementation/  review-design/
  implement-phase/  implement-plan/  review-implementation/  close-work/
  document-component/  restructure-design-doc/  refresh-design-doc/  clarify-design-doc/
  document-tests/
  review-ui-text/  write-ui-text/
  retro/  update-from-main/
  sdlc-method/       rules shared by the skills, and the document skeletons
  sdlc-playbooks/    playbooks about public technologies, with an index
scripts/
  link-skills.sh     links the skills into ~/.claude/skills and keeps the links in step
tests/
  run_scenarios.py   runs skills in scratch repositories and checks where they stop; costs tokens
  gh_stand_in.py     takes the place of the gh command, so that no run reaches a real host
  base/  states/     the scratch repository, and the states of a task it can be put into
```

Each skill is a directory with a `SKILL.md`. Its first part is the contract: arguments, what
it reads and writes, where it stops, and what comes next. The second part is the procedure.

| Shared file | Holds |
|---|---|
| `sdlc-method/workspace.md` | Finding the layout, the task, the tracker issue and the documents |
| `sdlc-method/documents.md` | Kinds of document, levels, layers, size |
| `sdlc-method/writing.md` | How the documents are written: for a reader who comes from other work, with the reasoning written out |
| `sdlc-method/stops.md` | The loop of a level, the closing message, approval |
| `sdlc-method/git.md` | What an agent may do in git |
| `sdlc-method/implementing.md` | Rules for changing code |
| `sdlc-method/coding-behavior.md` | General coding behaviour: think first, keep it simple, change only what is needed, verify against a goal |
| `sdlc-method/qualities.md` | What a design is checked for besides its goals, and how refactoring is kept apart |
| `sdlc-method/review.md` | What counts as a finding, severity, the bar, rounds |
| `sdlc-method/existing-work.md` | Rules for documenting existing code |
| `sdlc-method/ui-text.md` | Rules for UI text and its translations, the glossary, findings in text |
| `sdlc-method/templates/` | Skeletons of the design doc, the product design doc, the plan, the test documentation, a playbook and the lessons log |

### Other agents

The skills are plain Markdown in the Agent Skills format, and most of what they say does not
depend on Claude Code. Four things do:

- `disable-model-invocation` in each skill's header makes the skill a command that only the
  user can start. Another agent may ignore it.
- `/retro` reads Claude Code's transcripts and uses its session id.
- `/implement-plan` needs sub-agents that start with a fresh context and can read files,
  run commands and edit code.
- The stops rely on the agent ending its turn. An agent that keeps going has to be told to
  stop by other means.
