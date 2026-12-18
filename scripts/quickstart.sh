#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="271"
SKILL_SLUG="pmg-notification-fatigue-governance"
REPO_URL="https://github.com/vbc-official/pmg-notification-fatigue-governance.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Current Notification Inventory" "List of existing triggers across Email, Mobile Push, In-App, and Slack/Webhook channels."
  printf '  - %s: %s\n' "Engagement & Opt-Out Metrics" "Open/click rates, mute/unsubscribe rates, and OS-level push permission revoke rates."
  printf '  - %s: %s\n' "Product Workflows & Personas" "Key user roles (admin vs. daily collaborator) and their tolerance for interruptions."
  printf '  - %s: %s\n' "Technical Capabilities" "Availability of digest queuing, timezone/quiet-hours data, and preference storage."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Audited notification inventory with CTR, volume, and prune/downgrade decisions."
  printf '%s\n' "2. [ ] 4-tier Urgency-to-Channel routing matrix (P0-P3)."
  printf '%s\n' "3. [ ] Batching, debounce, daily cap, and quiet-hours specification."
  printf '%s\n' "4. [ ] Topic-based preference center design and PRD governance checklist."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
