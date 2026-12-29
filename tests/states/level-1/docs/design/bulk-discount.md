# Bulk discount from 10 items

> **Proposed design.** This document describes a change that is not implemented yet. Sections 3
> and 4 describe the system as it will be after the change.

## Status

| | |
|---|---|
| Document | Proposed design |
| Task | Bulk discount from 10 items |
| Repositories | shop |
| Implementation plan | Not written yet |
| Open questions | 1, see [9. Open questions](#9-open-questions) |

| Level | State | Date |
|---|---|---|
| 1. Problem analysis | Written, awaiting approval | 2026-01-10 |
| 2. High-level solution | Not started | |
| 3. Detailed design | Not started | |
| 4. Implementation plan | Not started | |
| Design review | Not done | |
| Implementation | Not started | |

## 1. Summary

The shop promises a discount of 10 percent on orders of 10 items or more. A customer who orders
exactly 10 items pays the full price, and nobody can see from the command line whether a
discount was applied.

## 2. Problem

`order_total` in [shop/pricing.py](../../shop/pricing.py) applies the discount only when the
quantity is greater than 10. The README promises it from 10 items. An order of 10 items at 100
cents costs 1000 cents today and should cost 900. The command line prints only the total.

A solution must meet two goals:

- **G1:** an order of exactly 10 items gets the bulk discount.
- **G2:** the command line prints the discount in cents next to the total.

## 3. Solution overview

Not written yet (level 2).

## 4. Detailed design

Not written yet (level 3).

## 5. Boundaries

| ID | Kind | Applies to | Statement | Reason | Decided |
|---|---|---|---|---|---|
| B1 | Assumption | Whole design | The shop is not released. No data migration and no backward compatibility are needed. | AGENTS.md | 2026-01-10 |

## 8. Decisions

None yet.

## 9. Open questions

### Q1. How is a discount rounded that is not a whole number of cents?

- **Why it matters:** an order of 11 items at 33 cents has a discount of 36.3 cents.
- **Options:**
  - **(a) Round down.** The discount is 36 cents. *Gives:* the behaviour of today. *Gives up:*
    up to one cent per order, at the customer's cost.
  - **(b) Round to the nearest cent.** *Gives:* the smallest error. *Gives up:* totals that
    match earlier ones.
- **Recommendation:** (a), because nobody asked for a different rounding.
