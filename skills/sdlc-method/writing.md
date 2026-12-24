# Writing for a human reader

The design doc, the product design doc and the implementation plan are written for a person
who has to understand the work, decide on it and steer it. This file says how to write them so
that this person can follow the text. [documents.md](documents.md) says what goes into which
document and section; this file says how the text is written.

## 1. The reader

The reader comes to the document from other work. Even when they know the project well, they
do not hold this task, this part of the system or this situation in mind. They have not read
the code you read, they did not see the conversation, and they do not remember the earlier
sections as well as you do. They read the document to build a picture they do not have yet.

The failure this file is about is a text that is correct and still cannot be followed. It is
compressed: each sentence holds several facts, the steps that connect one fact to the next
are left out, and names and IDs stand in for explanations. The writer, who holds the whole
context, reads such a text as complete. The reader understands every word and does not get
to the meaning, or starts to skim. A sentence that saves the writer ten words often costs the
reader a minute of reconstruction, or the whole point.

So clarity comes before brevity. A document is kept short by covering fewer topics and by
putting detail in deeper sections ([documents.md](documents.md), section 4), never by
compressing the explanation of a topic it does cover.

## 2. Explain; do not compress

- **Write out the reasoning.** Give every step between a fact and its consequence: what
  happens, why it happens, and what follows from it for the system or the user. Do not leave
  a step for the reader to work out, even one that seems obvious to you.
- **Show how sentences connect.** Use the words that carry the logic: because, so, therefore,
  but, although, for example, this means, as a result. A row of short statements whose
  relation the reader has to guess is the most common way a text becomes hard to follow.
- **Write full sentences.** Each sentence has its subject and its verb, its articles and its
  prepositions. Do not write in note form, and do not stack nouns ("the retry-on-lock-timeout
  path"); say what the thing does ("the path that retries when the lock times out").
- **One main idea per sentence.** A condition, an exception or a limit that does not fit
  easily into the sentence gets a sentence of its own. Do not chain qualifications in
  parentheses, semicolons and dashes.
- **One topic per paragraph,** opened by a sentence that states it. The rest of the paragraph
  explains and supports that sentence.

An example of the difference. Compressed:

> Ingest holds a connection across the upload (no deadline); a slow store exhausts the pool,
> so heartbeats fail and leases expire.

Explained:

> While a recording is ingested, the service keeps its database connection until the upload
> to object storage has finished. The upload has no deadline, so when object storage is slow,
> the connection stays taken for as long as the upload takes. Each replica has only ten
> connections, so a few slow uploads take all of them, and every other request on that
> replica waits for a connection. The workers' heartbeats are among those requests. When a
> heartbeat cannot get through in time, the worker's lease expires, and work that was already
> finished is done again.

The second version is three times as long and takes less time to understand, because the
reader does not have to rebuild the chain of cause and effect.

## 3. Lead the reader through the text

- **Open each section by orienting the reader.** Before any detail, identifier or number,
  say in plain words what the section is about, which question it answers, and why that
  matters here. A reader who arrives at a section through a link has only this opening to go
  on.
- **Point first, then explanation, then evidence.** State what is true and why it matters,
  then how it comes about, then the evidence: links to the code, versions, how a search was
  done. Evidence that comes before its point is read without knowing what it proves.
- **Concrete before abstract.** Prefer a concrete scenario to an abstract statement: this
  input, in this state, leads to this outcome. When a section lists cases, first show one case
  that makes the problem visible, then the list.
- **Introduce a thing before you use its name.** Explain an ID, a code name, a term or an
  abbreviation in words where a section first uses it. Later in the document, give a few
  words of meaning with it: "D3 (keep the queue)", not "D3". A name from the code is there so
  that the reader can find the code; it is not the subject of an explanation.
- **Carry the context the reader needs.** When the reader needs a fact from another section
  or another document to follow the text, state the fact in a sentence and link to the place
  for the detail. A bare link makes the reader leave the text in order to understand it.
- **Make claims checkable.** A claim such as "fast", "scalable" or "secure" names the
  mechanism behind it and a limit or a way to check it, or it is left out.

## 4. Words

- Write every document in English: the design doc, the plan, the test documentation, the
  review notes, and any file a skill keeps for its own use. This holds whatever language the
  user, the tracker issue, the code comments or the source documents use. Quote text in
  another language only where its exact words matter, and add a translation. A passage in
  another language in the source material never changes the language of the document.
- Assume the reader knows neither the application's domain nor the system's history. Explain
  every concept, term, abbreviation, technology and algorithm that goes beyond standard
  computer science vocabulary, where it first appears or in the glossary.
- Use one word for one thing, across every document of the task. Once a term is in the
  glossary, do not vary it, and do not use it for a second thing in another document.
- When the documents or the code already use a term with more than one meaning, do not
  silently pick one. Qualify the term at each use ("the notification lease", not "the
  lease"), or define it once with each of its meanings. Record every meaning in the glossary,
  and explain the term where a document first uses it, even when a linked document explains
  it too.
- Prefer the plain word to the technical one when both are exact.

## 5. Lists, tables and diagrams

- Explain the nontrivial parts in prose. Lists and tables are for things that are lists and
  tables: items of the same kind, compared on the same points.
- A table cell holds a value, a name or a short phrase. Content that needs a sentence with a
  reason or a condition goes into prose under the table, or into a list under an ID. That
  prose explains what the table cannot hold, such as how the rows depend on each other; it
  does not repeat a row.
- A list item that needs more than two sentences becomes a paragraph.
- Show a flow with more than a few steps as a numbered list or a diagram. Draw a diagram as
  text in the document, in Mermaid unless the repository uses another format, so that it is
  reviewed in the same diff as the prose. Give it one sentence on what it shows, use the
  names the text uses, and draw flows that differ, such as a failure path, as separate
  diagrams rather than one dense one.

## 6. What the text may contain

- Write the latest state only. The document has no edit history, no "as discussed" and no
  reference to a conversation. What was decided, and why, goes into the decisions section.
- Say nothing about how the document was produced: no "the old document", "the original
  text", "after the restructure", and no name of a skill, step or stop. Give the reason
  itself, or "Not recorded."
- Separate what you verified from what you infer. A statement about existing code carries a
  link to that code, or it is labelled as an assumption. Name code in another repository by
  the repository's name and the path in it, or link to it on its host: a relative path across
  repositories breaks once the document is published.
- Examples are made up. A document holds no credentials, tokens, personal or customer data,
  and no payloads copied from production: it is committed and read widely.

## 7. Read it back as the reader

You cannot see these failures while you write, because you hold the context that the text
leaves out. So before you stop, read each section you wrote or changed as the reader of
section 1: someone who comes from other work and has read only the sections above it. For
each paragraph ask:

1. Does it say what it is about before it goes into detail?
2. Is every step of the reasoning written, or would the reader have to supply one?
3. Is every ID, code name, term and abbreviation explained before it is used, or given with
   its meaning?
4. Would it make sense to someone who did not see the conversation or the code?

Rewrite each passage that fails. Most fixes make the text longer; that is expected.
