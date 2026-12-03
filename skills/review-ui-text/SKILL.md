---
name: review-ui-text
description: "Review the UI text in a set of translation files, one file per language, for the product's users: plain words without implementation terms, one term per concept, and translations that say the same thing naturally in each language. Settles the product's terms in a glossary first, then fixes findings at or above a severity bar in every language at once and lists the rest."
argument-hint: "<translation files or directory> [reference language] [keys or key prefixes] [bar=low|medium|high|critical] [glossary]"
disable-model-invocation: true
---

# Review UI text

Text that users cannot understand is a defect, even when the code behind it is right. This
skill reviews the messages that already exist, against the rules in
[../sdlc-method/ui-text.md](../sdlc-method/ui-text.md). `/write-ui-text` writes new messages by
the same rules.

## Arguments

- **Translation files** (required): the files, or a directory that holds them, one file per
  language. The skill assumes no layout and no format; it works with what it is given.
- **Reference language:** English when one of the files is English; otherwise the skill asks.
- **Scope:** keys or key prefixes to review. Without one, every message.
- **`bar=`** the lowest severity that gets fixed: `low`, `medium`, `high` or `critical`. The
  default is `medium`.
- **Glossary:** its path. Without one, the skill looks for it (ui-text.md, section 9).
- On a later run: **answers** to open questions by number, or a request to fix a finding that
  was left below the bar, for example "fix F4".

## Reads

- The translation files and the glossary.
- The repository's instruction files, style guides and product documents.
- The code that shows each message, as far as needed to know where and to whom it appears.

## Writes

- The glossary: new, or extended with the terms the files use.
- Fixes in the translation files, in every language at once. Text only: keys, placeholders,
  order and formatting stay as they are.
- No code changes. Nothing is staged or committed.

## Stops

- After the glossary, when a term or a convention needs the user's decision.
- After one review and one check of its own fixes.
- After each round of answers.

## Next

Nothing. `/write-ui-text` for new messages.

## Procedure

Paths are relative to this skill's directory. Open these files with the file-reading tool;
the shell may not be allowed to reach them. Read these first:

- [../sdlc-method/ui-text.md](../sdlc-method/ui-text.md): the rules for UI text, the glossary,
  the severity of a finding, and the checks;
- [../sdlc-method/review.md](../sdlc-method/review.md): what counts as a finding, the bar,
  fixing, rounds, and the closing message;
- [../sdlc-method/workspace.md](../sdlc-method/workspace.md), section 4: the repository's own
  rules.

### 1. Find out which run this is

Find the glossary (ui-text.md, section 9) and read its open questions.

| What exists | Do |
|---|---|
| No glossary, or a glossary without open questions | Steps 2 to 4, then 5 to 8 unless step 4 stops. |
| A glossary with open questions, and the reply answers them | Record the answers in the glossary, then steps 2, 3 and 5 to 8. A question still open: ask it as step 4 says, and stop. |
| A glossary with open questions, and no answers | Ask the questions as step 4 says, and stop. |
| This session already reviewed, and the reply holds answers or asks for a fix | Apply them, check as step 7, and stop. |

### 2. Read and check the files

Work out the language of each file, the format, and which file holds the reference language.

Check the files before you read their text (ui-text.md, sections 7 and 11): every file is
valid in its format, every language has the same keys, and every message has the same
placeholders and expressions in every language. A file that is not valid stops the review:
report it and do not repair it, unless the user asks for that. A missing key or a broken
placeholder is a finding of high severity.

Count the messages in scope. When there are more than a few hundred, split them by key prefix
or by screen, and when the session can run sub-agents, give each part to one (review.md,
section 7), with ui-text.md and the glossary as what to measure against.

### 3. Learn the product and its users

Read the repository's instruction files, README, product documents and any style guide: who
uses the product, and which screens are for administrators only.

Find where messages appear (ui-text.md, section 8). In a large scope, place first the messages
that look technical, vague or inconsistent. Every message you change has to be placed first.

### 4. Settle the glossary

The terms decide many findings, so they come before the messages.

1. Start from the existing glossary, if there is one.
2. From the reference language, collect the concepts: the things users work with, the actions
   that come back, and the statuses. For each, collect how every language names it across the
   files.
3. Look for one concept under several terms; one term for several concepts; a translation
   whose dictionary meaning suggests something else; an English term kept in some messages
   and translated in others; and mixed forms of address, capitalization or ellipses.
4. Write or extend the glossary. Record what the files settle consistently and correctly.
   Where the choice is the user's, write an open question with the options, the number of
   messages affected, and a recommendation.

When a question is open, stop here, before any message is reviewed. The closing message links
the glossary, puts its questions so that each can be decided from the chat alone
([stops.md](../sdlc-method/stops.md), section 3), and says: answer by number, then
run the skill again or reply in this session. When no question is open, go on, and name the
terms you recorded in the final closing message.

### 5. Review the messages

Review each message in scope against ui-text.md, sections 2 to 7, and the glossary: in the
reference language first, then in every other language against the reference. Write each
finding in the format of review.md, section 4, with the scenario and severity of ui-text.md,
section 10. A message you could not place is not changed; it goes on a list.

### 6. Fix at or above the bar

Fix the most severe findings first, by review.md, section 5:

- Change a message in every language in the same step: the reference text first, then each
  language written for its own reader (ui-text.md, section 6).
- Make the smallest change that removes the finding. Keep the key, the placeholders, the
  markup and the kind of message.
- A fix that would change what a message means, or what the product promises, is a question
  for the user, not a fix.
- A language you cannot write with confidence keeps its text, and is listed for a native
  speaker with the key and the new reference text.

### 7. Check the fixes

Run the checks of ui-text.md, section 11. Then make one pass over the fixes only (review.md,
section 6): does each read right in its place, and do the messages around it still agree with
it and with the glossary? Fix what this pass finds; do not start a second review.

### 8. Stop

Stop with the closing message of review.md, section 8. Under "Fixed", show each finding with a
table of its changes: key, language, before, after. Add two lists: the messages that could not
be placed, and the languages and keys that need a native speaker.
