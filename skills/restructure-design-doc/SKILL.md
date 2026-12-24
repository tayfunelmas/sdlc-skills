---
name: restructure-design-doc
description: "Rewrite one or more existing design docs into the layered structure without losing content: levels 1 and 2 with one stop, then level 3 with another. Removes leftover implementation-plan material and duplicated detail, and asks how to separate proposed from implemented design. A guide, catalogue, reference or runbook keeps its own form and is only tidied."
argument-hint: "<design doc> [more docs to merge] [notes | answers | \"outline approved\" | \"levels 1-2 approved\" | \"level 3 approved\"]"
disable-model-invocation: true
---

# Restructure design doc

Reorganizes an existing design doc into layered sections: short high-level sections first,
each pointing to the deeper ones. Several overlapping documents can be merged into one.

It changes how the content is arranged, not what it says. Whether the content still matches
the code is the job of `refresh-design-doc`.

## Arguments

- **Design doc** (required on the first run): its path.
- **More docs** to merge into the same result.
- **Notes:** what you want kept apart, or what is known to be out of date.
- On a later run: **answers** by number, **"outline approved"**, **"levels 1-2 approved"** or
  **"level 3 approved"**.

## Reads

- The documents to restructure.
- The code, as far as needed to tell implemented design from proposed design.

## Writes

- The restructured document from the design-doc skeleton: levels 1 and 2 in one run, level 3
  in the next. Until level 3 is approved it is a draft beside the original, and the original
  stays untouched. A document that is not a design doc is tidied in place instead (step 6).
- A content map in each closing message: where every section of the old document went, and
  what was removed as leftover plan material, and each sentence dropped as duplicated detail
  with its home.
- After the last approval: the facts of a dropped sentence that its home lacks, moved into
  that document.
- No code changes. Places where the document and the code disagree are reported.
- Nothing is staged or committed.

## Stops

- Before writing: it shows the new outline. When the document mixes proposed and implemented
  design, it says so and asks how to separate them.
- After levels 1 and 2, and after level 3.

## Next

`/refresh-design-doc`, to check the restructured document against the code. Then
`/clarify-design-doc`, when the moved text is still hard to follow.

## Procedure

Paths are relative to this skill's directory. Open these files with the file-reading tool;
the shell may not be allowed to reach them. Read these first:

- [../sdlc-method/existing-work.md](../sdlc-method/existing-work.md): document only, and how
  the levels apply to a current design;
- [../sdlc-method/documents.md](../sdlc-method/documents.md): kinds of document, what belongs
  at each level, the layers;
- [../sdlc-method/writing.md](../sdlc-method/writing.md): the writing standard, as far as
  moving the content needs it;
- [../sdlc-method/stops.md](../sdlc-method/stops.md): the closing message, replies and
  approval;
- [../sdlc-method/templates/design-doc.md](../sdlc-method/templates/design-doc.md): the
  skeleton.

### 1. Find out which run this is

The draft is a file beside the original, named like it with `.restructured` before the
extension, for example `pricing.restructured.md`.

| What exists | The reply or the arguments | Do |
|---|---|---|
| No draft | a document | Take stock and propose the outline: steps 2 and 3. |
| No draft | "outline approved", with answers, after step 3 in this session | Create the draft and write levels 1 and 2: step 4. For a document that is not a design doc, tidy it: step 6. |
| No draft | the choice to keep a mixed document as it is, after step 3 in this session | Write nothing. Name `/refresh-design-doc` for the implemented parts and `/clarify-design-doc` for the whole, and stop. |
| A draft with a level "Written, awaiting approval" | answers or questions | Handle them (stops.md, section 4), and stop. |
| A draft with levels 1 and 2 awaiting approval | "levels 1-2 approved" | Record it and write level 3: step 4. |
| A draft with level 3 awaiting approval | "level 3 approved" | Replace the original: step 5. |

### 2. Take stock of the content

Read every source document in full. First decide whether it is a design doc. A guide, a
catalogue, a reference or a runbook keeps its own form
([documents.md](../sdlc-method/documents.md), section 1): propose a tidy by step 6 instead of
an outline, and stop.

List the content of a design doc piece by piece, where a piece is a section, or a part of a
section that belongs elsewhere than the rest. For each piece note:

- **its level:** problem or purpose (1), overview (2), detailed design (3), implementation
  detail such as classes and file lists (the code map), or material of an implementation
  plan: phases, steps, progress markers, task lists;
