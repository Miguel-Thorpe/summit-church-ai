#!/usr/bin/env bash
# Copies the kit's skills into ~/.claude/skills for Claude Code.
# A skill you already have is left alone (yours wins). Flags:
#   --update          replace only the skills this script installed before
#   --no-superpowers  skip the Superpowers skills (use when the Superpowers
#                     plugin is installed, so the same skills do not load twice)
set -euo pipefail
cd "$(dirname "$0")/.."

dest="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
mark=".summit-church-ai"
update=0; nosp=0
for arg in "$@"; do
  case "$arg" in
    --update) update=1 ;;
    --no-superpowers) nosp=1 ;;
    *) echo "unknown flag: $arg" >&2; exit 2 ;;
  esac
done
# The Superpowers skills copied into this kit (see scripts/upstream.json).
SUPERPOWERS=" brainstorming writing-plans executing-plans systematic-debugging verification-before-completion using-superpowers writing-skills "

mkdir -p "$dest"
added=0; updated=0; kept=0
stage=""; old=""; target=""
# On any failure: put a moved-aside skill back, and drop a half-made copy.
cleanup() {
  if [ -n "$old" ] && [ -e "$old" ] && [ ! -e "$target" ]; then mv "$old" "$target"; fi
  if [ -n "$stage" ]; then rm -rf "$stage"; fi
}
trap cleanup EXIT
trap 'exit 130' INT TERM

# Copy beside the destination first, then move into place. If a step fails, the
# old skill is put back, so a failed install leaves no half-copied skill.
copy_in() {
  stage="$dest/.$1.kit-new.$$"
  rm -rf "$stage"
  cp -R "$2" "$stage"
  touch "$stage/$mark"
}

for src in skills/*/; do
  name="$(basename "$src")"
  [ -f "$src/SKILL.md" ] || continue
  if [ "$nosp" = 1 ] && [[ "$SUPERPOWERS" == *" $name "* ]]; then continue; fi
  target="$dest/$name"
  if [ -e "$target" ] || [ -L "$target" ]; then
    if [ "$update" = 1 ] && [ ! -L "$target" ] && [ -f "$target/$mark" ]; then
      copy_in "$name" "$src"
      old="$dest/.$name.kit-old.$$"
      mv "$target" "$old"
      mv "$stage" "$target"; stage=""
      rm -rf "$old"; old=""
      updated=$((updated + 1))
    else
      echo "kept yours: $name"
      kept=$((kept + 1))
    fi
    continue
  fi
  copy_in "$name" "$src"
  mv "$stage" "$target"; stage=""
  added=$((added + 1))
done

echo
echo "Added $added, updated $updated, kept $kept existing skill(s) in $dest."
echo "Start a new Claude Code session to load them."
cat <<'EOF'

Some skills need a program: watch (yt-dlp and ffmpeg) and webapp-testing
(Python and Playwright) each say how in their SKILL.md. Install those only
when you need them.
EOF
