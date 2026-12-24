---
name: clarify-design-doc
description: "Rewrite the language of an existing design doc so that a reader who comes from other work can follow it: the reasoning written out in full sentences, each section opened by what it is about, every ID and term explained. Keeps the structure and every detail, and checks that nothing was lost. Changes no facts and no code. Rewrites a sample first and stops for you to judge the style."
argument-hint: "<design doc> [sections] [notes | \"sample approved\" | feedback on the sample]"
disable-model-invocation: true
---

# Clarify design doc

Rewrites how a design doc is written, not what it says, by the writing standard of the
method. The result has the same sections and the same level of detail as the original: every
fact, condition, limit, number, name, link and reason is still there, explained so that a
reader can follow it.

The skill does not check the content. Whether the document still matches the code is the job
of `refresh-design-doc`, and how its sections are arranged is the job of
`restructure-design-doc`. Keeping the three apart keeps the result reviewable: after this
skill, every changed line means what the line before it meant.

## Arguments

- **Design doc** (required on the first run): its path. A product design doc is rewritten in
  the same way. A guide, a catalogue, a reference or a runbook is rewritten for its own
  reader.
- **Sections:** rewrite only these, for example `2 3` or `4.2`. By default, the whole
  document.
- **Notes:** what you find hard to follow in the document, or who else will read it.
- On a later run: **"sample approved"**, or your **feedback** on the sample.

## Reads

- The whole document, and the documents it links to as far as needed to explain a name or a
  term.
- The code, only to understand a passage well enough to explain it.

## Writes

- The document, rewritten in place. The committed version is the original: the diff shows
  every change, and the check compares against it.
- A check report in the closing message: how many statements were checked, every detail the
  script reports as missing or new and how it was resolved, and every explanation that needed
  a source outside the document.
- No change of content and no code changes. Errors in the content are reported, not
  corrected. The status block is not changed: the content is the same, so approvals stand.
- Nothing is staged or committed.

## Stops

- After a sample: the summary and one section, so that you can judge the style before the
  rest is rewritten.
- At the end, after the rest is rewritten and checked.

## Next

`/refresh-design-doc` with this skill's closing message, for a current design: it checks the
facts this rewrite added from outside the document against the code, and settles the
"Noticed, not changed" items.

## Procedure

Paths are relative to this skill's directory. Open these files with the file-reading tool;
the shell may not be allowed to reach them. Read these first:

- [../sdlc-method/writing.md](../sdlc-method/writing.md): the standard this skill applies.
  Read it in full; every rule in it is used here;
- [../sdlc-method/documents.md](../sdlc-method/documents.md): the levels and the layers, so
  that a rewrite does not move detail from one level to another;
- [../sdlc-method/existing-work.md](../sdlc-method/existing-work.md), section 1: document
  only, and how to report what you notice;
- [../sdlc-method/stops.md](../sdlc-method/stops.md), section 3: the closing message.

### 1. Find out which run this is

The document holds the state. Sections that differ from the committed version have been
rewritten in an earlier run.

| State | Do |
|---|---|
| The document has no uncommitted changes, and no sample was written in this session | Prepare and rewrite the sample: steps 2 to 5. |
| A sample exists, and the reply is "sample approved" | Rewrite the rest: step 6. |
| A sample exists, and the reply gives feedback on it | Apply the feedback to the sample, check it again (step 4), and stop as in step 5. Use the feedback for the rest of the document. |
| The document has uncommitted changes that are not a sample of this skill | Say so and stop. Ask the user to commit or stash them first: the committed version is the reference for the check, and the diff has to show only this rewrite. |

In a new session, the sample is the set of sections that differ from the committed version.
When the reply says "sample approved", go on with the sections that do not differ yet.

### 2. Prepare

- Save the committed version of the document into the session's scratch directory, with
  `git show HEAD:<path>`. This copy is the original for the check.
- Read the whole document, also when only some sections are to be rewritten. A section is
  explained for a reader who has read the sections above it, so you need to know what they
  say.
- List the names the reader meets: the IDs of decisions, questions, boundaries and cases, the
  code names, the terms and the abbreviations, each with its meaning as the document gives
  it. When the document does not give a meaning, look in the documents it links to and then
  in the code. When the meaning is still unclear, it becomes a question to the user; do not
  guess it.
- Note the notes of the invocation: they say what the user finds hard.

### 3. Rewrite a section

