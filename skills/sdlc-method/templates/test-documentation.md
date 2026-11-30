<!--
SKELETON OF THE TEST DOCUMENTATION

The test documentation lets a reader see what is tested and what is not without reading test
code. It lives in the design doc, in two parts:
- section 6 holds the short layer: the strategy, the main tests, and what is not covered;
- Appendix A holds the full list: every integration and component test with its setup and its
  scenario.
It stays in the design doc when the implementation plan is deleted.

How to fill it
- One row per test. A parameterized test gets one row that names its cases.
- The scenario has the form "the system does X when Y happens". It states behaviour, not the
  steps of the test.
- Unit tests are summarized, not listed one by one.
- Section 6 stays short as the list grows. A new test is added to Appendix A; it is added to
  6.2 only when it proves one of the main behaviours of the design.
-->

## 6. Tests

### 6.1 Strategy

<!-- Which kinds of test exist and what each kind proves, then one paragraph on what the tests
have in common: the containers or services they start, the fakes that replace external
systems. Level 3 writes this subsection before any test exists, without the counts. -->

| Kind of test | What it proves | Where it lives | How to run | Tests |
|---|---|---|---|---|
| Component | <what a passing run tells you> | <path> | `<command>` | <count> |
| Integration | <what a passing run tells you> | <path> | `<command>` | <count> |
| Unit | <what a passing run tells you> | <path> | `<command>` | <count> |

### 6.2 Main tests

<!-- The short list: the tests that prove the main behaviours of section 4, about ten rows at
most. The full list is in Appendix A. -->

| Behaviour | Proved by |
|---|---|
| <the system does X when Y happens> | `<TestClass.testName>` |

### 6.3 Not covered

<!-- Behaviour the design describes that no test checks. "Nothing known." when there is none. -->

| Behaviour | Why it is not covered | Risk if it breaks |
|---|---|---|
| <behaviour> | <reason> | <what would go wrong, and how it would be noticed> |

## Appendix A. Test list

<!-- Every integration and component test. One subsection per area or flow, in the order of
section 4. -->

### A.1 Shared setup

<!-- The details of what the tests have in common: fixtures and test data, how external
systems are replaced, and how state is reset between tests. -->

### A.2 <Area or flow>

| Test | Setup | Scenario |
|---|---|---|
| `<TestClass.testName>` | <what exists before the test acts> | <the system does X when Y happens> |

### A.3 Unit tests

<!-- Per class or module under test: what its unit tests concentrate on, in one line. -->

| Unit under test | What its tests cover |
|---|---|
| `<class or module>` | <one line> |
