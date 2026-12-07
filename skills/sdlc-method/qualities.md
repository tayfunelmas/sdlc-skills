# Qualities of a design

A design that solves the problem can still be hard to live with: a rule written twice, a
component that does two jobs, a failure that leaves data half-written. The qualities below are
what a design is checked for besides meeting its goals. Each one is a question, answered from
the code and the design, not a virtue to claim.

## 1. How the qualities are used

- **They shape the design; they do not get a section.** A quality shows in the choice between
  alternatives, in how the components are cut, and in the detailed design. Do not write a
  statement such as "the design is simple".
- **Measure against the task.** A quality is weighed for the code the change adds or touches,
  and for existing code it would otherwise write a second time, within the boundaries of the
  design. It is not a reason to improve the rest of the system.
- **The repository's rules and the matching playbooks answer first.** Where they state a
  preference for this kind of task, that is the answer to the quality's question
  ([workspace.md](workspace.md), sections 4 and 6). A design that departs from it says why.
- **Each quality can be taken too far, and that is a defect too.** The last column of the
  table in section 2 names how.

## 2. Qualities that every design is checked for

| Quality | The design must answer | What a good answer looks like | Taken too far |
|---|---|---|---|
| Simplicity | What is the least that meets the goals of the design, and for each part beyond that, which goal or which other quality needs it today? | The plainest form that works: a direct call rather than a queue, a function rather than a framework, a constant rather than a configuration value, a technology already in use rather than a new one. A mechanism such as a cache, a retry, an abstraction layer or an extension point only where a goal, or the question of another quality, needs it today. | A design that leaves out a case that really happens, in order to stay small. |
| Modularity | Does each component have one responsibility, and an interface that hides how it works? | Things that change together sit together; dependencies run in one direction, without cycles; domain logic is separate from input and output; a caller needs nothing from a component's inside. | Many small components that only pass calls along. |
| Code sharing | Is each rule or computation implemented in exactly one place? | The design uses existing code that already does the work; it adds no code path next to one that does nearly the same; each shared rule and each piece of data has one owning component or library, which the others go through. | Merging code that only looks alike and changes for different reasons. |
| Maintainability | Can the next person find, understand and change this without surprises? | It follows the patterns the code already has; it adds no second way to do something the code already has a way for; it removes what it replaces; behaviour is explicit, not a side effect; names use the terms of the domain. | Rewriting working code to match a preference. |
| Testability | Can each component be tested alone, with the same result every time? | External services sit behind an interface; time, randomness and generated identifiers are passed in; logic can be reached without starting the whole stack. | An interface around the system's own logic that exists only so that a test can replace it. |
| Robustness | Can this design reach an error state, lose data or race, and is there a design that cannot? | A failure designed out rather than handled: one atomic write rather than several steps; an invalid state that cannot be stored rather than one that is detected; one writer for each piece of data rather than coordination between several; an operation that is safe to repeat; nothing deleted or overwritten that cannot be restored. | A guard against a state that cannot occur, or against a scenario the boundaries exclude. |

**Simplicity: the first version is the least that meets the goals.** A mechanism that may be
needed later is left to later work, because it is cheaper to add once the need is real than
to carry, test and explain until then. When you expect the need and can name the condition
that brings it, propose the mechanism in an open question as a "Deferred" row in section 5 of
the design doc, with that condition. A need you can only imagine is left out without a row.
A narrow interface is what keeps the later addition cheap.

**Robustness: remove a way to fail before you add a check.** Every guard, retry and fallback
is a branch of its own, which needs a test and can be wrong, so a guard is justified only by
a path, named in the design, that leads to the state it guards against. A design does not
take on a new way to fail for convenience. When the only design that meets the goals has
one, the design handles it as section 3 asks. Leaving it unhandled is an open question, and
an "Accepted risk" row in section 5 of the design doc when the user agrees.

## 3. Qualities that apply when their trigger holds

A quality whose trigger does not hold is not mentioned in the design. Where it holds, the
answer is the least mechanism that meets it. When none is needed, the design says why in one
sentence, in the detailed design of the component the trigger holds for.

