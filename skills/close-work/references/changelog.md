# The changelog entry

How `close-work` writes the changelog entry of a task: one consolidated summary of what the
task changed across all its repositories, in the style of a release note.

## Where it goes

By default the entry goes into a field named "Changelog" on the tracker issue. The
repository's instruction files may name another field, or another place for release notes.

- Find the field by its name with the tracker integration's field search. Do not guess a
  field identifier.
- When the tracker has no such field, do not write anywhere else. Give the entry in the
  closing message and say that there was no place for it.
- When the tracker cannot be reached, report that and stop this step. Never write an entry
  for an issue you have not read.

Change nothing else on the issue: no status, no comments, no links, no assignee.

## Collect the changes

Run the bundled collector, which lies in the `scripts` directory of this skill. It only reads,
apart from `git fetch`:

```bash
<this skill's directory>/scripts/collect_changes.sh <task directory or repository> <KEY-123>
```

For each repository of the task it prints the pull requests of the task branch with their
descriptions, the commits on the branch that the base branch does not have, the commits on
the base branch that mention the key, and the uncommitted changes.

How to read it:

- **Work that is not merged yet:** the commits on the branch are the source of truth, with
  their open pull request.
- **A task that is already merged:** the branch often equals the base branch, so "not on the
  base branch" is empty. Then the merged pull requests and the commits on the base branch
  that mention the key are the source of truth.
- **Leave out** pull requests that were closed without merging, merge commits, and
  uncommitted changes. Mention uncommitted or unpushed work in the closing message.
- A pull request description can be out of date. When it disagrees with the commits, or a
  repository has commits without a pull request, read the diff. Claim nothing the diffs do
  not support.

When no repository has changes for the task, report that and write nothing.

## Write the entry

The readers are the people who read release notes: product, support, testing and other
teams. They are not the code reviewers.

- Start with the affected area as a prefix, in the style the tracker project already uses.
  Take the area from the issue's component and from the changes, not from repository names.
  Use `Internal:` for changes users cannot see, such as build, refactoring, tooling or tests.
- For a change of behaviour, write a `Before:` paragraph and an `After:` paragraph. For a
  purely new capability or an internal change, one or two plain sentences are enough.
- Describe outcomes: what users, administrators or operators can now do or will notice.
  Include what matters for a release: new endpoints, configuration or permissions, database
  migrations, a required order of deployment between repositories, limits, and behaviour that
  was removed.
- Tell one story across the repositories. Name a component only where it helps.
- Keep it short, usually two to six sentences. Use a list only for several independent
  outcomes, with at most about five items.
- No file lists, test results, pull request links or commit hashes.

## Create or update

- **The field is empty:** write the entry.
- **The field has content:** compare it with the collected changes. Keep what is still true,
  including text a person added by hand, such as rollout notes. Correct what is wrong and add
  what is missing. When nothing material changed, leave the field alone and say that it is
  current. When your update would remove or contradict something the commits do not explain,
  show both versions and ask.

Write only this field, in the format the tracker's interface requires. Jira Cloud, for
example, takes a rich-text field as an Atlassian Document Format document, not as a Markdown
string:

```json
{"type": "doc", "version": 1, "content": [
  {"type": "paragraph", "content": [{"type": "text", "text": "Notifications:"}]},
  {"type": "paragraph", "content": [{"type": "text", "text": "Before: ..."}]},
  {"type": "paragraph", "content": [
    {"type": "text", "text": "After: links use "},
    {"type": "text", "text": "/v2/items/<id>", "marks": [{"type": "code"}]},
    {"type": "text", "text": "."}]}
]}
```

Text nodes must not be empty, and each line is its own paragraph.

Read the field back afterwards to confirm the write. When the write returned an error or an
unclear result, read the field before you try again, so that you never write twice blindly.
