#!/usr/bin/env bash
set -euo pipefail

src_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)/skills/anvil-agent-discipline"
dest_dir="${HERMES_HOME:-$HOME/.hermes}/skills/software-development/anvil-agent-discipline"

if [[ ! -f "$src_dir/SKILL.md" ]]; then
  echo "Missing source skill: $src_dir/SKILL.md" >&2
  exit 1
fi

mkdir -p "$dest_dir"
cp -R "$src_dir"/* "$dest_dir"/

echo "Installed ANVIL skill to: $dest_dir"
echo "Start a new Hermes session, then load skill: anvil-agent-discipline"
