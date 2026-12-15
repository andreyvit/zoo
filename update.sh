#!/usr/bin/env bash
set -euo pipefail

usage() {
  echo "usage: $0 SOURCE_REPO {codex|claude|zoo}..." >&2
}

if [[ $# -lt 1 ]]; then
  usage
  exit 2
fi

source_repo="$1"
shift

update_codex=false
update_claude=false
update_zoo=false
any_update_specified=false

for update_target in "$@"; do
  case "$update_target" in
    codex)
      update_codex=true
      any_update_specified=true
      ;;
    claude)
      update_claude=true
      any_update_specified=true
      ;;
    zoo)
      update_zoo=true
      any_update_specified=true
      ;;
    *)
      echo "error: unknown update target '$update_target'" >&2
      usage
      exit 2
      ;;
  esac
done

if [[ "$any_update_specified" == false ]]; then
  echo "error: specify at least one update target" >&2
  usage
  exit 2
fi

source_codex="$source_repo/.codex"
source_claude="$source_repo/.claude"
source_skills="$source_repo/.agents/skills"
source_zoo="$source_repo/.zoo"
script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
target_codex="$script_dir/.codex"
target_claude="$script_dir/.claude"
target_skills="$script_dir/skills"
target_zoo="$script_dir/.zoo"

managed_skill_names=(zoo terse linus)
managed_skill_prefixes=(zoo)

require_dir() {
  if [[ ! -d "$1" ]]; then
    echo "error: '$1' is not a directory" >&2
    exit 1
  fi
}

ensure_distinct_dirs() {
  local source_abs="$1"
  local target_abs="$2"
  local name="$3"

  if [[ "$source_abs" == "$target_abs" ]]; then
    echo "error: source $name and target $name are the same directory" >&2
    exit 1
  fi
}

sync_optional_dir() {
  local source_dir="$1"
  local target_dir="$2"

  rm -rf "$target_dir"
  if [[ -d "$source_dir" ]]; then
    cp -R "$source_dir" "$target_dir"
  fi
}

remove_managed_skills() {
  local target_skills_dir="$1"
  local name
  local prefix

  if [[ ! -d "$target_skills_dir" ]]; then
    return 0
  fi

  for name in "${managed_skill_names[@]}"; do
    rm -rf "$target_skills_dir/$name"
  done
  for prefix in "${managed_skill_prefixes[@]}"; do
    find "$target_skills_dir" -mindepth 1 -maxdepth 1 -name "$prefix-*" -exec rm -rf {} +
  done
}

sync_optional_project_skills() {
  local source_skills_dir="$1"
  local target_skills_dir="$2"
  local name
  local prefix
  local skill

  remove_managed_skills "$target_skills_dir"

  if [[ -d "$source_skills_dir" ]]; then
    mkdir -p "$target_skills_dir"
    for name in "${managed_skill_names[@]}"; do
      if [[ -e "$source_skills_dir/$name" ]]; then
        cp -R "$source_skills_dir/$name" "$target_skills_dir/"
      fi
    done
    shopt -s nullglob
    for prefix in "${managed_skill_prefixes[@]}"; do
      for skill in "$source_skills_dir"/"$prefix"-*; do
        cp -R "$skill" "$target_skills_dir/"
      done
    done
    shopt -u nullglob
  fi
}

require_dir "$source_repo"
ensure_distinct_dirs "$(cd -- "$source_repo" && pwd -P)" "$(cd -- "$script_dir" && pwd -P)" "repositories"

# Both harnesses install project skills in .agents/skills.
if [[ "$update_codex" == true || "$update_claude" == true ]]; then
  require_dir "$source_skills"
  mkdir -p "$target_skills"
  source_skills_abs="$(cd -- "$source_skills" && pwd -P)"
  target_skills_abs="$(cd -- "$target_skills" && pwd -P)"
  ensure_distinct_dirs "$source_skills_abs" "$target_skills_abs" "skills"
  sync_optional_project_skills "$source_skills_abs" "$target_skills_abs"
fi

if [[ "$update_codex" == true ]]; then
  if [[ -d "$source_codex" && -d "$target_codex" ]]; then
    source_codex_abs="$(cd -- "$source_codex" && pwd -P)"
    target_codex_abs="$(cd -- "$target_codex" && pwd -P)"
    ensure_distinct_dirs "$source_codex_abs" "$target_codex_abs" ".codex"
  fi

  remove_managed_skills "$target_codex/skills"
fi

if [[ "$update_claude" == true ]]; then
  if [[ -d "$source_claude" ]]; then
    if [[ -d "$target_claude" ]]; then
      source_claude_abs="$(cd -- "$source_claude" && pwd -P)"
      target_claude_abs="$(cd -- "$target_claude" && pwd -P)"
      ensure_distinct_dirs "$source_claude_abs" "$target_claude_abs" ".claude"
    fi

    if [[ -d "$source_claude/commands" ]]; then
      mkdir -p "$target_claude"
      sync_optional_dir "$source_claude/commands" "$target_claude/commands"
    else
      rm -rf "$target_claude/commands"
    fi
  fi
fi

if [[ "$update_zoo" == true ]]; then
  require_dir "$source_zoo"
  mkdir -p "$target_zoo"

  source_zoo_abs="$(cd -- "$source_zoo" && pwd -P)"
  target_zoo_abs="$(cd -- "$target_zoo" && pwd -P)"
  ensure_distinct_dirs "$source_zoo_abs" "$target_zoo_abs" ".zoo"

  cp -R "$source_zoo_abs"/. "$target_zoo_abs/"
fi
