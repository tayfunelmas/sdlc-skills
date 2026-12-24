# Existing code and documents

Rules for the skills that bring existing work to the standard of new work:
`document-component`, `restructure-design-doc`, `refresh-design-doc`,
`clarify-design-doc` and `document-tests`. Their purpose is the user's understanding of a
system that was built before this method, or without it.

## 1. Document, do not change

- Write documents only. Change no code, no test and no configuration, and no code comment
  unless the skill says so.
- When you find a bug, a test that cannot fail, or a place where the code and a document
  disagree, report it in the closing message under "Noticed, not changed": the place as a
  link, what is wrong, and the scenario in which it matters. Do not fix it, also not when the
  fix is one character. The user decides what happens to it.
- Do not edit a file whose bytes matter at run time, even where the change is only a comment
  or a link: bundled data checked by a checksum, repeatable migrations, and schema comments
  (such as `COMMENT ON`) in migrations that have been applied. List such a file for the user
  instead. Plain SQL comments (`--`) in an applied migration may be corrected only when the
  user accepts that the migration tool's checksums be repaired afterwards.
- Stage nothing and commit nothing.

## 2. What the code can tell you, and what it cannot

Code shows what a system does. It does not show why: the reasons for a decision, the
alternatives that were rejected, what was left out on purpose, which risks were accepted.

- State what the code does as a fact, with a link to the code.
- A reason, a non-goal, an assumption or an accepted risk that you concluded yourself is
  **inferred**. Mark it where it stands with "(inferred)", and ask the user about it as an
  open question.
- Existing documents, code comments, commit messages and the tracker issues that commits name
  may hold the why. What you take from them is not inferred; name the source, since it may be
  out of date.
- When the user confirms or corrects an inferred statement, remove the mark, change the text,
  and record the answer in section 8 of the design doc.
- Do not invent a rationale to fill a section. "Not recorded." is a correct entry for
  alternatives nobody remembers.

## 3. Check what you write

A document that misstates the code is worse than no document. Check every statement about
behaviour against the code before it enters the document, and link it. Comments, TODOs and
existing documents say what someone meant, not what the code does: where they describe
behaviour the code does not have, report the mismatch and do not document the behaviour. When sub-agents read
for you, their reports are leads: check the key statements yourself.

## 4. The levels of a current design

A current design uses the design-doc skeleton and the same three levels, and has no level 4:
material of an implementation plan is removed, with the user's approval, or becomes deferred
work in section 5. The headings change where the skeleton speaks of a problem to solve:

| Level | Section of the skeleton | In a current design |
|---|---|---|
| 1 | 2. Problem | **2. Purpose and requirements** |
| | 2.1 What is wrong or missing | 2.1 What it is for: the need it serves, and who or what uses it |
| | 2.2 How the system works today | 2.2 How it fits into the system: its callers, what it depends on, the main flows through it |
| | 2.3 Example scenarios | 2.3 Example scenarios |
| | 2.4 Cause or Requirements | 2.4 Requirements: what it must do and under which constraints, as the code and the tests show |
| | 2.5 Goals | left out |
| 2 | 3. Solution overview | The approach as built, the components, the technologies. 3.4 holds only alternatives that a source or the user names. 3.5 becomes "Known limits and risks". |
| 3 | 4. Detailed design | How each component works, as built. Also 6.1, 7 and 11. |

- Section 5, the boundaries, is mostly inferred at first. Row B1 says that the component is
  released.
- Section 11, the code map, is the one place that names classes, files and paths. The
  sections above it describe behaviour and link to the code where a statement needs proof.
- While the document is being written, its status holds the level table with levels 1 to 3.
  When level 3 is approved, the level table is removed. The status gets no "Checked against
  the code" row and no review date: a date suggests that nothing is left to find.
- A current design is named after its component, without a task key.

## 5. One level at a time

A skill that writes or rewrites a design doc works as the design skills do: one level, a
stop, the user's approval, then the next level ([stops.md](stops.md)). The user rebuilds their
picture of the existing system level by level, which is the point of the exercise. Writing
the whole document in one run would recreate the document nobody can review.

A restructure writes levels 1 and 2 in one run with one stop, and level 3 after it. It moves
content that exists, and the purpose of a built component and its overview as built are short
and are judged together; level 3 is where the content is long enough to need its own review.

The size rule of [documents.md](documents.md), section 8, holds here too: the document of a
small component is short.

- For a component of a few hundred lines of code, each level fits on about one screen, and
  the finished document stays below about two hundred lines.
- Level 1 lists the requirements a caller relies on, usually five to ten. Conditions and edge
  cases belong to level 3.
- A link to the code proves a statement. One link per paragraph or list item is enough.
