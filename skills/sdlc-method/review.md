# Reviews: what counts as a finding

A review of a whole system always finds something more. Without a limit, reviews never end,
and they drift into hardening against scenarios that will not happen. Two rules give a review
a place to stop: a finding needs a realistic scenario and a severity, and the design's
recorded boundaries are not reopened.

## 1. Kinds of issue

- **Correctness:** bugs, defects, security issues, blockers for implementation or release, and
  inconsistencies with the design or across the code.
- **Completeness:** gaps between the implementation and the design, and missing parts of the
  design.
- **Readability:** a passage of a document that its reader cannot follow
  ([writing.md](writing.md)). Its scenario is the reader: someone who comes from other work
  reads this passage and cannot tell what it means, or misreads it.

An idea for an improvement is none of these. It is not a finding.

A gap in a quality of [qualities.md](qualities.md) is a finding when it has a scenario, and
an idea when it has none. "The rule is in A and in B, and a change to one gives two different
results" is a finding. "This could be more modular" is not, and neither is a missing check
for a state that no path in the system leads to.

## 2. A finding needs a realistic scenario and a severity

**Scenario.** Name the concrete case in which the issue causes harm: this input, in this
state, leads to this wrong outcome. The case has to be realistic: it can happen in the system
as it is designed, deployed and used, given the boundaries. When you cannot name such a case,
you do not have a finding.

**Verified.** Check each finding in the code or the document before you report it. A
suspicion is not a finding, and the report of a sub-agent is a lead, not evidence.

**Severity.**

| Severity | Meaning |
|---|---|
| Critical | Data is lost or corrupted, data is exposed or access is granted wrongly, the system fails for everyone, or the change cannot be released or rolled back. |
| High | A main scenario of the design gives a wrong result or fails; a contract does not match its consumers; a behaviour the design promises is missing. |
| Medium | A realistic but less common scenario gives a wrong result or fails; code and design disagree in a way that would mislead the next reader; a main behaviour has no test; the change implements a rule or computation a second time. |
| Low | Anything else that is real: an unclear name, a small inconsistency, harm that is unlikely and small. |

**The bar.** The bar is the lowest severity that always gets fixed. The default is medium;
the user can set another when starting a review. Fix findings at or above the bar, and the
simple ones below it, as the next paragraph says. List the others below the bar, and do not
fix them, also not when one sits next to a line you are changing anyway. The list below the
bar holds real findings only: each still has its scenario, in one line. An observation that
is not a defect does not belong on it.

**Simple findings.** A finding is simple when all of these hold:

- the fix is clear: the design, the code or the documents show what is right, and there is
  nothing for the user to choose or to confirm. When two documents disagree and nothing says
  which one is right, the fix is not clear, however small it is;
- it stays inside the design and within the constraints the user set for the session;
- it is a document fix (such as an inconsistency), a test fix, or a code fix small enough to
  need no review of its own.

The review of a design and the review of an implementation fix a simple finding whatever its
severity, because asking about it would cost the user more than the fix. When in doubt, it is
not simple: below the bar it is listed, with what the user would have to decide. Every other
use of this file fixes only at or above the bar.

Finding nothing at or above the bar is a valid result. Say so, and do not lower your
standards for what counts in order to have something to report.

## 3. The boundaries come from the design

Section 5 of the design doc records non-goals, assumptions, accepted risks and deferred work.

- A finding that falls under one of these rows is not raised.
- Measure the work against what the design set out to do, not against an ideal system. Do not
  add requirements.
- When a boundary itself looks like it leads to critical harm, say so once, as a question to
  the user. Do not treat it as a finding and do not fix it.
- For a change without a design doc, the boundaries are the intent and the settled decisions
  the user states.

## 4. How a finding is written

One line of identification, then three short parts:

```
F<n> · <severity> · <correctness | completeness | readability> · <file:line or document section>
What is wrong: ...
Scenario: <input and state> leads to <wrong outcome>
Fix: <what to change, and whether in the code or in the document>
```

## 5. Fixing

- A fix is the smallest change that removes the finding. It is not a redesign and not an
  occasion for other improvements, and it guards against the scenario of the finding only.
- A fix in code comes with a test that fails without it, unless it changes no behaviour, such
  as a better name, and with the document changes the fix makes necessary.
- **When code and design disagree,** the design is the reference: change the code. When you
  think the design is the wrong side, that is a question to the user, not a fix. A plain
  factual slip in a document, such as a wrong name, is corrected directly.
- A finding whose fix needs a decision, or would reshape code outside the change, becomes a
  question to the user.
- A finding may be declined only with a concrete reason. When the reason is about behaviour,
  propose it to the user as a boundary or a decision for the design doc, so that the next
  review does not raise it again.

## 6. Rounds

- **Round 1 is the review:** read, find, verify, fix.
- **Each later round checks only the fixes of the round before it.** Is each fix correct and
  complete? Did it break something next to it? Are the documents and the tests in step with
  it? A later round does not review the whole work again.
- Stop early when a round fixes nothing. Stop at the round limit in any case, and say what the
  last round changed that no round has checked.
- Another full review is a new invocation, and the user's decision. Do not start one because
  there may be more to find; there always is.

## 7. Fresh eyes

A reviewer who wrote the work reads what was meant, not what is there.

- The best reviewer is a session that did not write the work. When the work was written
  earlier in this same conversation, say so in the closing message. Do not say it otherwise:
  a new session did not write the work, whoever the commits name.
- When the session can run sub-agents, let read-only sub-agents do the reading, each with a
  narrow scope. A brief for one contains: its scope; the documents to measure against; the
  path of this file; that it changes nothing; that it checks each finding before reporting
  it; the finding format of section 4; and that it ends with a note on what it read fully and
  what only in part.
- What sub-agents report are leads. Check each one yourself before it counts as a finding,
  and remove duplicates.

## 8. The closing message of a review

1. **Result:** what was reviewed, at which bar, in how many rounds, and how many findings
   were fixed, turned into questions, declined, and left below the bar. When nothing was
   found at or above the bar, say that plainly.
2. **Fixed:** each finding in the format of section 4, with what was changed. Then the simple
   findings that were below the bar, one line each with what was changed.
3. **Questions for you:** each put so that it can be decided from the chat alone
   ([stops.md](stops.md), section 3).
4. **Declined:** each with its reason.
5. **Below the bar:** not fixed. For each, in short: the follow-up you recommend and why, what
   the fix would take, and what happens if it waits. The first that matches decides:
   - **A task of its own:** the fix needs a design, a review or a release of its own.
   - **Fix now:** the fix is small, and this change caused the finding or already touches its
     code. When something is open, put the question with your recommendation; while it is
     not answered, the finding belongs to the shared task.
   - **One shared task:** the rest, sorted into "needs a decision" and "can wait", where the
     harm is too small to be worth touching the code now.

   Findings with one cause get one follow-up. The user can move any finding. Offer to create
   the tasks in the tracker, and create them only after the user agrees. A finding that is
   fixed now gets no task. Each task can be done without the report: the scenario, the code,
   the fix, the test, and what is still to be decided.
6. **Checks:** the commands and their results, and what was not run.
7. **What changed where:** the document sections and the files, and the state in git.
8. **Next:** the next command.
