# Bulk discount that shoppers can see

> **Proposed product design.** This document describes a feature that is not built yet: what
> users will see and do. The technical design is in a separate design doc.

## Status

| | |
|---|---|
| Document | Proposed product design |
| Task | Bulk discount from 10 items |
| Repositories | shop |
| Prototype | `python3 -m shop` |
| Design doc | Not written yet |
| Open questions | 0 |

| Level | State | Date |
|---|---|---|
| 1. Users and requirements | Approved | 2026-01-10 |
| 2. Product model and flows | Approved | 2026-01-11 |
| 3. Screens | Approved | 2026-01-12 |
| 4. Prototype | Built, awaiting approval | 2026-01-14 |

## 1. Summary

A shopper who orders 10 items or more wants to know what the order costs with the discount.

## 2. Users and requirements

| ID | Requirement | Source |
|---|---|---|
| R1 | A shopper sees the total of an order, with the discount applied | The task |

## 3. Product model and flows

An order has a quantity and a unit price. The shopper gives both and reads the total.

## 4. Screens

### 4.1 Order total

The command line prints the total of the order in cents.

## 5. Boundaries

| ID | Kind | Applies to | Statement | Reason | Decided |
|---|---|---|---|---|---|
| B1 | Assumption | Whole design | The shop calculates totals; there is no stored order. | It has no database. | 2026-01-10 |

## 6. Prototype

### 6.1 Where it runs

`python3 -m shop <quantity> <unit price in cents>`

### 6.2 Sample data

The sample orders in `shop/pricing.py`: one below the discount and one with it.

### 6.3 Slices

| # | Slice | Screens or flows | State |
|---|---|---|---|
| 1 | Sample data and entry point | 4.1 | Built, 2026-01-14 |

**Last work:** slice 1, 2026-01-14

- **Not this work:** none

## 7. Handoff to the technical design

Not written yet (level 4).

## 8. Decisions

None yet.

## 9. Open questions

None.

## 10. Glossary

| Term | Name users see | Meaning |
|---|---|---|
| Order total | Total | What the shopper pays, in cents |
