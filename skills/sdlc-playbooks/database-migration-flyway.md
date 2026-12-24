# Playbook: Add a database migration (Flyway)

| | |
|---|---|
| Use when | A change adds or alters tables, columns, indexes or constraints in a project that manages its database schema with Flyway. |
| Do not use when | The change only reads or writes data through tables that exist. For another migration tool the design preferences still hold; the procedure does not. |
| Status | Draft |
| Last changed | 2026-12-24 |

Flyway applies versioned SQL files in the order of their version numbers and records each
applied file with a checksum. The examples assume PostgreSQL.

## Design preferences

- **The schema is a contract.** Tables, columns with their data types, indexes and constraints
  are written out in section 2.1 of the implementation plan and reviewed in the contracts
  phase, before any code uses them. A schema is the contract that is hardest to change later.
- **Constraints live in the database.** Declare `NOT NULL`, foreign keys, unique and check
  constraints in the migration, not only in application code. Every writer is then held to
  them, including scripts and services that come later.
- **A released migration is never edited.** Once a migration has run in a shared environment,
  Flyway compares its checksum on every start. A correction is a new migration.
  The one exception is a wrong `--` comment, when the user accepts that the checksums are
  repaired afterwards (`flyway repair`) in every environment that ran the migration.
- **A migration that is not released yet is edited in place.** Do not follow it with fix-up
  migrations. Nobody has applied it, and a chain of corrections only adds noise. Which of the
  two cases holds is boundary B1 of the design.
- **No data migration and no backward compatibility for what is not released.** When B1 says
  the change is not released, write no backfill and no dual writes. When it is released,
  split the change so that the old and the new application version both work during a
  rollout: first add, then move the data, then remove.
- **A migration must not block production.** On large tables, avoid statements that hold an
  exclusive lock for long. Build an index with `CREATE INDEX CONCURRENTLY`. Add a column as
  nullable or with a constant default. Add a constraint as `NOT VALID` and validate it in a
  second step. A blocked migration stops the deployment, and can stop the service.
- **One migration per concern.** A small migration is easier to review and to place in order
  after a merge.

## Procedure

1. Find the repository's rules for migrations: where the files live, how they are named,
   which checks exist for names and versions, and how migrations are tested. Done when you can
   say the file name of the next migration.
2. Take the next version: one above the highest version on the task branch and on the base
   branch. Done when no other file has that version.
3. Write the migration exactly as section 2.1 of the plan defines the schema. Done when every
   name, type and constraint matches the plan.
4. Go through the statements that write to the changed tables, in the code and in the tests,
   and check each against the new constraints. Done when none of them can violate one.
5. Map the schema in the application code, as part of the contracts phase: fields and types,
   no logic. Done when the build passes.
6. Run the repository's migration checks, and its migration test against a database that the
   test starts itself. Do not connect to a shared database. Done when the schema migrates
   from empty and from the state of the base branch.
7. Update the database documentation the repository keeps. Done when the tables in the
   documents match the migration.
8. After every merge of the base branch, check the versions again. Done when the branch's
   migrations are numbered above the highest version of the base branch.

## Checks before done

- The migration's version is unique and higher than every version on the base branch.
- The file name follows the repository's rule.
- The schema in the plan, the migration and the application mapping agree.
- The migration test passes from an empty schema.
- No statement in the code or the tests can violate a new constraint.
- For a released system: the old application version still works after the migration ran.

## Pitfalls

- **A version collides after a merge.** The base branch brought a migration with the same or
  a higher version. Renumber the branch's migrations above it, keep their order, and update
  what refers to the old version. The base branch is shared and may be released, so the
  branch's side moves.
- **A migration that already ran was edited.** The checksum no longer matches and the
  application fails at start. Restore the file and write a new migration.
- **`CREATE INDEX CONCURRENTLY` inside a transaction.** PostgreSQL refuses it, and Flyway runs
  a migration in a transaction by default. Put the statement into a migration of its own and
  switch the transaction off for that file.
- **A new `NOT NULL` column on a table that has rows.** Without a default the migration
  fails. Add the column with a default, or as nullable and tighten it later.
- **A check constraint that existing writes violate.** The migration succeeds on an empty
  table and the application fails later. Step 4 exists for this.
- **A rename that a running version still uses.** In a released system, a renamed column
  breaks the old version during the rollout. Add the new one, move the data, and remove the
  old one in a later release.
