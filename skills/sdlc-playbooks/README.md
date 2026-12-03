# Playbooks

A playbook is a step-by-step procedure for a kind of task that comes back, together with the
design preferences applied to that kind of task. The skills read this index when they start a
design level, a plan or a phase, and load a playbook only when its "use when" line matches
the work at hand.

This folder holds playbooks about public technologies and practices. They contain nothing
about any company or application. A playbook about one project lives in that project's
repository, where its instruction files say.

## Index

| Playbook | Use when |
|---|---|
| [Add a database migration (Flyway)](database-migration-flyway.md) | A change adds or alters tables, columns, indexes or constraints in a project that manages its database schema with Flyway. |
| [Offer shared catalog items that customers copy and adapt](catalog-and-customer-copies.md) | A product ships reusable definitions, such as rules, queries, prompts or templates, that each customer can take into their own configuration and adapt. |
| [Put a change behind a feature flag](feature-flag.md) | A change has to be deployable without being active, or has to be switched on per environment or per customer. |

## How playbooks change

- A new playbook starts from the skeleton in
  [../sdlc-method/templates/playbook.md](../sdlc-method/templates/playbook.md), with the status
  "Draft", and gets a row in the index above.
- The `retro` skill proposes changes to playbooks from what happened in sessions. It rewords
  or replaces text before it adds any.
- A playbook stays "Draft" until the person who uses it has confirmed it.
