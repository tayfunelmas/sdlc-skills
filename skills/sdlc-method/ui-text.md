# UI text: rules for what users read

UI text is every piece of text the product shows its users: labels, buttons, headings,
statuses, messages, notifications, empty states, hints and confirmations, in every language
the product supports. Its readers use the product for their own work. They do not build it,
sell it or run it, and they read its text only to decide what to do next. These rules serve
that reader, in every language.

## 1. Terms

- **Translation file:** a file that holds the UI text of one language, by key.
- **Reference language:** the language whose text states the intent, usually English. The
  repository or the user may name another.
- **Message:** one key and its text in every language.
- **Glossary:** the product's terms and its style in each language (section 9).

## 2. What a message says

- **What happened, or what this is,** in terms of what the user sees and does: the state they
  can observe, not the mechanism behind it. "Your report is being prepared", not "Job queued".
- **What the user can do next,** when there is something to do, and who can fix it: the user
  (input they can correct), an administrator (configuration, permissions), or no one right now
  (a service is unavailable; try again later). Say when to contact an administrator or support.
- **The kind of message stays.** Error, warning, in progress, done and information are
  different, and so are failed, not computed yet, uncertain and not applicable. A missing
  result is never worded as a good one, and a real failure is never hidden behind text that
  sounds like success.
- **Only what is true.** No "never", "guaranteed" or "your data is safe" unless the product's
  behaviour and policy back it.
- **Consequences before they happen.** A confirmation of an action that cannot be undone names
  the action and what it removes, and its button names the action ("Delete report", not "OK").
- **No more than the user may know.** No stack traces, bare error codes, host names, internal
  identifiers, secrets, or vendor names the user does not need. Where the flow gives a generic
  answer on purpose, such as sign-in or password reset, the text does not reveal whether an
  account or an item exists.

## 3. How it says it

- **The user's words.** No implementation vocabulary: job, worker, queue, payload, endpoint,
  token, lease, null, exception, HTTP status, the names of states or types in the code. On an
  administrator's screen a technical term may stay when the administrator needs it to act, with
  a short explanation beside it.
- **Specific, not vague.** "The report could not be saved", not "Error". "Data", "Action" or
  "Processing" alone tell the user nothing.
- **Active voice, short sentences,** one idea per message.
- **Neutral and respectful.** No blame ("You entered an invalid…"), no alarm, no jokes, no
  filler, and no apology unless the product failed the user.
- **Fits its place.** A button is a verb phrase that names its action. A status is a few words.
  An explanation is a full sentence. A label fits its control in every language.

## 4. Consistency

- One term for one concept, the glossary's, everywhere: navigation, headings, buttons,
  messages, notifications. Do not vary words for style.
- The same action has the same label everywhere, and actions side by side have the same form:
  "Save", "Cancel", "Try again".
- The product's capitalization and punctuation: sentence case unless the product's style says
  otherwise, one ellipsis convention, no punctuation that the component adds itself, no
  decorative exclamation marks.
- One form of address per language across the product, such as formal or informal "you".

## 5. Accessibility

- The text is understood without colour, icon or position, and when a screen reader reads it
  aloud. A link or a button says what it does or where it leads, never "click here".
- No capitals for emphasis, no abbreviations the user may not know, no emoji unless the product
  uses them on purpose.

## 6. Translation

- **Say the same thing as a native speaker would.** The reference text states the intent. Each
  language says it as professional software in that language would: its own sentence order and
  idioms, without calques, false friends or the traces of machine translation. Rewrite the
  whole sentence; do not translate word by word.
- **A product term is translated by what it means in the product,** not by its dictionary
  meaning. "Tenant" may mean a customer organization in the product, while its Turkish
  dictionary translation, "kiracı", means a person who rents a home. Choose a word that names
  the product's concept, or keep the English term when users know it in English. The choice
  goes into the glossary, and it is the user's.
- **The same severity and certainty.** A warning is not harsher or softer than in the
  reference language, and an uncertain result is not stated as a fact.
- **Grammar the reference language does not have.** Plural forms come from the translation
  system's plural support, never "report(s)". Mind grammatical gender, and endings or suffixes
  that attach to a placeholder or a foreign word: use the language's convention, such as an
  apostrophe, or phrase the sentence so that the ending does not depend on the value.
