# Brand Systems Registry & `DESIGN.md` Token Spec — [Client]

```yaml
handoff:
  client_project: "[Client — Project Name]"
  deliverable_id: "BRS-SYS-001"
  version: "v1.0"
  owner: "brand-systems"
  next_owner: "brand-manager"
  status: "proposed" # draft | proposed | in_review | needs_changes | approved | blocked
  approver: "Dorgham"
  approval_required: true
  evidence_source_ref: ""
  scope: ""
  assumptions: []
  dependencies: []
  due_condition: ""
  acceptance_criteria: []
  executor: ""
```

## 1. Design Tokens (`DESIGN.md` Compatible)
### Color Palette
| Token Name | Hex / Value | Role / Usage | Contrast Check (vs. Surface) | Status (`approved` / `proposed` / `unknown`) |
|---|---|---|---|---|
| `--color-brand-primary` | `#000000` | Primary CTA, key accents | [e.g., 7.2:1 AAA] | |
| `--color-brand-secondary` | `#000000` | Secondary highlights | | |
| `--color-surface-base` | `#FFFFFF` | Page background | — | |
| `--color-text-primary` | `#111111` | Body copy | | |
| `--color-semantic-error` | `#DC2626` | Error states | | |

### Typography & Spacing
| Token | Font Family / Scale | Weight / Line-Height | Usage | Status |
|---|---|---|---|---|
| `--font-display` | [Family + fallback] | [e.g., 700 / 1.15] | Headings / Hero | |
| `--font-body` | [Family + fallback] | [e.g., 400 / 1.55] | Body / UI copy | |
| `--space-unit` | [e.g., 4px / 8px grid] | — | Layout rhythm | |
| `--radius-card` | [e.g., 8px] | — | Cards / containers | |

## 2. Source Asset & Naming Taxonomy Register
**Naming Convention:** `<client>-<category>-<variant>-<ratio>-v<major.minor>.<ext>`

| Asset ID | Type (Logo/Font/Template/Photo) | Version | Status | Provenance / Source Path | Rights / License Expiry |
|---|---|---|---|---|---|
| `AST-001` | | `v1.0` | `approved` | | |
| `AST-002` | | `v1.0` | `conflict` | | |

## 3. Detected Exceptions & Non-Destructive Change Proposal
- **Conflicts / Duplicates / Missing Values:** [Never silently overwrite—list exact conflicting files]
- **Proposed Update & Impact:** [What changes if approved]
- **Rollback Note:** [Exact prior version ID to restore]