- **its kind:** implemented, proposed and not implemented, or unclear. Check the code where
  the document does not say. A document that describes both without telling them apart is
  the common case, not the exception;
- **its place** in the new structure.

This list is the content map. The document is restructured without losing content, and the
map is how you and the user can tell.

When several documents are merged, also note where they overlap and where they contradict
each other.

### 3. Propose the outline, and stop

Show the user:

- the new outline: the sections of the skeleton, each with the pieces it will hold;
- the content map: old section, new place. Keep it to one line per piece;
- **what would be removed** as leftover plan material that no longer applies, piece by piece.
  No plan material is removed that the user has not seen on this list;
- **where proposed and implemented design are mixed,** with the evidence from the code, and
  the ways to separate them:
  - move the proposed parts into a proposed design doc of their own;
  - record them as deferred work in section 5 of the current design;
  - remove them, when they are obsolete;
  - keep the document as it is, when it says that it is a proposal and names the parts that
    are implemented. It is then not restructured: `refresh-design-doc` checks only the
    implemented parts, and `clarify-design-doc` rewrites the whole.
- contradictions between merged documents, each as a question.

Ask for the decisions, and stop. Write nothing yet.

### 4. Write the draft: levels 1 and 2, then level 3

Create the draft from the skeleton when it does not exist: the kind of document, the status
with the level table (levels 1 to 3), and placeholders.

Write levels 1 and 2 in one run, and level 3 in the next (existing-work.md, section 5), by the
mapping of documents.md, section 3, and for a current design by existing-work.md, section 4:

- **Levels 1 and 2:** sections 1, 2 and 3, the boundaries the old document states, the
  glossary.
- **Level 3:** section 4, and what the old document holds for sections 6, 7 and 11.

Rules for moving content:

- Move the content; do not rewrite its substance. Reword only as far as the new place and the
  writing standard need: a term explained where it first appears, a "will" removed from what
  is implemented.
- Put each piece at its level. Detail that sat in an overview goes down into section 4, and
  the overview keeps one sentence with a link. This is where the old document usually failed.
- Add nothing the old document does not say. Where a section of the skeleton, a reason or a
  boundary has no content, write "Not recorded." A missing reason or boundary may become an
  open question; it is not made up.
- Drop detail that has its home in another document ([documents.md](../sdlc-method/documents.md),
  section 1), and keep a sentence with a link. This needs no approval, but first find every
  dropped sentence at its home. When the home lacks the fact, or has only part of it, note the
  missing part and the section of the home that covers the topic; it is moved there after the
  last approval. Until then, keep it with its home in a comment at the top of the draft, so
  that a new session finds it. In the closing message, list each dropped sentence with its
  home and the line there that states it, or "to be moved".
- A statement you had to check against the code and found wrong is moved as it is and
  reported under "Noticed, not changed".

Then stop. The closing message (stops.md, section 3) includes the part of the content map
that this run placed, so the user can check that nothing was lost.

### 5. Replace the original

When level 3 is approved:

1. Check the content map once more: every piece is placed, on the removal list the user
   approved, dropped with its home named, or moved to another document. Name any piece that is
   none of these, and place it before going on.
2. Move each fact in the "to be moved" comment of the draft into its home, in the same words,
   and change nothing else there. Remove the comment. Name every document you changed in the
   closing message.
3. Replace the content of the original file with the draft and delete the draft file. The
   path of the document stays, so links to it keep working. Correct links to sections that
   moved.
4. When documents were merged: remove the other source documents and correct the links that
   pointed to them. Name each removed file in the closing message.
5. When the user chose a separate proposed design doc: it exists as its own file, named by
   the rules for proposed design docs, with the proposed parts in the skeleton.
6. Set the status of a current design by existing-work.md, section 4: remove the level table.

Name `/refresh-design-doc` as the next step.

### 6. Tidy a document that is not a design doc

A guide, a catalogue, a reference or a runbook is written for its own reader, and keeps its
own order and form: no skeleton, no status block, no code map. The tidy changes only:

- headings, where they do not say what their section holds;
- duplicated detail, by the rule of step 4, but only detail that the document's reader does
  not need;
- links: missing links to the homes of facts, and links to sections that moved.

Propose the changes and stop, as in step 3. After the approval, make them in place, without a
draft, move the facts that their homes lack in the same way as step 5, and name
`/refresh-design-doc` as the next step.
