# Levels and stops

The user has to understand and approve one level of the design before the next one exists.
An agent writes faster than a person can absorb, so the pace is set by stops: you finish a
level, you stop, and you wait.

## 1. The loop of a level

1. **Research** the code and the existing documents for this level.
2. **Write** this level's sections, and nothing of the next level. Read them back as the
   reader before you go on ([writing.md](writing.md), section 7).
3. **List** the open questions and decisions, each with a recommendation.
4. **Stop** with a closing message.

## 2. What a stop is

A stop ends your turn. After the closing message you do nothing more until the user replies.

In the turn that ends with a stop, do not:

- write the next level, in the document or as a preview in the chat;
- write code, or create the implementation plan before level 3 is approved;
- record an approval the user has not given.

The approval of a level arrives in a later message from the user. It never arrives in the same
turn in which the level was written.

Between stops you may read code and documents and run commands that change nothing. During
the design levels the only files you write are the task's documents and, at level 4, the plan
or, in a product design, the prototype. When
a command you ran leaves files behind, such as caches or build output, remove them before you
stop.

## 3. The closing message

The document carries the content. The closing message tells the user how to take it in, so
keep it short and do not repeat the document in the chat. The questions are the exception, as
the end of this section says.

1. **What was written:** the document as a link, the level, and the outcome in one or two
   sentences.
2. **What to read, in what order:** the sections as links, most important first.
3. **What you need to decide:** the open questions by their numbers, each put so that it can
   be decided from the chat alone.
4. **Noticed, not acted on:** bugs, mismatches or risks you saw that are outside this level.
   Leave this out when there is nothing.
5. **How to continue:** what to reply, for example: answer the questions, and when the level
   is right, reply "level 2 approved".

**A question to the user stands on its own,** in a closing message and wherever else you ask
for a decision. Assume the user has not read the document closely. A question reduced to a
line and a recommendation leaves them to accept a choice they cannot weigh. For each question
write:

- the situation: what the work found or what forces the choice, in plain terms or terms the
  question explains;
- the options as a list, one item per option: what it means in practice, then *Gives:* what it
  achieves and *Gives up:* what it costs or rules out. Every option has both, so that the user
  can set the options side by side;
- your recommendation and its reason, stated in terms of those gives and gives up.

Keep it to what is needed to decide: a few sentences, or a few bullets, per question, longer
only when the consequences are. Link the document's section for the detail instead of copying
it.

## 4. When the user replies

Read the status block of the document first. Then handle what the reply contains.

**Answers to questions.** Record each as a decision, change the sections it affects, remove
the question, and stop again with a closing message that says what changed. An answer is not
an approval of the level.

**A question from the user, or a sign that something was not understood.** Answer in the chat.
Explain from one level up, use a concrete scenario, and use the terms of the document. Then
ask yourself whether the document caused the question. If a passage was unclear or a term was
not explained, correct that passage, without adding detail that belongs to a deeper level,
and say what you changed.

**An approval.** Only a clear statement about the level counts: "level 2 approved",
"approved", "go on to level 3". A reply that only answers questions, or a vague one, does not
count; ask in one line whether the level is approved.

- When questions are still open at approval, do not record your recommendations as the user's
  decisions. A question that the next level depends on has to be answered first: ask it as
  section 3 says, and stop without writing the next level. A question that the next level
  does not depend on stays open and is listed again in the next closing message.
- An approval covers what the user has seen. If you changed the document after the user last
  read it, say what changed before you take the approval.
- Record the approval in the status block with its date. Then go on to the next level, or
  name the skill that writes it.
- An approval may arrive in the invocation of the next skill, for example
  `/plan-implementation level 3 approved`. The skill that receives it records it and then
  does its own work.
- The approval of level 1 also starts the work in the tracker. When the task has an issue
  that is in a state before work starts, move it to the state that means work has started,
  for example "In Progress". Change nothing else in the tracker. If the move is not possible,
  say so and go on.

**A change request** against a level that is already approved. Go to the highest level it
affects and correct that level; do not add detail to it. Then correct the levels below. Set
every corrected level back to "Written, awaiting approval" and stop. Later levels and the
plan are built on an approved level, so a change to it needs the user's eyes again. A level
that the change affects but that this skill does not write, such as the plan, is set to
"Out of date", and the closing message names the skill that revises it.

## 5. Sharing a stop

For a small task you may propose that two adjacent levels share one stop. Propose it when the
change stays inside one component, changes no contract and leaves no design decision open.
Say why you think so. The user decides; never combine levels on your own. The one exception
is a restructure, which always writes levels 1 and 2 with one stop
([existing-work.md](existing-work.md), section 5).

When the user agrees, write both levels as separate sections, each at its own level of detail,
and stop once.

## 6. In a new session

A new session, or one whose context was compacted, knows nothing of the conversation. The
status block says where the work stands; continue from it. When the status and the content of
the document disagree, for example a section exists for a level marked "Not started", say so
and ask before you write.
