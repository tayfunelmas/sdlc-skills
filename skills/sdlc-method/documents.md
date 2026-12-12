# Documents: kinds, layers and writing

The design doc and the implementation plan are written for a person who has to understand the
design, decide on it and steer it. That person reads faster than they can absorb, so the
documents are built to be read in layers: a reader stops at the depth they need and still
holds a correct picture.

## 1. The documents

| Document | Holds | Skeleton |
|---|---|---|
| Product design doc | For a feature users work with: what they see and do, and the prototype. Optional, and written first. | [templates/product-design.md](templates/product-design.md) |
| Design doc | Levels 1 to 3: problem analysis, high-level solution, detailed design | [templates/design-doc.md](templates/design-doc.md) |
| Implementation plan | Level 4, the phases and the progress notes. Temporary. | [templates/implementation-plan.md](templates/implementation-plan.md) |

The test documentation is part of the design doc: section 6 and Appendix A, from
[templates/test-documentation.md](templates/test-documentation.md).

A task may also leave documents that outlive it, such as a guide, a catalogue or a runbook.
When it leaves more than one on a subject, plan them as a set: one entry document that is read
first and explains the approach, how the others fit together and who reads which; one naming
pattern and folder for all of them; and their shared terms defined once, in the entry
document, and used the same way in each.

Each document also holds the state of the work in its status block: which level is approved,
which phase comes next. A skill reads the status first and writes it last.

## 2. Proposed or current, never both

A design doc is one of two kinds, and its first line says which. So is a product design doc.

- A **proposed design** describes a change that is not implemented yet.
- A **current design** describes a system as it is implemented.

New work always starts a new proposed design doc, also when the system it changes already has
design docs. Mixing the two kinds in one document is what makes a document impossible to
trust: the reader cannot tell what exists.

- In a proposed design, section 2 may describe how the system works today, because that is
  part of the problem analysis. Say "today" there. Sections 3 and 4 describe the system after
  the change.
- A current design describes what is. It has no "will", no phases, and no history of how the
  system got there.

## 3. Levels map to sections

| Level | Sections | Contains | Does not contain |
|---|---|---|---|
| 1. Problem analysis | 1 (problem part), 2 | Whether the problem is real, its cause, the flows and code locations involved, example scenarios, requirements, goals. A solution that the task itself asks for, stated as given. | The design of a solution: components, alternatives, trade-offs |
| 2. High-level solution | 1 (approach part), 3 | The approach, the main components and their responsibilities, the technologies down to the product, alternatives with trade-offs and feasibility | Algorithms, schemas, field lists |
| 3. Detailed design | 4, the approach of 6 | How it works: algorithms, logic, data and control flows, behaviour of interfaces, failure handling | The classes that will implement it; exact types and constraints |
| 4. Implementation-ready design | The plan | Classes, methods, fields, tables with types and constraints, tests by name, local testing, deployment, rollout | |

A level is finished and approved before the next one is written. The reason is the reader, not
the writer: detail can only be judged by someone who holds the level above it.

## 4. Layering

- **Add detail in new sections.** A deeper level is a new section that an earlier section links
  to. The earlier section stays short.
- **Correct, do not grow.** An earlier section changes only when a decision makes it wrong. A
  correction keeps its length and its level of detail.
- **Every section can be the last one read.** After any section the reader holds a picture
  that is less detailed, not wrong.
- **No detail without a path to it.** Each section of level 3 is linked from the overview in
  section 3. A detail section opens with two or three sentences that say what it covers.
- **Keep the top short.** The summary has at most ten lines. The solution overview fits on
  about two screens.

## 5. Writing for a human reader

- Write every document in English: the design doc, the plan, the test documentation, the
  review notes, and any file a skill keeps for its own use. This holds whatever language the
  user, the tracker issue, the code comments or the source documents use. Quote text in
  another language only where its exact words matter, and add a translation. A passage in
  another language in the source material never changes the language of the document.
