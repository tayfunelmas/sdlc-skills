# Changing code

Rules for every skill that changes code. The repository's own rules come first
([workspace.md](workspace.md), section 4): its comment standard, its names, its check and test
commands.

Read [coding-behavior.md](coding-behavior.md) together with this file. It says how to write
code in general; this file says how to do it within the method. Where the two differ, this
file wins: section 2 below decides what to ask and what to settle yourself.

## 1. Build what the plan and the design say

- Build what the phase or the fix calls for, and nothing more (coding-behavior.md, sections 2
  and 3).
- Before you write a helper, search for one that exists and use it. When the phase would
  repeat logic that exists elsewhere and the plan does not say how to share it, ask; a
  refactoring is a phase of its own ([qualities.md](qualities.md), section 6).
- What you notice outside the task goes into a "noticed, not touched" list in the closing
  message. Do not fix it.

## 2. Who decides what

- **Contracts are the user's.** Do not change a table, a data transfer object, an interface,
  an API or a schema that the plan's section 2 defines. When a contract turns out to be wrong
  or incomplete, stop and ask.
- **Small things are yours.** Where the plan leaves an implementation detail open, follow the
  surrounding code and decide. Record the choice in section 6 of the plan when a later
  session needs to know it.
- **Ask** when a choice would change behaviour the design describes, a contract, or the scope
  of the task. When you record an answer, say in the same message what is still open, or that
  nothing is.

## 3. Tests

- Tests come with the change, under the names the plan gives them.
- For a defect, write the test that shows it first and see it fail because of the defect, not
  because of a mistake in its setup. Then fix the code without changing that test, and see it
  pass. A test that was never seen failing proves little.
- Test behaviour, not the mock. Do not weaken an assertion, skip a test or accept a changed
  snapshot unread to get a green run.

## 4. Checks and honest results

- Run the repository's check and test commands for what you changed.
- Report the exact commands and their results, and say what you did not run. A check that
  was not run is not a pass.
- When a test fails, find out whether your change caused it. When you suspect it fails
  without your change, prove it on a clean checkout: a temporary detached worktree of `HEAD`
  in the session's scratch directory, removed afterwards. Record such a failure in section 7
  of the plan with the evidence, and do not fix it.

## 5. Safety

- Touch no database and no external service other than those you start yourself for a test.
- Do not read secrets or print them.
- Put temporary files into the session's scratch directory, not into a repository.
- Remove what your commands leave behind and the repository does not ignore, such as caches
  and build output.

## 6. Sub-agents

When you hand work to sub-agents, give each one files that no other touches. Run builds and
tests yourself, one at a time; parallel builds in one working tree break each other. Check
their work before you report it as done.

## 7. Keep the documents true

The next session starts from the documents, so they are updated when things happen, not at
the end.

- A discovery, a decision or a change of plan becomes a row in section 6 of the plan at once.
- When the plan lacks what later phases will need, such as a utility class, a shared helper or
  a contract that turned out to be necessary, add it to the plan (section 2 or the later
  phase's section) as soon as you decide on it.
- When it changes the design, correct the design doc in the same step. The design doc shows
  the latest state only.
- A new integration or component test gets its row in Appendix A of the design doc, and in
  6.2 when it proves a main behaviour. Unit tests are summarized in A.3.
