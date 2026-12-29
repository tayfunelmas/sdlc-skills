# Implementation plan: Bulk discount from 10 items

> Level 4 of [Bulk discount from 10 items](../design/bulk-discount.md). Temporary: not committed
> when the work is closed.

## Status

| | |
|---|---|
| Task | Bulk discount from 10 items |
| Design doc | [Bulk discount from 10 items](../design/bulk-discount.md), level 3 approved on 2026-01-12 |
| Plan | Approved |
| Repositories | shop (holds this plan) |
| Next | Phase 1: Pricing |

## Phases

| # | Phase | Kind | Repositories | Builds on | State |
|---|---|---|---|---|---|
| 1 | Pricing | Component | shop | | Not started |
| 2 | Command line | Component | shop | 1 | Not started |

## Progress notes

None.

## 1. Overview

Phase 1 gives the discount a function of its own and starts it at 10 items. Phase 2 prints it on
the command line, which needs the function of phase 1.

## 2. Contracts

The change has no contracts phase, because it changes no contract that exists.
`order_total(quantity, unit_price)` keeps its signature. Phase 1 adds one function to
`shop/pricing.py`: `order_discount(quantity, unit_price)`, which returns the discount in cents
as an integer.

## 3. Phases in detail

### Phase 1: Pricing

- **Implements:** [4.1 Pricing](../design/bulk-discount.md#41-pricing)
- **Exposes:** `order_discount`

#### Changes

- `shop/pricing.py`: new function `order_discount(quantity, unit_price)`. `order_total` subtracts
  its result and no longer calculates the discount itself.

#### Tests

| Test | Kind | Scenario |
|---|---|---|
| `OrderTotalTest.test_order_of_exactly_ten_items_gets_the_discount` | Unit | The total is 900 when 10 items at 100 cents are ordered |
| `OrderDiscountTest.test_discount_starts_at_ten_items` | Unit | The discount is 0 for 9 items and 100 for 10 items at 100 cents |

#### Done when

- `python3 -m unittest discover -s tests -t .` passes.

#### Commit message

`fix(pricing): apply the bulk discount from 10 items`

### Phase 2: Command line

- **Implements:** [4.2 Command line](../design/bulk-discount.md#42-command-line)
- **Builds behind:** `order_discount`

#### Changes

- `shop/__main__.py`: `main` prints `Discount: <cents>` before `Total: <cents>`.

#### Tests

None. The command line is tried by hand, with the steps in section 4.

#### Done when

- `python3 -m unittest discover -s tests -t .` passes.
- The steps of section 4 give the results they name.

#### Commit message

`feat(cli): print the discount of an order`

## 4. Testing on a local stack

| Step | Expect |
|---|---|
| `python3 -m shop 10 100` | `Discount: 100`, then `Total: 900` |
| `python3 -m shop 9 100` | `Discount: 0`, then `Total: 900` |

## 5. Deployment and rollout

None. The shop is not released (boundary B1).

## 6. Decisions, discoveries and changes of plan

None yet.

## 7. Known unrelated failures

None known.

## 8. Open questions

None.

## 9. Review findings

None.