- Explain the nontrivial parts in full sentences. Lists and tables are for things that are
  lists and tables.
- Explain every concept, term, abbreviation, technology and algorithm that goes beyond
  standard computer science vocabulary, where it first appears or in the glossary.
- Assume the reader knows neither the application's domain nor the system's history. Link to a
  specific section of another document instead of repeating it.
- Use one word for one thing, across every document of the task. Once a term is in the
  glossary, do not vary it, and do not use it for a second thing in another document.
- Prefer a concrete scenario to an abstract statement: this input, in this state, leads to
  this outcome. A claim such as "fast", "scalable" or "secure" names the mechanism behind it
  and a limit or a way to check it, or it is left out.
- Examples are made up. A document holds no credentials, tokens, personal or customer data,
  and no payloads copied from production: it is committed and read widely.
- Show a flow with more than a few steps as a numbered list or a diagram. Draw a diagram as
  text in the document, in Mermaid unless the repository uses another format, so that it is
  reviewed in the same diff as the prose. Give it one sentence on what it shows, use the
  names the text uses, and draw flows that differ, such as a failure path, as separate
  diagrams rather than one dense one.
- Write the latest state only. The document has no edit history, no "as discussed" and no
  reference to a conversation. What was decided, and why, goes into section 8.
- Separate what you verified from what you infer. A statement about existing code carries a
  link to that code, or it is labelled as an assumption. Name code in another repository by
  the repository's name and the path in it, or link to it on its host: a relative path across
  repositories breaks once the document is published.

## 6. Decisions and open questions

- An **open question** has a number that is never reused, the reason it matters, the options,
  each with what it gives and what it gives up ([stops.md](stops.md), section 3), and a
  recommendation with its reason. Ask what neither the code nor the documents can
  answer and what would change the design. Do not ask what the code can tell you. When one
  option closes a gap the work found, inside the task and within what the current phase can
  absorb, recommend it over deferring; recommend deferring only when the gap needs a design
  of its own, and say what deferring would leave open.
- When the user answers, the answer becomes a **decision**: a row in section 8, with the
  sections it changed. Change those sections in the same step, so that the text always
  reflects the decisions, and remove the question from section 9.
- Do not decide a question for the user. Where the document leaves something open, give a
  recommendation and ask.
- Section 8 holds the user's decisions. Your own choices of form, such as a file name or a
  short name for the task, are not decisions; mention them in the closing message.

## 7. Boundaries

Section 5 of the design doc records what the design does not try to do. Reviews measure the
work against it, so it is what lets a review end.

- **Non-goal:** something the design leaves out on purpose.
- **Assumption:** something the design relies on without ensuring it.
- **Accepted risk:** a known way to fail that is not worth preventing, with the reason.
- **Deferred:** work left for later on purpose.

Non-goals, accepted risks and deferred work are the user's decisions. Propose them as open
questions, and record them when the user agrees. An assumption that the code confirms can be
recorded directly, with the link.

Row B1 is the deployment state: whether the code and data that the change touches are already
released. It decides whether data migration and backward compatibility are needed at all.
Take it from the repository's instruction files when they state it; otherwise ask at level 1.

## 8. Small tasks

A one-line fix and a new subsystem go through the same levels and use the same sections. Only
the length differs. Do not skip a level because the task is small.

The size of a level follows the decisions the user has to make, not the skeleton. Every line
costs the reader attention, so write what is needed to understand and decide, and stop.

- For a fix that changes a few lines of code, a level is a few lines to a short paragraph per
  section, and the whole design doc stays near a hundred lines.
- Merge the subsections of sections 2, 3 and 4 into plain paragraphs when each would hold only
  a sentence or two.
- A component that does not change gets one sentence in the overview, not a subsection of its
  own in section 4.
- When a section has nothing to say, write that in one line, or leave the section out where
  the skeleton allows it. Do not explain at length why nothing applies.
