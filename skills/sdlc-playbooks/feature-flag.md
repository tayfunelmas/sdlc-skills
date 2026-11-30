# Playbook: Put a change behind a feature flag

| | |
|---|---|
| Use when | A change has to be deployable without being active, or has to be switched on per environment or per customer. |
| Do not use when | The setting is a permanent option of the product; that is configuration, not a flag. |
| Status | Draft |
| Last changed | 2026-11-30 |

A feature flag is a switch that turns a part of the system on or off without a new
deployment.

## Design preferences

- **The design says what the flag gates.** Section 7 of the design doc names the flag, its
  default, its scope (everywhere, per environment, per customer) and every entry point it
  gates. A review can only check that a flag gates what it should when that is written down.
- **Off means off.** With the flag off, the system behaves as before the change: the new
  endpoints refuse requests, the new scheduled jobs do not run, the new parts of the user
  interface are hidden, and nothing new is written. A flag that only hides a button is not a
  gate.
- **Gate at the entry points.** Check the flag where a request, a job, a message or a
  navigation enters the feature. The code behind it can then assume that the feature is on.
  Fewer checks means fewer places to forget one.
- **One flag per part that is released on its own.** Parts that can be switched on
  separately get separate flags. Do not hide two independent parts behind one flag, and do
  not split one part across several.
- **Use the project's flag mechanism.** Do not add a constant or an environment variable as a
  switch beside a mechanism that exists.
- **The default is off** until the rollout says otherwise, and the value for each environment
  is stated in the deployment configuration.
- **The server decides.** When a server and a client both know the flag, the server refuses
  what is off; the client only hides it.
- **Schema changes are not gated.** Migrations run whatever the flag says. The flag gates
  behaviour, not the shape of the database.

## Procedure

1. Find the project's flag mechanism and its conventions: how a flag is defined, named and
   read, and where flags are documented. Done when you can name an existing flag to follow.
2. Define the flag with the default off. Its name and its default are a contract and belong
   to the contracts phase. Done when the flag can be read on every side that needs it.
3. List the entry points of the feature: routes, scheduled jobs, message consumers, pages
   and menu entries. Gate each. Done when the list in the design doc and the code agree.
4. Write tests for both states: with the flag off, each entry point refuses and nothing
   happens; with it on, the feature works. Done when both sets pass.
5. Set the flag in the deployment configuration of every environment and in the local stack.
   Done when no environment relies on an implicit value.
6. Update the project's list of flags, section 7 of the design doc, and the rollout in
   section 5 of the plan: the order in which environments are switched on, and that switching
   off is the way back. Done when a person can turn the feature on from the documents alone.

## Checks before done

- Every entry point of the feature is on the list in the design doc and checks the flag.
- With the flag off, the tests show no new behaviour and no new writes.
- The flag has a stated value in every environment.
- The rollout says who switches the flag on, where, and in what order.

## Pitfalls

- **Only the user interface is gated.** The endpoints behind it still answer. Gate the server.
- **A scheduled job ignores the flag.** It runs for everyone as soon as the code is deployed.
  Jobs and message consumers are entry points too.
- **Tests run only with the flag on.** The off state is the one that protects production, and
  it is the one nobody tried.
- **The flag is read once at start,** although it is meant to change while the system runs,
  or the reverse. Decide which it is, and say so in the design.
- **An environment was forgotten.** The feature is on in one place because a default differs
  there. Step 5 exists for this.
