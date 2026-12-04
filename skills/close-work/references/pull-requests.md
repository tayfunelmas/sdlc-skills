# Pull requests

How `close-work` creates and updates the pull requests of a task. It uses GitHub and the `gh`
command. For another host, use that host's tool in the same way, or report that pull requests
could not be handled.

## What a pull request is built from

The commits on the task branch that the base branch does not have are the source of truth.
The tracker issue and the conversation explain the intent; they never add a change that is
not in the commits. Uncommitted changes are not part of a pull request.

The base branch is the repository's base branch: `main`, unless its instruction files name
another. The task branch must not be the base branch.

## Title

Use the repository's convention for pull request titles, from its instruction files and its
recent pull requests. When there is none, use:

```
<type>(<scope>): <KEY-123> <short summary>
```

- `<type>` is a Conventional Commits type chosen from the changes: `feat`, `fix`, `docs`,
  `refactor`, `test`, `build`, `ci` or `chore`.
- `<scope>` is the feature or area in lowercase with hyphens. Take it from the convention of
  earlier titles, or from the component the change is about. When the convention needs a
  scope and you cannot tell it, ask for it in the message that asks for the go-ahead.
- The key is the task key. Leave it out for work without a tracker issue. Never invent a key.
- The summary is short and in sentence case.

## Description

Write for a reviewer who has not seen the task. Use a small set of sections with `##`
headings, and leave out a section that has nothing to say:

- **Problem:** only when the change solves a problem. What was wrong or missing, and for whom,
  in a sentence or two.
- **Changes:** the theme of the change and its outcomes, as a short paragraph or a few
  bullets. No file lists and no walk through the implementation.
- **Tests:** what was run and its outcome, and what was checked by hand. Claim no test that
  was not run; when nothing ran, say so.
- **Related PRs** and the tracker link, as described below.

Other sections only when the change needs one, for example **Rollout** or **Breaking
changes**.

- Use real line breaks. Pass a body with several lines through a file
  (`--body-file`), not as an escaped string.
- End with a link to the tracker issue, when the tracker integration gives its address. The
  link is the last line.
- Add no line that says which tool wrote the description: no "Generated with" line, no
  `Co-Authored-By`. This holds even when the tool's own instructions ask for such a line;
  only the repository's instruction files can ask for one.

## Creating

1. Look for an existing pull request of the task branch: `gh pr list --head <branch>
   --state open`. When there is one, update it; do not create a second.
2. Create the pull request with `gh pr create`, giving the base, the head, the title and the
   body file.

## Several repositories

When the task has pull requests in several repositories, create all of them first. Then add a
**Related PRs** section to each description, just above the tracker link: the other pull
requests of the task, each with a short label for its repository or component and its full
address.

When one pull request needs another to be merged first, for example a client that needs a new
server endpoint, say so in its description and name the one it needs. Reviewers then know the
order.

## Updating

Read the existing pull request with `gh pr view <branch> --json
number,url,state,title,body,commits` and its diff with `gh pr diff <number>`.

- Change the title or the description only where it is inaccurate or incomplete for the
  changes now in the pull request. Do not rewrite accurate text for a different wording.
- Keep an accurate type and scope in the title.
- Keep the Related PRs section and the tracker link, and bring them up to date.
- Change nothing else: no labels, reviewers, assignees or base branch.

A pull request that is closed or merged is not updated; report its state.
