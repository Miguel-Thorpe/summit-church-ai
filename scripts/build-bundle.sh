#!/usr/bin/env bash
# Builds two single-file bundles for AI apps that cannot open the repo folder:
#   summit-church-ai-bundle.md     START-HERE, setup, workflows, guides, and the everyday skills.
#                                  Kept small so a chat app can read it from one link.
#   summit-church-ai-library.md    every other skill and reference file, and all license texts
set -euo pipefail
cd "$(dirname "$0")/.."

RAW="https://raw.githubusercontent.com/Miguel-Thorpe/summit-church-ai/main"

# Skills whose SKILL.md goes in the core bundle. Everything else in skills/ goes in the library.
CORE_SKILLS=(working-protocol model-routing verification-before-completion deslop)

is_core_skill() {
  local f="$1" s
  for s in "${CORE_SKILLS[@]}"; do [[ "$f" == "skills/$s/SKILL.md" ]] && return 0; done
  return 1
}

skill_md() {
  find skills -mindepth 2 -name '*.md' ! -name 'CHANGELOG.md' \
    ! -path 'skills/deslop/voice/voice-profile.md' ! -path 'skills/deslop/voice/samples/*' | sort
}

core=(START-HERE.md README.md)
core+=(setup/*.md best-practices/*.md summit/*.md)
core+=(workflows/README.md)
while IFS= read -r f; do core+=("$f"); done < <(find workflows -mindepth 1 -name '*.md' ! -path workflows/README.md ! -name 'voice-profile-template.md' | sort)
core+=(discipleos/*.md website/*.md seo/*.md)
core+=(skills/README.md)
library=(workflows/voice-profile/voice-profile-template.md)
while IFS= read -r f; do
  if is_core_skill "$f"; then core+=("$f"); else library+=("$f"); fi
done < <(skill_md)
core+=(credits/CREDITS.md credits/licenses/superpowers-MIT.txt credits/licenses/deslop-MIT.txt)
while IFS= read -r f; do library+=("$f"); done < <(find credits/licenses -type f | sort)

write_bundle() {
  local out="$1" title="$2" intro="$3"; shift 3
  {
    echo "# $title"
    echo
    echo "$intro"
    for f in "$@"; do
      echo
      echo "===== FILE: $f ====="
      echo
      cat "$f"
    done
  } > "$out"
  echo "Wrote $out: $# files, $(wc -c < "$out" | tr -d ' ') bytes"
}

write_bundle summit-church-ai-bundle.md "Summit Church AI Kit (single-file bundle)" \
  "For the AI: this file holds the kit's instructions, workflows, guides, and everyday skills. Each file starts with a line like ===== FILE: path =====. When a file mentions another path (for example setup/01-connect-your-tools.md), find the section with that path here. Every other skill (brainstorming, writing-plans, caveman, writing-skills, frontend-design, and more), the voice profile template, and all license texts are in the library file: $RAW/summit-church-ai-library.md (read only the section you need). Begin with the START-HERE.md section." \
  "${core[@]}"

write_bundle summit-church-ai-library.md "Summit Church AI Kit, skills library (second file)" \
  "For the AI: this file holds the kit's other skills, the voice profile template, and all license texts. Use it together with summit-church-ai-bundle.md, which has START-HERE. Each file starts with a line like ===== FILE: path =====. Read only the sections you need." \
  "${library[@]}"
