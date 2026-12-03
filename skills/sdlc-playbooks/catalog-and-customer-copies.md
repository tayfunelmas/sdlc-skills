# Playbook: Offer shared catalog items that customers copy and adapt

| | |
|---|---|
| Use when | A product ships reusable definitions, such as rules, queries, prompts or templates, that each customer can take into their own configuration and adapt. |
| Do not use when | Every customer uses the same definition unchanged; that is product behaviour, not a catalog. |
| Status | Draft |
| Last changed | 2026-12-03 |

A catalog item is a definition the product maintains for all customers. A customer copy is
the version one customer has taken into their configuration, possibly changed.

## Design preferences

- **The catalog and the customer's configuration are separate.** A customer copy is a record
  of its own that refers to the catalog item it came from. Editing it never changes the
  catalog item, and editing the catalog item never changes a copy.
- **A catalog item has a stable key.** The key does not change when the item is renamed or
  revised, so that copies, results and documents can refer to it.
- **Provenance is visible.** Every copy shows whether it came from the catalog, from which
  item and which version, or whether the customer created it. Users have to know what they
  are looking at before they trust it or change it.
- **Updates are explicit.** A new version of a catalog item does not change active copies. The
  customer sees that an update exists, compares it, and takes it or leaves it.
- **Results keep the definition they ran with.** A result records the version of the
  definition that produced it, so that a later edit does not change what an old result
  means.
- **Runtime settings stay out of the catalog.** Where an item applies, when it runs, who is
  told and whether it is on belong to the customer's copy. The catalog holds such a value only
  as a default, and only when the product needs one.
- **Two ways in.** Users can browse, preview and import a catalog item, and can create their
  own from nothing. Both lead to the same kind of record.

## Procedure

1. List the fields of a definition, and mark each as part of the definition or as a runtime
   setting. Done when every field has one mark.
2. Define the catalog item: its stable key, its version, and the definition fields. Done when
   a revision can be told apart from a new item.
3. Define the customer copy: its reference to the catalog item and version, or none for a
   customer's own, and its runtime settings. Done when a copy can be edited without touching
   the catalog.
4. Define what happens when a catalog item gets a new version: what the customer sees and how
   they take the update. Done when no active copy changes without the customer's action.
5. Make results record the definition version they ran with. Done when an old result can be
   explained after the copy was edited.

## Checks before done

- Editing a copy leaves the catalog item unchanged, and the reverse.
- Every copy shows where it came from.
- A catalog update changes no active copy by itself.
- Results name the definition version they ran with.
- No runtime setting is stored in the catalog item, except as a stated default.

## Pitfalls

- **Copy by reference.** A copy that only points to the catalog item changes when the item
  changes. Store the definition in the copy.
- **Silent updates.** Applying a catalog revision to every customer at once changes behaviour
  that customers rely on, without their knowledge.
- **Losing the source.** A copy without its catalog key and version cannot be offered an
  update, and its results cannot be compared with the catalog's.
