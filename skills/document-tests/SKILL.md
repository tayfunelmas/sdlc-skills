---
name: document-tests
description: "Write the test documentation for existing tests: every integration and component test with its setup and its scenario in the form \"the system does X when Y happens\", and what is not covered. Runs to the end without a stop."
argument-hint: "<module, test directory or design doc> [design doc to write into] [notes]"
disable-model-invocation: true
---

# Document tests

Reads existing tests and writes the list of what they check, so that the user can see what is
tested and what is not without reading test code.

## Arguments

- **Scope** (required): a module, a test directory, or the design doc whose component the
  tests belong to.
- **Design doc** to write into, when the scope does not make it clear. The test documentation
  always lives in the component's design doc: the strategy, the main tests and what is not
  covered in section 6, and every test in Appendix A. When the component has no design doc,
  the skill says so and asks where to put the list.
- **Notes:** kinds of test to leave out, or behaviour you want checked for coverage.

## Reads

- The test code, its fixtures and its shared setup.
- The component's design doc, to find behaviour that no test covers.

## Writes

- Section 6 and Appendix A of the design doc, from the test-documentation skeleton.
- No code changes. Tests that cannot fail, or that check something other than their name
  says, are reported in the closing message.
- Nothing is staged or committed.

## Stops

Only at the end. This skill has no levels.

## Next

Nothing.

## Procedure

Paths are relative to this skill's directory. Open these files with the file-reading tool;
the shell may not be allowed to reach them. Read these first:

- [../sdlc-method/existing-work.md](../sdlc-method/existing-work.md): document only, and
  check what you write;
- [../sdlc-method/templates/test-documentation.md](../sdlc-method/templates/test-documentation.md):
  the skeleton of section 6 and Appendix A;
- [../sdlc-method/writing.md](../sdlc-method/writing.md): how the text is written, for a
  reader who comes from other work;
- [../sdlc-method/workspace.md](../sdlc-method/workspace.md), section 4: the repository's own
  rules, which say how its tests are organized and run.

### 1. Find the tests and the document

- Find the test code of the scope, and the design doc of the component: the one named in the
  invocation, or the one whose code map or content covers the code under test.
- When no design doc covers the component, say so, ask where the list should go, and stop.
  This is the only case in which this skill stops before the end. Offer `/document-component`
  as the way to get the document.

### 2. Take stock of the tests

List every test case of the scope, by the conventions of the test framework: names,
annotations, base classes. Sort each into its kind by the repository's own conventions, such
as directories, tags or build tasks:

- **unit:** one class or module, without the systems around it;
- **component:** one component with its real collaborators inside, and the outside replaced;
- **integration:** several components or real external systems together.

Count them per kind. The counts are checked again in step 5.

### 3. Read the integration and component tests

For each of these tests, read the code and write one row:

- **Setup:** what exists before the test acts: data, fixtures, started services, what is
  replaced by a fake.
- **Scenario:** in the form "the system does X when Y happens". Take X from what the test
  asserts and Y from what the test does, not from the test's name. State behaviour, not the
  steps of the test.

A parameterized test gets one row that names its cases.

While reading, note for the closing message:

- a test that cannot fail: it asserts nothing, asserts something always true, or checks only
  its own mock;
- a test whose name promises something its assertions do not check;
- a test that depends on timing or on state left by another test.

For a large suite, share the reading among read-only sub-agents, one per test directory, and
check a sample of their rows against the code yourself.

### 4. Summarize the unit tests and find what is not covered

- Unit tests are not listed one by one. For each class or module under test, say in one line
  what its tests concentrate on.
- Compare the tests with the behaviour the design doc describes in section 4, and with what
  the notes of the invocation ask about. Behaviour that no test checks goes into "Not
  covered", with the reason if one is visible and the risk if it breaks. When the design doc
  describes little, go by the entry points of the code under test.

### 5. Write the documentation

Write into the design doc, from the skeleton:

- **6.1 Strategy:** the kinds of test, what each kind proves, where they live, how to run
  them, and the counts; then the shared setup in one paragraph.
- **6.2 Main tests:** the short list, about ten rows at most: the tests that prove the main
  behaviours of the design.
- **6.3 Not covered.**
- **Appendix A:** the shared setup in detail, every integration and component test by area,
  and the summary of the unit tests.

When the document already has a test list, replace it; do not keep two. When the document is
not in the layered structure, put the two parts where its structure allows: the short part
with the design, the full list at the end.

Check before you finish:

- The number of rows in Appendix A, plus the tests you left out on purpose, equals the count
  of integration and component tests from step 2. Name what was left out and why.
- Every test named in the document exists in the code under that name.

### 6. The closing message

- Where the documentation was written, and the counts per kind.
- What is not covered, the most important first.
- "Noticed, not changed" (existing-work.md, section 1): the tests noted in step 3, each with
  its place and what is wrong with it.