| Quality | Trigger | The design must answer |
|---|---|---|
| Data integrity | The change stores data, or changes data that is stored. | Where is each invariant enforced, and where does each transaction begin and end? Can an invalid state be stored at all? |
| Failure handling | The change calls something outside its own process that can fail or be slow: another service, a database, a queue, the file system. | For each call: the timeout, whether it is retried, what a repeated call does, what remains after a partial failure or a crash midway, and how the caller learns that it failed. |
| Concurrency | Two requests, jobs or instances can touch the same data at the same time, or a message can arrive twice or out of order. | What prevents a lost update, a double run, or a wrong order? |
| Security | Data crosses a trust boundary, or the change touches access, personal data or secrets. | Where is access checked? Which input is validated? How are tenants kept apart? What is logged, and what must not be? |
| Compatibility and reversibility | Boundary B1 says the code or the data is released. | Do old clients and old data still work? Does a migration add before it removes? Is there a feature flag, and how is the change rolled back? |
| Observability | The change runs unattended or asynchronously. | Can someone tell from outside that it worked, and why it failed? |
| Performance and resource use | The goals name a load, data grows without a limit, or a call costs money. | What grows with the data: queries per item, lists without a limit, paid calls? What is the limit, and how is it checked? |

## 4. How the qualities work together

No quality outranks another. They do different work, and that settles most cases in which
two of them seem to ask for different designs.

- **Simplicity sets the starting point, and the other qualities justify what is added.**
  Start from the plainest design that meets the goals. Another quality adds a part to it,
  such as an interface, a transaction, a retry or a shared component, only by naming the case
  in this task that needs the part. Simplicity then asks for the least form of that part. A
  part for which no case can be named is removed; that is not a conflict.
- **Robustness comes before the qualities of section 3.** First look for a design in which
  the failure cannot happen. Section 3 handles only the failures that remain. The design
  without the failure is often the plainer one too: one atomic write needs no step that
  undoes the first.
- **Code sharing ends where two pieces of code change for different reasons.** One rule has
  one implementation. Code that only looks alike stays apart. What is shared has one owner
  that the others go through, so that sharing does not make two components depend on each
  other's inside.
- **Maintainability follows the code as it is, until a case speaks against it.** New code
  follows the pattern the code has, also where you would prefer another. When the pattern
  fails the question of another quality for the new code, in a case you can name, the two
  pull apart and the steps below apply. When following the pattern would add to a sign of
  section 5, that section applies.

When two qualities still ask for different designs:

1. **First look for a design that serves both.**
2. **When there is none, ask.** The choice is the user's: make it an open question, with what
   each option gives up, and a recommendation. The answer is recorded as a decision in
   section 8 of the design doc, with what was given up.

## 5. When existing code calls for a refactoring

Look in the code the change touches or would otherwise write a second time, and nowhere
else. Existing code calls for a refactoring when the change would add to one of these signs:

| Sign in the code | The change adds to it when it |
|---|---|
| The same rule or computation in two or more places, or parallel code paths that have drifted apart | writes the rule once more, or has to make the same edit in each place |
| Code that does nearly what the change needs | adds a second code path next to it |
| The same branch on a type or a mode, repeated in several places | adds a case to each of them |
| A parameter that switches a function between two behaviours | adds a further behaviour, or another such parameter |
| A component with one responsibility | gives it a second |
| A caller that reaches into another component's inside | adds another such caller |
| Code that the change replaces | leaves it behind, dead |

A sign the change does not add to is not a refactoring of this task. It goes under "Noticed,
not acted on" in the closing message ([stops.md](stops.md), section 3).

The design proposes the refactoring as an open question, with what it costs and what leaving
the code as it is costs, because it widens the task and the user decides the scope. Removing
code that the change replaces is the exception: it is part of the change and needs no
question. While the question is open, the design doc shows the option you recommend, and a
row of 3.2 that depends on the answer names the question, for example "Consolidated (Q3)". A
refactoring the user declines is taken out of the design and becomes a row in section 5 of
the design doc, "Deferred" or "Non-goal" as the user says, so that a review does not raise
it again.

## 6. Refactoring is kept apart from a change of behaviour

A refactoring changes the structure of code and not what it does. It is built and reviewed on
its own, because a reader cannot check "nothing changed" in a diff that also changes
something.

- **Its own phase.** A refactoring is a phase of kind "Refactoring" in the plan. No phase both
  refactors and changes behaviour.
- **Prepare first.** By default the refactoring comes before the phases that build on it:
  extract the shared part, then add its second user. The duplicate then never exists.
- **Consolidate after** only when the shared form cannot be known before the second user
  exists, or when the phase removes the code path that the change replaced.
- **The existing tests are the proof.** They pass without being changed, apart from names and
  locations that moved. Where the code has no test that would notice a change of behaviour,
  the phase first adds one that passes on the code as it is.
- **No new behaviour, and no wider scope.** What else you notice goes on the "noticed, not
  touched" list ([implementing.md](implementing.md), section 1).
