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

A task may also leave documents that outlive it, such as a guide, a catalogue, a reference or
a runbook. When it leaves more than one on a subject, plan them as a set: one entry document
that is read first and explains the approach, how the others fit together and who reads
which; one naming pattern and folder for all of them; and their shared terms defined in full
in the entry document and used the same way in each, which still explains a term in a few
words where it first uses it ([writing.md](writing.md), section 4). Such a document keeps its
own form, written for its own reader; it is not cast into the design-doc skeleton.

Each fact has one home: the document whose subject it is. Another document that needs the
fact keeps its own view of it, a sentence in its own terms, and links to the home for the
detail; it does not repeat the detail. A document written for another reader, such as a
contract for an outside party, keeps every rule that reader must follow.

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
- An older proposal that was implemented in part may stay a proposed design when it says so
  and names the parts that are implemented.
- A current design describes what is. It has no "will", no phases, and no history of how the
  system got there.

## 3. Levels map to sections

| Level | Sections | Contains | Does not contain |
|---|---|---|---|
| 1. Problem analysis | 1 (problem part), 2 | Whether the problem is real, its cause, the flows and code locations involved, example scenarios, requirements, goals. A solution that the task itself asks for, stated as given. | The design of a solution: components, alternatives, trade-offs |
| 2. High-level solution | 1 (approach part), 3 | The approach, the main components and their responsibilities, the technologies down to the product, alternatives with trade-offs and feasibility | Algorithms, schemas, field lists |
| 3. Detailed design | 4, the approach of 6 | How it works: algorithms, logic, data and control flows, behaviour of interfaces, failure handling | The classes that will implement it; exact types and constraints |
| 4. Implementation-ready design | The plan | Classes, methods, fields, tables with types and constraints, tests by name, local testing, deployment, rollout | |

A level is finished and approved before the next one is written, unless two levels share a
stop ([stops.md](stops.md), section 5). The reason is the reader, not the writer: detail can
only be judged by someone who holds the level above it.

## 4. Layering

- **Add detail in new sections.** A deeper level is a new section that an earlier section links
  to. The earlier section stays short.
- **Correct, do not grow.** An earlier section changes only when a decision makes it wrong. A
  correction keeps its length and its level of detail.
- **Every section can be the last one read.** After any section the reader holds a picture
  that is less detailed, not wrong.
- **No detail without a path to it.** Each section of level 3 is linked from the overview in
  section 3. A detail section opens by saying what it covers and why it matters.
- **Keep the top short by its scope.** The summary covers only the problem and the approach,
  in two short paragraphs. The solution overview fits on about two screens. When the top
  does not fit, move detail down a level; do not compress the sentences.

## 5. Writing for a human reader

Every document is written by the standard in [writing.md](writing.md): for a reader who comes
from other work, with the reasoning written out in full sentences, and read back as that
reader before you stop.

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

The size of a level follows the decisions the user has to make, not the skeleton. Write what
the reader needs to understand and decide, and stop. A small task has fewer topics, not denser
sentences: each topic that is written is explained in full.

- For a fix that changes a few lines of code, a level is a few lines to a short paragraph per
  section, and the whole design doc stays near a hundred lines.
- Merge the subsections of sections 2, 3 and 4 into plain paragraphs when each would hold only
  a sentence or two.
- A component that does not change gets one sentence in the overview, not a subsection of its
  own in section 4.
- When a section has nothing to say, write that in one line, or leave the section out where
  the skeleton allows it. Do not explain at length why nothing applies.
