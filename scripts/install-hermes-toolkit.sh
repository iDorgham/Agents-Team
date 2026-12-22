#!/usr/bin/env bash
# MediaBubble Hermes Agent Toolkit Installer (Linux Proxmox VM / WSL2)
#
# Installs ONLY shared utility/capability skills from Hermes's official catalog into ~/.hermes/skills/.
# IMPORTANT: Do NOT copy MediaBubble's 38 role skills into ~/.hermes/skills/ — those belong in
# Paperclip's company-managed Skills library so they can be assigned per agent via `desiredSkills`.

set -euo pipefail

PROFILE="${1:-core}" # core | creative | research | dev | all

echo "=== MediaBubble Hermes Agent Toolkit Installer (profile: ${PROFILE}) ==="

if ! command -v hermes >/dev/null 2>&1; then
  echo "ERROR: 'hermes' CLI not found in PATH. Install Hermes using the official quickstart:"
  echo "  https://hermes-agent.nousresearch.com/docs/getting-started/quickstart"
  exit 1
fi

install_skill() {
  local id="$1"
  echo "--> Installing ${id}"
  # The Hermes CLI exits 0 when a skill is already installed (a no-op) and
  # non-zero only on a real failure, so a re-run passes through existing skills.
  if ! hermes skills install "${id}"; then
    echo "ERROR: install failed for ${id}. Stopping. Fix it and re-run." >&2
    exit 1
  fi
}

# 1. Core shared utilities (governance, reporting, MCP, secrets)
install_core() {
  install_skill "official/communication/one-three-one-rule"
  install_skill "official/productivity/google-workspace"
  install_skill "official/productivity/live-dashboard"
  install_skill "official/finance/pptx-author"
  install_skill "official/finance/excel-author"
  install_skill "official/mcp/mcporter"
  install_skill "official/security/1password"
}

# 2. Research, SEO, AEO/GEO & Social Intelligence
install_research() {
  install_skill "official/research/parallel-cli"
  install_skill "official/research/domain-intel"
  install_skill "official/research/blogwatcher"
  install_skill "official/research/rss-feeds"
  install_skill "official/research/llm-wiki"
  install_skill "official/research/qmd"
  install_skill "official/social-media/reddit-reading"
}

# 3. Branding, Design, Video & Social Creative
install_creative() {
  install_skill "official/creative/design-md"
  install_skill "official/creative/social-media-content-calendar"
  install_skill "official/creative/creative-ideation"
  install_skill "official/creative/hyperframes"
  install_skill "official/creative/brag"
  install_skill "official/creative/impeccable"
  install_skill "official/creative/auteur"
  install_skill "official/creative/sketch"
  install_skill "official/creative/excalidraw"
  install_skill "official/creative/baoyu-article-illustrator"
  install_skill "official/creative/comfyui"
}

# 4. Application Development, Multi-Agent & QA
install_dev() {
  install_skill "official/autonomous-ai-agents/opencode"
  install_skill "official/autonomous-ai-agents/antigravity-cli"
  install_skill "official/autonomous-ai-agents/dynamic-workflow"
  install_skill "official/software-development/hermes-agent-skill-authoring"
  install_skill "official/software-development/subagent-driven-development"
  install_skill "official/dogfood/adversarial-ux-test"
  install_skill "official/web-development/scrollcraft"
  install_skill "official/web-development/publish-site"
  install_skill "official/devops/watchers"
}

case "${PROFILE}" in
  core)     install_core ;;
  research) install_core; install_research ;;
  creative) install_core; install_creative ;;
  dev)      install_core; install_dev ;;
  all)      install_core; install_research; install_creative; install_dev ;;
  *)
    echo "Unknown profile: ${PROFILE}. Use: core | research | creative | dev | all"
    exit 1
    ;;
esac

echo ""
echo "=== Recommended Governance Hardening (~/.hermes/config.yaml) ==="
cat <<'EOF'
# Add or verify these keys in ~/.hermes/config.yaml so Paperclip agents
# cannot silently mutate shared skills or leak client data into global memory:
skills:
  write_approval: true
  guard_agent_created: true
  index_desc_limit: 160

memory:
  write_approval: true
EOF

echo ""
echo "Running security audit on installed hub skills..."
# The audit prints findings but exits 0 even when it reports them, so review
# its output yourself. set -e still stops the script if the command itself fails.
hermes skills audit
echo "Review the audit output above before using these skills."
echo "Done."