- **No sentences built from pieces.** A component that joins "of", a number and "files"
  produces broken grammar in a language with another word order. Use one message with
  placeholders, and look at how the component combines texts before you change one of them.
- **Formats from the locale.** Dates, numbers, currencies and units come from the formatting
  library, not written into the text.
- **The language's own characters,** in the file's encoding, such as ç, ğ, ı and İ.
- **No guessing.** When you cannot establish good quality in a language, keep its existing
  text, or mark a new message in that language for a native speaker, and say so in the closing
  message.

## 7. The contract with the code

- Keys, placeholders, plural and select expressions, markup and escape sequences are an
  interface with the code. They keep the same names and count in every language.
- Every language has every key. A missing key shows the user a raw key or another language.
- A review changes text only. It does not add, remove, rename or reorder keys, and it does not
  change code.
- A file stays valid in its format and keeps its formatting, order, encoding and line endings,
  so that the diff shows only the text that changed.

## 8. The context of a message

A key and a text alone do not tell what a message means. Before you change or write one,
find where it appears:

- Search the code for the key: the screen, the kind of component (button, heading,
  notification, table header, screen-reader label), the state that shows it, and whether its
  text is joined with other text.
- When it reports a result from a server, find the failure behind it: the error code, the
  condition, and what the user can do about it.
- Who sees it: every user, administrators only, or an internal monitoring view.
- The messages around it, which set its terms and tone.

When the code is not available or the context cannot be established, judge from the text and
its neighbours, and list the messages you could not place. Do not invent behaviour to make a
message read well.

## 9. The glossary

Terms and style belong to the product, not to the skills, so the glossary lives in the
product's repository: where its instruction files say, or in an existing style guide or
terminology file, or else in a new `ui-text-glossary.md` beside the translation files. The
terms section of a product design doc is input to it. Like every document, it is written in
English, with the terms of other languages quoted.

Which term names a concept, whether a term is translated or kept in English, and the form of
address are the user's decisions. Propose them as open questions, each with a recommendation,
and record them when the user answers. What the existing text already settles consistently
and correctly can be recorded directly.

```markdown
# UI text glossary

## Style

| Language | Address | Capitalization | Other conventions |
|---|---|---|---|
| English | – | Sentence case | Ellipsis "…" |
| Turkish | Formal ("siz") | Sentence case | Apostrophe before a suffix on a name or abbreviation |

## Terms

| Concept | What it is in the product | English | Turkish | Avoid, and why |
|---|---|---|---|---|
| Tenant | A customer organization with its own users and data | tenant | <term, or "tenant" kept in English> | "kiracı": means a person who rents a home |

## Open questions

<!-- Numbered, never reused: the choice, the options, the messages affected, a recommendation.
     An answered question becomes a row above and is removed here. -->
```

## 10. Findings in UI text

A finding follows [review.md](review.md). Its scenario names who reads the text, where, and
what they wrongly conclude or fail to do: "A user who sees 'Job leased' on the report page
cannot tell whether the report is coming." One cause is one finding, also when it appears in
many keys; the finding lists the keys.

| Severity | In UI text |
|---|---|
| Critical | The text says something false about an action that cannot be undone, or about data, access, privacy, consent or money; it exposes a secret or internal data; a translation says the opposite. |
| High | In a main flow, a user cannot tell what happened or what to do, or would do the wrong thing; a translation means something else; a placeholder or an expression is broken; a key is missing in a language. |
| Medium | Implementation vocabulary shown to users; one concept under several terms; a translated term that suggests another meaning; a literal translation a native speaker stumbles over; a sentence built from pieces; meaning that depends on colour or position. |
| Low | Capitalization, punctuation, and wording that is right but longer or stiffer than it needs to be. |

Good text that you would word differently has no finding: no reader is misled or held up.

## 11. Checks after a change

1. Every changed file is valid in its format.
2. Every language has the same keys.
3. Every changed message has the same placeholders and expressions in every language.
4. The repository's own checks for translations pass, such as a lint or the tests that cover
   them, with its commands.
5. The diff holds only the intended text: no reformatting, reordering, encoding or line-ending
   changes.
6. Read each changed message in its place, in every language: as the button, notification or
   heading it is, with sample values in its placeholders.
