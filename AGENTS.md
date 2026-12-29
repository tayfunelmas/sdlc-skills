# Instructions for agents working on this repository

This repository holds skills for AI coding agents: a design and development method in which
the agent works one level of detail at a time and stops for the user's approval. The
[README](README.md) explains the method and every skill; read it before you change anything.

## Layout

- `skills/<name>/SKILL.md`: one directory per skill. The first part of a `SKILL.md` is its
  contract (arguments, reads, writes, stops, next); the second part, "Procedure", is the body.
- `skills/sdlc-method/`: rules shared by the skills, and the document skeletons in
  `templates/`. It is not a skill.
- `skills/sdlc-playbooks/`: playbooks about public technologies, with an index. Not a skill.
- `scripts/link-skills.sh`: links the skills into `~/.claude/skills/` and keeps the links in
  step with the checkout.
- `tests/run_scenarios.py`: runs skills in scratch repositories and checks that they stop and
  leave alone what they should. `tests/base/` is the scratch repository, and `tests/states/`
  holds the files that put it into a given state of a task.

## Rules for changing the skills

- **Public and generic.** The skills must fit any company and any application. No company,
  product, repository or person names, no ticket keys, no internal addresses, no local paths.
  Public tools and practices are fine to name. Machine-specific values come from environment
  variables, and the README documents each one.
- **The skills carry the method; repositories carry the domain.** Project conventions (test
  commands, commit format, comment standard) are never written into a skill. A skill tells the
  agent to read them from the repository's own instruction files.
- **A rule shared by several skills lives once, in `skills/sdlc-method/`.** A skill links to it
  instead of repeating it.
- **Replace before adding.** Prefer removing, narrowing or rewording a line over adding one.
  A skill should not get longer with every change.
- **Frontmatter.** `name` equals the directory name: lowercase letters, digits and single
  hyphens. `description` says what the skill does, at most 1024 characters. Every skill has
  `disable-model-invocation: true`, so only the user can start it, and an `argument-hint`.
- **Size.** A `SKILL.md` stays under 500 lines. Move detail into a `references/` file of the
  skill, or into `skills/sdlc-method/` when it is shared.
- **Paths.** Links between files are relative. A skill opens its shared files with the
  file-reading tool, because the shell may not be allowed to reach them through the link.
- **Writing.** Plain sentences, one term for one thing, the reason for a rule rather than
  capital letters. The documents the skills produce follow
  [skills/sdlc-method/documents.md](skills/sdlc-method/documents.md), and so do the skills.
- **Keep the README in step.** When a skill is added, renamed or removed, or its arguments or
  behaviour change, update the README: the lifecycle, the walkthrough and the skill reference.
  A new shared folder or script goes into the repository layout section.

## Checks before you finish

Run these from the root of the repository:

```sh
# Frontmatter and size of every skill
for f in skills/*/SKILL.md; do
  d=$(basename "$(dirname "$f")")
  head -12 "$f" | grep -q "^name: $d$" || echo "name mismatch: $f"
  grep -q '^disable-model-invocation: true$' "$f" || echo "not user-only: $f"
  [ "$(wc -l < "$f")" -lt 500 ] || echo "too long: $f"
done
# Company or machine-specific content
grep -rnE '/Users/|/home/' README.md skills/ scripts/ tests/ | grep -v '/Users/you/'
# Scripts
bash -n scripts/link-skills.sh skills/close-work/scripts/collect_changes.sh
python3 -m py_compile skills/retro/scripts/session_skeleton.py \
  skills/clarify-design-doc/scripts/compare_details.py \
  tests/run_scenarios.py tests/gh_stand_in.py \
  && find skills tests -name __pycache__ -exec rm -rf {} +
```

Check that every relative link in a file you changed points to a file that exists.

**Behaviour** is checked by running the skill. `tests/run_scenarios.py` does this for the rules
that hold the method together: where a skill stops, what counts as an approval, and that nothing
is committed. Run it, or the scenarios a change touches (`--list` names them), when you changed a
stop, an approval, a git rule or how work is reviewed. Each run costs tokens, so ask the user
first. A run that fails once may be chance; run it again before you change a skill for it. When a
skill broke such a rule in real use, add a scenario that fails without the fix.

For anything else, make a scratch repository outside this checkout, link every entry of
`skills/` into its `.claude/skills/`, and start the skill in a fresh session there, for
example `claude -p '/start-work "<a small problem>"'`. A fresh session also tests that the
skill learns its state from the documents. A personal skill in `~/.claude/skills/` with the
same name hides the project-level link, unless the session is started with
`--setting-sources project`. To test `retro`, point `SDLC_SKILLS_DIR` at a scratch copy of
this repository.

## Git

Do not commit, and stage only when the user tells you to. Do not push. Do not change anything
under `~/.claude/skills/` unless the user asks for it.

This repository needs no pull requests. When the user asks for a commit and a push, commit on
`main` and push `main` directly.
