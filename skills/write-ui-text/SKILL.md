---
name: write-ui-text
description: "Write new UI text and its translations: labels, buttons, messages, notifications, empty states, confirmations. From a description of the situation, a list of the messages needed, or drafts to polish, it finds the wording the product's users understand, in the reference language and every other language the product supports, using the product's glossary and existing messages. Adds the messages to the translation files when they are given, and stops for feedback."
argument-hint: "\"request\" [translation files or directory] [languages] [keys or key prefix] [feedback | approved]"
disable-model-invocation: true
---

# Write UI text

New text is cheapest to get right before the code shows it. This skill writes messages by the
rules in [../sdlc-method/ui-text.md](../sdlc-method/ui-text.md), in every language at once, so
that no language is left behind or translated word by word later. `/review-ui-text` reviews
the messages that already exist.

## Arguments

- **Request** (required on the first run): the situation and what is needed ("an error when
  the export fails, and a success notification"), or drafts to polish. It may name the screen
  or the code where the text will appear.
- **Translation files:** the files, or a directory that holds them, one file per language. The
  skill learns the existing terms and style from them and adds the new messages to them. It
  assumes no layout and no format.
- **Languages:** the languages to write when no files are given. Without files and languages,
  the skill asks.
- **Keys:** the keys or a key prefix for the new messages. Without them, the skill names the
  keys by the conventions of the files.
- On a later run: **feedback** in plain words, **answers** to open questions by number, or
  **"approved"**.

## Reads

- The request, the translation files and the glossary.
- The repository's instruction files and style guides.
- The code where the text will appear, when the request names it or it can be found.

## Writes

- With translation files: the new messages in every file, beside the related keys and in the
  files' own formatting, and new terms in the glossary when the repository has one. Existing
  messages are not changed.
- Without translation files: the messages in the closing message only.
- No code changes. Nothing is staged or committed.

## Stops

- After the messages are written.
- After each round of feedback or answers.

## Next

Nothing. The closing message names the keys for the code to use.

## Procedure

Paths are relative to this skill's directory. Open these files with the file-reading tool;
the shell may not be allowed to reach them. Read these first:

- [../sdlc-method/ui-text.md](../sdlc-method/ui-text.md): the rules for UI text, the glossary,
  and the checks;
- [../sdlc-method/stops.md](../sdlc-method/stops.md), sections 2 to 4: what a stop is, the
  closing message, and replies;
- [../sdlc-method/workspace.md](../sdlc-method/workspace.md), section 4: the repository's own
  rules.

### 1. Find out which run this is

| The invocation or the reply | Do |
|---|---|
| A request | Steps 2 to 7. |
| Feedback or answers on messages already written | Change the messages in every language, check as step 6, and stop with what changed. |
| "approved" | Say that the messages are final and which keys the code uses, and stop. |

Feedback in a new session finds the messages in the translation files by the keys it names.

### 2. Understand what is needed

For each message, establish:

- where it appears: the screen and the kind of component;
- who sees it: every user, or administrators only;
- when: the state or the event that shows it;
- what the user can do then, and whether the action can be undone;
- its kind: label, button, heading, status, error, warning, confirmation, empty state, hint
  or notification.

Read the code when the request names it or it can be found (ui-text.md, section 8). When
something that changes the wording is unknown, such as whether the user can try again, write
an open question with a recommended wording for the likely answer. Do not invent behaviour.

Drafts state the intent. Keep that intent, and change what breaks the rules.

### 3. Learn the existing text

- Find the glossary (ui-text.md, section 9), and read the reference file's style and the keys
  around the place the new messages will go.
- **Reuse before adding.** When an existing message already says what is needed, such as
  "Cancel" or "Try again", name its key instead of writing a new message, if the repository's
  conventions allow a key to be shared. Otherwise use the same wording.
- A concept the glossary does not have gets a proposed term in every language. When the
  choice is the user's, it becomes an open question in the glossary (ui-text.md, section 9).
  Without a glossary, the terms and questions go into the closing message.

### 4. Write the reference text

Write each message by ui-text.md, sections 2 to 5. Give one wording per message. Add one
alternative only where a real choice exists, such as a shorter label for a narrow control, and
say when to prefer it.

### 5. Write every other language

Write each language for its own reader (ui-text.md, section 6), with the same placeholders and
expressions as the reference text. A language you cannot write with confidence gets your best
text, marked for a native speaker.

With translation files, add each message to every file, beside the related keys and in the
file's formatting, with the same key in every file.

### 6. Check

When files changed, run the checks of ui-text.md, section 11. In every case, read each message
in its place, in every language, with sample values in its placeholders, and check that each
label fits its control.

### 7. Stop

Stop with a closing message:

1. **What was written:** the files and keys, or that the messages are in this message only.
2. **The messages:** one table per message, or one table for a few short ones: key, where it
   appears, and the text in every language. After it, what you changed in a draft and why, and
   any alternative.
3. **What you need to decide:** the open questions by number, each put so that it can be
   decided from the chat alone (stops.md, section 3).
4. **Noticed, not acted on:** existing messages that contradict the new ones or the glossary,
   with `/review-ui-text` as the way to fix them. Leave this out when there is nothing.
5. **How to continue:** feedback in plain words, answers by number, or "approved".