Before you change a section, list its statements in a scratch note: each fact, condition,
limit, number, reason and qualification such as "only", "at most", "unless" or "inferred, not
tested". This list is how the check in step 4 finds what the script cannot see.

Then rewrite the section by [writing.md](../sdlc-method/writing.md):

- **Change the language.** Open the section by saying what it is about and why it matters.
  Write out the steps of the reasoning and the words that connect them. Turn note-form text
  into full sentences, and split sentences that carry several facts. Put the point before
  its evidence. Explain each name where the section first uses it, and give later uses a few
  words of meaning. Move long table cells into prose under the table, keeping the row's ID.
- **Keep the content.** Every statement of your list stays, with its qualifications and its
  link. Keep the headings as they are, because other documents link to them. Keep the order
  of the sections, the code blocks and the diagrams. Within a section you may reorder
  sentences and paragraphs.
- **Add only explanation.** You may add what a name or a term means, how two stated facts
  connect, what a stated fact means for the reader, a sentence of orientation, and a made-up
  example of a behaviour the document states. When an explanation needs a fact that the
  document does not state, check the fact in a linked document or in the code, and list it in
  the report with its source. When you cannot check it, write the passage as clearly as the
  document allows, and ask.
- **Do not change the content.** Do not correct, update, shorten or summarize a statement,
  and do not move content to another section. Do not add detail of a deeper level: a
  section at level 2 stays at level 2, only clearer. A statement you believe is wrong is
  rewritten with its meaning unchanged, and reported under "Noticed, not changed".
- **Leave alone** the status block, the placeholders of sections that are not written yet,
  and the comments of the skeleton. In a catalogue, leave alone the lists of code pointers:
  where each entry lives in the code, its classes, methods, lines and tests. Rewrite the prose
  around them: what each entry is, why it exists, and its rules.

### 4. Check the section

1. **Statements.** Find each statement of your list in the new text, with the same meaning
   and the same qualifications. Put back what is missing.
2. **Details.** Run the bundled script, which compares the headings, link targets, inline
   code, IDs, upper-case names, numbers and code blocks of the two versions:

   ```
   python3 <this skill's directory>/scripts/compare_details.py <original> <document>
   ```

   Each detail it lists is a lead. Something that occurs fewer times than before was
   probably dropped: put it back, or note why it was right to remove it, for example a
   number now written in words because the sentence needs it. Keep numbers as numerals, so
   that the check stays useful, but explain the notation around them: "<30 s" becomes "less
   than 30 s", not both. Something new needs a source: the document itself, or the source
   you listed in step 3.
3. **Reading.** Read the section back as the reader ([writing.md](../sdlc-method/writing.md),
   section 7), and rewrite what fails.

### 5. The sample, and stop

The sample is the summary and the first section with substance: usually section 2, or the
first of the sections named in the invocation. Rewrite and check it by steps 3 and 4, and
stop.

The closing message follows stops.md, section 3. Instead of the questions of a level, it
holds:

- the sections rewritten, as links;
- one paragraph before and after, quoted in the chat, so that the user can see the change
  without opening the diff;
- the check of the sample, as in step 6;
- how to continue: reply "sample approved", or say what to change in the style, for example
  more or less explanation, or a passage that is still hard to follow.

### 6. Rewrite the rest, and stop

Rewrite and check each remaining section by steps 3 and 4, in the order of the document.
Then run the script on the whole document, and resolve every item it lists.

When the session can run a sub-agent, give a fresh one only the rewritten document, with no
other context, and ask it to explain the main sections back and to list what it had to
guess. Where its explanation differs from the document, or where it had to guess, a passage
is still unclear: rewrite it, and check it again by step 4.

The closing message holds:

1. **What was rewritten:** the document as a link, and the sections.
2. **The check:** how many statements were checked, and every detail the script still lists,
   each with the reason it is right. When the script lists nothing, say so.
3. **Explanations with an outside source:** each fact you added from a linked document or the
   code, with its source, so that the user can check it.
4. **Questions:** the passages whose meaning you could not settle, each as stops.md,
   section 3, says.
5. **Noticed, not changed:** statements that look wrong or out of date. Name
   `/refresh-design-doc` for a current design; for a proposed design, the skill that writes
   the level the statement belongs to.
6. **How to continue:** read the document, and look at the changes with
   `git diff --word-diff <path>`. A section the user does not want can be taken back from the
   committed version.
