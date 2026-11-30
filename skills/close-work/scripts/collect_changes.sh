#!/usr/bin/env bash
# Collect the evidence for a task's changes across the repositories of the task.
# Read-only apart from `git fetch`: it never checks out, commits or pushes.
#
# Usage: collect_changes.sh <task directory | repository> <TASK-KEY> [--no-fetch]
#   <task directory>  a directory that holds one git repository per sub-directory
#   <repository>      a single git repository
# Output: a plain-text report with one section per repository.
set -uo pipefail

root=${1:?task directory or repository required}
key=${2:?task key required}
fetch=1
[[ ${3:-} == --no-fetch ]] && fetch=0

# KEY-123 also matches KEY_123.
key_re=$(printf '%s' "$key" | sed 's/-/[-_]/')

# The repositories: the directory itself when it is one, otherwise its sub-directories.
if git -C "$root" rev-parse --show-toplevel >/dev/null 2>&1 &&
   [[ $(cd "$root" && pwd -P) == $(git -C "$root" rev-parse --show-toplevel) ]]; then
  repos=("${root%/}")
else
  repos=()
  for dir in "$root"/*/; do
    git -C "$dir" rev-parse --is-inside-work-tree >/dev/null 2>&1 && repos+=("${dir%/}")
  done
fi

# The base branch of a repository: the remote's default branch, else main.
base_of() {
  local repo=$1 head
  head=$(git -C "$repo" symbolic-ref --quiet --short refs/remotes/origin/HEAD 2>/dev/null)
  if [[ -n $head ]]; then
    printf '%s' "$head"
  elif git -C "$repo" rev-parse --verify --quiet origin/main >/dev/null; then
    printf 'origin/main'
  else
    printf 'main'
  fi
}

for repo in "${repos[@]}"; do
  name=$(basename "$repo")
  branch=$(git -C "$repo" branch --show-current)

  echo "################################################################"
  echo "REPOSITORY: $name"
  echo "PATH: $repo"
  echo "CURRENT BRANCH: ${branch:-<detached>}"

  if ! printf '%s' "$branch" | grep -qiE "$key_re"; then
    echo "SKIPPED: the current branch does not contain $key"
    continue
  fi

  ((fetch)) && git -C "$repo" fetch --quiet origin 2>/dev/null
  base=$(base_of "$repo")
  echo "BASE: $base"

  echo
  echo "== Pull requests with head branch $branch"
  prs=$(cd "$repo" && gh pr list --head "$branch" --state all \
        --json number,title,state,url,mergedAt,body \
        --jq '.[] | "-- PR #\(.number) [\(.state)] \(.title)\n   \(.url)\n   mergedAt: \(.mergedAt // "-")\n--- body:\n\(.body)\n--- end body"' 2>&1)
  echo "${prs:-(none)}"

  echo
  echo "== Commits on $branch that $base does not have (work not merged yet, including unpushed)"
  git -C "$repo" log --no-merges --format='%h %ad %s' --date=short "$base..HEAD" | head -100
  echo "-- diffstat $base...HEAD:"
  git -C "$repo" diff --stat "$base...HEAD" | tail -40

  echo
  echo "== Commits on $base that mention $key (work already merged)"
  git -C "$repo" log --no-merges -i -E --grep="$key_re" --format='%h %ad %s' --date=short "$base" | head -50

  echo
  echo "== Uncommitted changes (not part of the changelog; for information)"
  git -C "$repo" status --short | grep -v '^??' | head -20
done
