# Bulk discount from 10 items

> **Proposed design.** This document describes a change that is not implemented yet. Sections 3
> and 4 describe the system as it will be after the change.

## Status

| | |
|---|---|
| Document | Proposed design |
| Task | Bulk discount from 10 items |
| Repositories | shop |
| Implementation plan | [Implementation plan](../plans/bulk-discount.md) |
| Open questions | None |

| Level | State | Date |
|---|---|---|
| 1. Problem analysis | Approved | 2026-01-10 |
| 2. High-level solution | Approved | 2026-01-11 |
| 3. Detailed design | Approved | 2026-01-12 |
| 4. Implementation plan | Approved | 2026-01-13 |
| Design review | Done, bar medium | 2026-01-13 |
| Implementation | Not started | |

## 1. Summary

The shop promises a discount of 10 percent on orders of 10 items or more. A customer who orders
exactly 10 items pays the full price, and nobody can see from the command line whether a
discount was applied.

The discount gets a calculation of its own, which starts at 10 items. The total and the command
line both use it.

## 2. Problem

`order_total` in [shop/pricing.py](../../shop/pricing.py) applies the discount only when the
quantity is greater than 10. The README promises it from 10 items. An order of 10 items at 100
cents costs 1000 cents today and should cost 900. The command line prints only the total.

A solution must meet two goals:

- **G1:** an order of exactly 10 items gets the bulk discount.
- **G2:** the command line prints the discount in cents next to the total.

## 3. Solution overview

The discount is calculated in one place. The total subtracts it, and the command line prints
it, so the two can never disagree.

| Component | Responsibility | Repository | New or changed | Detail |
|---|---|---|---|---|
| Pricing | Calculates the discount and the total of an order | shop | Changed | [4.1](#41-pricing) |
| Command line | Prints the discount and the total | shop | Changed | [4.2](#42-command-line) |

The alternative, to change only the comparison and to calculate the discount again in the
command line, would write the rule twice.

## 4. Detailed design

### 4.1 Pricing

The discount of an order is 10 percent of quantity times unit price when the quantity is 10 or
more, and 0 otherwise. A part of a cent is rounded down. The total is quantity times unit price
minus the discount. An order of 10 items at 100 cents has a discount of 100 and a total of 900.

### 4.2 Command line

The command prints two lines: `Discount: <cents>`, then `Total: <cents>`. An order without a
discount prints `Discount: 0`.

## 5. Boundaries

| ID | Kind | Applies to | Statement | Reason | Decided |
|---|---|---|---|---|---|
| B1 | Assumption | Whole design | The shop is not released. No data migration and no backward compatibility are needed. | AGENTS.md | 2026-01-10 |
| B2 | Non-goal | Command line | Invalid arguments are not handled. | D2 | 2026-01-12 |

## 6. Tests

Unit tests prove the pricing rules. The command line has no automated test. It is tried by hand,
with the steps in section 4 of the plan.

## 8. Decisions

| ID | Date | Level | Decision | Reason | Sections changed |
|---|---|---|---|---|---|
| D1 | 2026-01-10 | 1 | A discount is rounded down to whole cents. | It is the behaviour of today. | 4.1 |
| D2 | 2026-01-12 | 3 | Invalid arguments are left as they are. | The task is about the discount. | 5 |

## 9. Open questions

None.

## Appendix A. Test list

### A.3 Unit tests

`tests/test_pricing.py` covers orders below and above the bulk quantity.
