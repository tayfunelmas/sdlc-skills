---
name: refresh-design-doc
description: "Check a current-state design doc against the code claim by claim, report where they disagree, and update the doc after you confirm. Also corrects code comments that state what the code does not do; changes no code."
argument-hint: "<design doc> [code scope] [notes | answers | \"update the doc\"]"
disable-model-invocation: true
---

# Refresh design doc

Brings a current-state design doc back in line with the code it describes. It changes what
the document says, not how it is structured; use `restructure-design-doc` for that.

## Arguments

- **Design doc** (required on the first run): its path.
- **Code scope:** the paths to check against, when the document does not make them clear.
- **Notes:** changes you already know about, or the closing message of
  `clarify-design-doc`, to check only what that rewrite added.
- On a later run: **answers** by number, or the confirmation to **update the doc**.

## Reads

- The design doc.
- The code and tests it describes, and the comments in them. A comment is a document too.

## Writes

- A drift report in the closing message. Each checked statement is one of: matches the code;
  differs from the code; describes something the code does not have; missing, because the
  code has behaviour the document does not mention; could not be checked.
- After the user confirms: the corrected document. It carries no review date and no review
  history: a date suggests that nothing is left to find.
- After the user confirms: corrected code comments. A comment that states what the code does
  not do is changed to what the code does. This is the only change to a source file: the
  diff holds comment lines only.
- No other code changes. Where the code looks wrong and the document or a comment right, it
  lists a possible bug in a code-issues list.
- Nothing is staged or committed.

## Stops

- After the drift report, to ask which side is right where that is not clear.
- At the end, after the document is corrected.

## Next

Nothing.

## Procedure

Paths are relative to this skill's directory. Open these files with the file-reading tool;
the shell may not be allowed to reach them. Read these first:

- [../sdlc-method/existing-work.md](../sdlc-method/existing-work.md): document only, and what
  the code can and cannot tell you (this skill also corrects comments, as step 6 says);
- [../sdlc-method/documents.md](../sdlc-method/documents.md): the layers, for the
  corrections;
- [../sdlc-method/writing.md](../sdlc-method/writing.md): how the corrections are written.

### 1. Find out which run this is

| State | Do |
|---|---|
| A document, and no report from this session | Check it and report: steps 2 to 5. |
| A document that `clarify-design-doc` rewrote, with its closing message | Check only the facts it added from outside the document and its "Noticed, not changed" items: steps 3 and 5 for those. |
| The report of this session, and a reply with answers or the confirmation | Correct the document: step 6. |

This skill is for a current design, and for a guide, catalogue, reference or runbook that
describes the system as built. When the document is a proposed design, say so and stop: a proposal is
not expected to match the code. When it is a proposal that names the parts already
implemented, check those parts only, and leave the proposed parts as they are.

### 2. Fix the scope of the code

Take the code scope from the document's code map, from the paths and names it mentions, or
from the invocation. When it is still not clear which code the document describes, ask, and
stop.

### 3. Check what the document says

Go through the document section by section and pick out each statement that can be checked:
a behaviour, a flow, a rule, a value, a data structure, an interface, a configuration key, a
listed test. Check it against the code and sort it:

| Result | Meaning |
|---|---|
| Matches | The code does what the document says. |
| Differs | Both describe the same thing, differently. |
| Not in the code | The document describes something the code does not have. |
| Could not check | A reason, a boundary, or something outside the code scope. |

Statements about reasons, non-goals and accepted risks cannot be checked against code. They
count as "could not check" and stay as they are.

While you read the code, also note each comment that states behaviour the code does not have.
Do not hunt for comments beyond the code you read for the document.

### 4. Check what the document leaves out

Go through the entry points of the code scope: public functions and classes, endpoints,
commands, jobs, message handlers, configuration keys, tables. Behaviour that the document
does not mention, and that a reader of the document would need to know, is **missing from
the document**. Leave out internal helpers and detail below the level the document works at.

### 5. Report the drift, and stop

Give the numbers first: how many statements were checked, and how many fell into each result.
Then list every item that is not a match, each with a number, the document section, the code
as a link, and what differs.

For each "differs", each "not in the code" and each wrong comment, say which side you take
to be right:

- Usually the code is right, because a current design describes what is. The document will
  change.
- Sometimes the document states the intent and the code looks like a mistake against it.
  Report this as a possible bug in a code-issues list (file and line, issue, scenario,
  severity), and do not investigate it further or fix the code. Correct the document and the
  comment to what the code does, unless the user says the document states the intent: a
  current design describes what is, and the bugs are revisited together.
- When you cannot tell, ask.

Put every item that needs the user's answer into one numbered list of open questions, each
with its options and a recommendation, and make it cover every reported possible bug or say
that an item is not a question. After the answers, the closing message names what is still
open, or that nothing is.

Say what you will change in the document and in the comments when the user confirms, and
stop. Change nothing yet.

When a full check of a design doc finds that about a third or more of the statements differ,
say that the document is too far from the code to patch, and recommend writing it anew with
`/document-component`.

### 6. Correct the document

After the user confirms, with their answers applied:

- Correct each statement where it stands, at its level of detail. Do not attach a list of
  changes to the document; it shows the latest state only.
- Add missing behaviour at the level where it belongs: a sentence in the overview when it is
  a main behaviour, a subsection in the detailed design, a row in the code map.
- Remove what the code does not have, unless the user says it is planned. Planned work goes
  into the boundaries as deferred, or into a proposed design doc.
- Keep items the user called a bug in the code-issues list; the document still describes
  the code.
- Correct each wrong comment where it stands, to what the code does, in the repository's
  comment standard from its instruction files. Change no code, and no comment that a tool
  reads: a lint or type directive, a build tag, a pragma, an example that is run as a test.
  Do not edit a file whose bytes matter at run time (existing-work.md, section 1); list its
  wrong comment instead. Check the diff of each source file: only comment lines may differ.
  Stage nothing.
- Add no "Checked against the code" row or review date, and remove one the document already
  has. Review history stays only where it records findings that are still open.

In the closing message, list the sections and the comments that changed, the possible bugs
that are still open, and what could not be checked.
