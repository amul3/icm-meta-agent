#!/usr/bin/env bash
# Install icm-meta-agent as a global skill plus a global CLAUDE.md block.
# Usage: bash install/install.sh   (from the repo root; safe to re-run)
set -euo pipefail
src="$(cd "$(dirname "$0")/.." && pwd)"
dest="$HOME/.claude/skills/icm-meta-agent"
mkdir -p "$HOME/.claude/skills"
if [ "$src" != "$dest" ]; then rm -rf "$dest"; cp -r "$src" "$dest"; rm -rf "$dest/.git"; fi
md="$HOME/.claude/CLAUDE.md"
touch "$md"
# Replace any earlier block, keep everything else the person wrote.
sed -i.bak '/<!-- icm-meta-agent:start -->/,/<!-- icm-meta-agent:end -->/d' "$md" && rm -f "$md.bak"
cat "$src/install/CLAUDE.md" >> "$md"
echo "installed: $dest and block in $md"
