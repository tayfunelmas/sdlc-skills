#!/usr/bin/env bash
# Link the skills of this checkout into Claude Code's personal skills folder, and keep the
# links in step with the checkout.
#
# Run from the root of this repository:
#   scripts/link-skills.sh [--dry-run] [--target DIR]
#
#   --dry-run     show what would change, change nothing
#   --target DIR  the folder to link into (default: ~/.claude/skills)
#
# What it does:
#   - Every entry of skills/ gets a link <target>/<name> pointing to <checkout>/skills/<name>.
#   - A link in <target> that points into this checkout's skills/ but no longer matches an
#     entry there, because the entry was deleted or renamed, is removed.
#   - Everything else in <target> is left alone: other skills, and links to other places.
#     When one of them has the name of an entry of skills/, it is reported and not replaced.
#     Remove or rename it yourself, then run the script again.
#
# Exit status: 0 when everything is in step, 1 when an entry could not be linked.
set -euo pipefail

target="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills"
dry_run=0
while [ $# -gt 0 ]; do
  case "$1" in
    --dry-run) dry_run=1 ;;
    --target) target=${2:?--target needs a directory}; shift ;;
    -h|--help) sed -n '2,19p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "Unknown argument: $1 (see --help)" >&2; exit 2 ;;
  esac
  shift
done

if [ ! -d skills ] || [ ! -f scripts/link-skills.sh ]; then
  echo "Run this script from the root of the sdlc-skills repository." >&2
  exit 2
fi
source_dir="$(pwd -P)/skills"

branch=$(git branch --show-current 2>/dev/null || true)
if [ "$branch" != main ]; then
  echo "Note: the checkout is on '${branch:-a detached HEAD}', not main. The links will serve what is checked out." >&2
fi

act() {
  if [ "$dry_run" -eq 1 ]; then echo "  would run: $*"; else "$@"; fi
}

# Print the absolute, physical path a link points to (its parent folder resolved when it
# exists), or nothing when the argument is not a link.
link_dest() {
  local dest parent
  dest=$(readlink "$1") || return 0
  case "$dest" in /*) ;; *) dest="$(dirname "$1")/$dest" ;; esac
  if parent=$(cd "$(dirname "$dest")" 2>/dev/null && pwd -P); then
    dest="$parent/$(basename "$dest")"
  fi
  printf '%s\n' "$dest"
}

linked=0 kept=0 removed=0 conflicts=0

if [ ! -d "$target" ]; then
  echo "Creating $target"
  act mkdir -p "$target"
fi

# 1. Remove links into this checkout that no longer match an entry of skills/.
for link in "$target"/* "$target"/.[!.]*; do
  [ -L "$link" ] || continue
  dest=$(link_dest "$link")
  case "$dest" in "$source_dir"/*) ;; *) continue ;; esac
  name=$(basename "$link")
  if [ "$dest" != "$source_dir/$name" ] || [ ! -d "$source_dir/$name" ]; then
    echo "Removing stale link: $name -> $(readlink "$link")"
    act rm "$link"
    removed=$((removed + 1))
  fi
done

# 2. Link every entry of skills/.
for entry in "$source_dir"/*/; do
  [ -d "$entry" ] || continue
  name=$(basename "$entry")
  link="$target/$name"
  if [ -L "$link" ] && [ "$(link_dest "$link")" = "$source_dir/$name" ]; then
    kept=$((kept + 1))
  elif [ -e "$link" ] || [ -L "$link" ]; then
    if [ -L "$link" ]; then what="a link to $(readlink "$link")"; else what="a folder or file that is not a link"; fi
    echo "NOT LINKED: $name. $target/$name already exists as $what." >&2
    conflicts=$((conflicts + 1))
  else
    echo "Linking: $name"
    act ln -s "$source_dir/$name" "$link"
    linked=$((linked + 1))
  fi
done

prefix=""; [ "$dry_run" -eq 1 ] && prefix="(dry run) "
echo "${prefix}$linked linked, $kept already in place, $removed stale removed, $conflicts not linked."
if [ "$conflicts" -gt 0 ]; then
  echo "Remove or rename the entries reported above, then run the script again." >&2
  exit 1
fi
