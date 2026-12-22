# Project File Organization, Client Isolation & 5-Step Operational SOP

This document defines the canonical directory structure for `D:\Work\AI\Projects\Bots-paperclip`, archive boundaries, per-client workspace isolation, and MediaBubble's 5-step operational workflow.

---

## 1. Clean Workspace Structure

The repository root is intentionally minimal (6 top-level entries including `.gitignore`). All documentation is grouped by category under `docs/`, active Paperclip configurations stay in `departments/`, automation scripts live in `scripts/`, and historical ZIP snapshots and legacy upstream packs are preserved under `archive/`.

```text
D:\Work\AI\Projects\Bots-paperclip\
├── README.md                                  # Master navigation hub & quickstart
├── .gitignore                                 # Excludes client data, secrets, state & ZIPs
│
├── departments\           # Canonical 10-department Paperclip source of truth
│   ├── INDEX.json
│   ├── README.md
│   ├── GLOBAL-OPERATING-RULES.md
│   ├── EXPANSION-CAPABILITIES.md
│   └── 01-agency-governance\ ... 10-optional-services\
│
├── docs\                                      # Categorized project documentation
│   ├── 01-governance-and-org\
│   │   ├── DEPARTMENT-ROSTER-SUMMARY.md
│   │   ├── COLLABORATION-PROTOCOLS-REVIEW.md
│   │   ├── MEDIA-BUBBLE-ORG-CHART.md
│   │   └── MEDIA-BUBBLE-AGENT-TEAM-MASTER-MANUAL.md
│   ├── 02-skills-and-templates\
│   │   ├── SKILLS-AUDIT-AND-IMPROVEMENTS.md
│   │   ├── branding-design\                   # 7 upgraded Dept 05 Markdown templates
│   │   └── content-social\                    # 4 upgraded Dept 06 Markdown templates
│   ├── 03-architecture-and-stack\
│   │   ├── HERMES-PAPERCLIP-ARCHITECTURE-AND-STACK.md
│   │   ├── HERMES-SKILLS-PLUGINS-INSTALL-GUIDE.md
│   │   └── recommended-agent-setup.md
│   └── 04-operations-and-sop\
│       └── PROJECT-FILE-ORGANIZATION-AND-SOP.md
│
├── scripts\                                   # Deployment & setup automation
│   ├── deploy-paperclip-departments.py        # Cross-platform Paperclip initializer (Linux/Win)
│   ├── deploy-paperclip-departments.ps1       # Native Windows PowerShell initializer
│   └── install-hermes-toolkit.sh              # Hermes official skills & hardening installer
│
└── archive\                                   # Preserved historical snapshots (read-only)
    ├── zips\                                  # Original 3 .zip backup archives
    └── legacy-agent-packs\agents\             # Original hermes-roster & seo-aeo-geo packs
```

---

## 2. Single Source of Truth Rules

- Edit active role prompts and skills **only** inside `departments/`.
- Keep `archive/` read-only as a historical baseline and rollback reference.
- Never store client files, exports, API keys, or tokens anywhere inside this repository (enforced via `.gitignore`).

---

## 3. Per-Client Workspace Isolation Layout

Keep client work completely outside this agency config repository (e.g., `/srv/mediabubble/clients/<client-slug>/` on the Proxmox Linux VM, or `D:\Work\AI\Clients\<client-slug>\` locally):

```text
clients/<client-slug>/
├── 00-intake/          # Approved client brief, scope, access permissions, exclusions
├── 01-evidence/        # Versioned Research & Search evidence packets + approved claims
├── 02-brand-design/    # Approved brand guide, DESIGN.md tokens, art direction specs
├── 03-content-social/  # Calendars, scripts, draft post packets, community triage logs
├── 04-advertising/     # Paid campaign matrices, pacing sheets, creator shortlists
├── 05-engineering/     # Separate Git clone / T3 Code worktree (never shared with Paperclip runs)
├── 06-qa-approvals/    # Guardrail reports, Independent QA logs, Dorgham exact approval records
└── 07-deliverables/    # Final client-ready reports, decks, and handoff packets
```

---

## 4. Standard 5-Step Operational SOP (MediaBubble Workflow)

Every new department activation, skill upgrade, or client campaign follows MediaBubble's 5-step workflow:

1. **Improvements:** Audit role contracts, reconcile reporting/handoff rules, and upgrade Tier-3 `SKILL.md` files with structured Markdown templates before deploying.
2. **Settings:** Configure the Paperclip company, per-client isolated project folder, named human approval owner (Dorgham), monthly agent/department spend caps, least-privilege Hermes `toolsets`, and `~/.hermes/config.yaml` (`write_approval: true`). Keep heartbeats and auto-publishing OFF.
3. **Backend:** Provision Paperclip + Hermes on the dedicated Proxmox Linux VM (private via Tailscale). Run `bash scripts/install-hermes-toolkit.sh core` for shared Hermes utilities, then run `python3 scripts/deploy-paperclip-departments.py --provider <provider> --model <model-id> --phase foundation,search-pilot --dry-run` followed by live deployment. Keep T3 Code in its own Git worktree.
4. **Marketing:** Launch Wave 1 (Foundation: Governance + Client Delivery) and Wave 2 (Search Pilot), then activate Wave 3 (Research, Brand/Design, Content/Social) for one real draft-only campaign. Gate Wave 5 (Advertising & Growth) until client permissions, spend caps, and a human media buyer are recorded.
5. **Delivery:** Execute `archive/legacy-agent-packs/agents/hermes-roster/SMOKE-TESTS.md` (role tests + 4 shared negative security tests), enforce the 2-Loop QA Cap, require Independent QA + Dorgham's exact approval before any external action, and have `ai-workflows-prompt-ops` log token cost and quality metrics after each cycle.

## Changes and support after delivery

Client Delivery records the request and approved baseline in the client project. The functional manager assesses scope, delivery and cost impact. A named human records the decision in Launcher. Apply a new baseline only after approval and handoff acceptance.

Record support issues against the delivered version. Assign an owner, due condition and resolution evidence. Route new scope through change review and escalate urgent or sensitive issues to the human owner. Keep review evidence and draft communication in the same client project. Use the [change request](../../departments/02-client-delivery/skills/client-delivery-manager/templates/change-request-template.md) and [support follow-up](../../departments/02-client-delivery/skills/client-delivery-manager/templates/support-follow-up-template.md) forms.
