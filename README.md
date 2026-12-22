# MediaBubble AI Team

![Status](https://img.shields.io/badge/status-planning%20stage-orange)
![Departments](https://img.shields.io/badge/departments-10-blue)
![AI roles](https://img.shields.io/badge/AI%20roles-38-blue)
![Live setup](https://img.shields.io/badge/live%20setup-not%20run%20yet-lightgrey)
![Python](https://img.shields.io/badge/python-3.10%2B-3776AB)
![PowerShell](https://img.shields.io/badge/PowerShell-7.2%2B-5391FE)
![Approvals](https://img.shields.io/badge/humans%20approve%20every%20external%20action-yes-success)

> **In one sentence:** this project is the plan, the instructions, and the setup tools for a team of 38 AI helpers, grouped into 10 departments, that support MediaBubble's marketing, design, advertising, search, and app work.

**Important:** this is a **planning and configuration** project. Nothing here is running yet. No AI helper has been switched on, no account has been connected, and no client data is in this folder. Every action that spends money, sends something, or publishes content needs a named person to approve it first.

---

## Contents

1. [What is this?](#1-what-is-this)
2. [Who is it for?](#2-who-is-it-for)
3. [The 10 departments at a glance](#3-the-10-departments-at-a-glance)
4. [How work flows through the team](#4-how-work-flows-through-the-team)
5. [Safety rules](#5-safety-rules)
6. [Folder map](#6-folder-map)
7. [Where to start](#7-where-to-start)
8. [Document index](#8-document-index)
9. [For technical helpers](#9-for-technical-helpers)
10. [Glossary](#10-glossary)
11. [Questions people ask](#11-questions-people-ask)
12. [Project status and known limits](#12-project-status-and-known-limits)

---

## 1. What is this?

MediaBubble wants a team of AI helpers that can draft, plan, check, and organise work across marketing and design. This repository holds everything needed to set that team up safely:

- **The roles.** Each of the 38 AI helpers has a written job description (its *role*), a personality guide, and a set of *skills* (step-by-step methods it follows).
- **The rules.** Shared operating rules that every helper must follow, such as "never send anything without approval" and "keep each client's information separate".
- **The setup tools.** Scripts that could, once approved, register the team in the company's management system. Today they only *check* the setup. They do not switch anything on.
- **The guides.** Plain-language documents explaining how the team works and how to run it.

Think of it as an **organisation chart, a handbook, and a set of safety checks**, all in one folder.

---

## 2. Who is it for?

| You are... | Start with |
|---|---|
| A manager or decision-maker | [Section 3](#3-the-10-departments-at-a-glance) and [Section 5](#5-safety-rules) |
| Someone who will run the team day to day | The [step-by-step guide](docs/00-start-here/STEP-BY-STEP-GUIDE.md) |
| A designer, writer, or marketer who wants to see what each helper does | The `departments/` folder (see [Section 6](#6-folder-map)) |
| A technical helper who sets up the tools | [Section 9](#9-for-technical-helpers) |

---

## 3. The 10 departments at a glance

| # | Department | What it does | Helpers |
|---|---|---|---|
| 01 | Agency governance | Oversees the whole team, checks brand fit, and does final quality review | 3 |
| 02 | Client delivery | Looks after client projects, scope, and deadlines | 1 |
| 03 | Research and intelligence | Studies markets, competitors, and trends | 3 |
| 04 | Search (SEO, AEO, GEO) | Improves how websites rank in search and AI answers | 6 |
| 05 | Branding and design | Brand systems, design, visual direction, motion and video | 7 |
| 06 | Content and social | Scripts, social posts, publishing calendars, community care | 4 |
| 07 | Advertising and growth | Ad planning, creator partnerships (draft only) | 3 |
| 08 | Application development | Product planning, app building, testing, DevOps | 5 |
| 09 | AI analytics | Reporting, measurement, and prompt quality | 3 |
| 10 | Optional services | Website conversion, email and CRM, translation | 3 |

The exact list of roles is in [the 38-agent roster](docs/01-governance-and-org/DEPARTMENT-ROSTER-SUMMARY.md).

---

## 4. How work flows through the team

```text
  Client request
       │
       ▼
  Client delivery ──► Studio orchestrator (plans the work)
       │
       ▼
  Specialist departments draft the work
  (research, design, content, search, ads, app)
       │
       ▼
  Brand check ──► Quality review
       │               │
       │       "needs changes"? ──► back to the specialist
       │       (at most twice, then a person decides)
       ▼
  A named person approves ──► A named person sends or publishes
```

**The key point:** helpers prepare drafts and recommendations. People approve, send, and publish.

---

## 5. Safety rules

These rules apply to every helper and every setup script.

1. **No sending without approval.** No email, message, post, or report goes out on anyone's behalf unless a named person has approved that exact item.
2. **No spending without approval.** Paid generation, ad budgets, and subscriptions need an approval ID and a spending cap.
3. **No publishing without approval.** Content is drafted, reviewed, approved, and only then published by a person.
4. **Client information stays separate.** Each client has its own folder and its own notes. Nothing is mixed.
5. **No secrets in this folder.** Passwords, keys, and tokens never go into documents or scripts.
6. **Likeness and voice are off limits in the pilot.** No real person's face or voice is generated without a signed consent record.
7. **Every paid job must name its provider and model.** The setup tools refuse to run with "auto" or with a blank value, so cost and data handling cannot change silently.

---

## 6. Folder map

The top level is kept short on purpose:

```text
Bots-paperclip/
├── README.md          ← you are here
├── AGENTS.md          ← project rules that AI tools must read first
├── departments/       ← the 10 departments and their 38 roles (the team itself)
├── docs/              ← guides, plans, and reference documents
│   ├── 00-start-here/     ← the step-by-step guide (start here)
│   ├── 01-governance-and-org/
│   ├── 02-skills-and-templates/
│   ├── 03-architecture-and-stack/
│   └── 04-operations-and-sop/
├── scripts/           ← setup tools (they check only; nothing is switched on)
├── tests/             ← automatic checks for the setup tools
├── archive/           ← old snapshots, kept for reference only (do not edit)
└── manus-slides/      ← presentation slides (not part of the team)
```

**Hidden folders** (names starting with a dot, such as `.manus` and `.remember`) hold tool session files. They are never shared, and they are excluded from version control.

Inside `departments/`, each department has the same layout:

```text
departments/05-branding-design/
├── DEPARTMENT-CONFIG.md   ← what this department is for, in plain words
├── department.json        ← the list of its roles (used by the setup tools)
├── roles/                 ← one folder per helper: its job description and personality
└── skills/                ← one folder per helper: its step-by-step methods and templates
```

---

## 7. Where to start

1. **Read this page** to understand the purpose and the safety rules.
2. **Open the [step-by-step guide](docs/00-start-here/STEP-BY-STEP-GUIDE.md)** and follow it in order. It is written for non-developers.
3. **Browse a department.** Open any folder under `departments/`, read its `DEPARTMENT-CONFIG.md`, then open a role folder to see how a helper is expected to work.
4. **Read the operating rules** in [`departments/GLOBAL-OPERATING-RULES.md`](departments/GLOBAL-OPERATING-RULES.md).
5. **Ask a technical helper** to run the checks in [Section 9](#9-for-technical-helpers) before anything goes live.

---

## 8. Document index

### Start here
- [Step-by-step guide for non-developers](docs/00-start-here/STEP-BY-STEP-GUIDE.md)
- [Launcher bridge setup](docs/04-operations-and-sop/LAUNCHER-BRIDGE-SETUP.md)

### Governance and organisation (`docs/01-governance-and-org/`)
- [10-department summary and 38-agent roster](docs/01-governance-and-org/DEPARTMENT-ROSTER-SUMMARY.md)
- [How departments collaborate, with a workflow review](docs/01-governance-and-org/COLLABORATION-PROTOCOLS-REVIEW.md)
- [Target organisation chart](docs/01-governance-and-org/MEDIA-BUBBLE-ORG-CHART.md)
- [Master operating manual](docs/01-governance-and-org/MEDIA-BUBBLE-AGENT-TEAM-MASTER-MANUAL.md)

### Skills and templates (`docs/02-skills-and-templates/`)
- [Skills audit and improvement roadmap](docs/02-skills-and-templates/SKILLS-AUDIT-AND-IMPROVEMENTS.md)
- Branding and design templates: [`docs/02-skills-and-templates/branding-design/`](docs/02-skills-and-templates/branding-design/)
- Content and social templates: [`docs/02-skills-and-templates/content-social/`](docs/02-skills-and-templates/content-social/)

### Architecture and tools (`docs/03-architecture-and-stack/`)
- [How the pieces fit together: Paperclip, Hermes, and the tools](docs/03-architecture-and-stack/HERMES-PAPERCLIP-ARCHITECTURE-AND-STACK.md)
- [Installing Hermes skills, plugins, and MCP servers](docs/03-architecture-and-stack/HERMES-SKILLS-PLUGINS-INSTALL-GUIDE.md)
- [Recommended local toolkit](docs/03-architecture-and-stack/recommended-agent-setup.md)

### Operations and procedures (`docs/04-operations-and-sop/`)
- [Project file organisation, client separation, and the 5-step procedure](docs/04-operations-and-sop/PROJECT-FILE-ORGANIZATION-AND-SOP.md)
- [Media production pipeline (proposed)](docs/04-operations-and-sop/MEDIA-PRODUCTION-PIPELINE.md)
- [Paperclip deployment and setup guide](docs/04-operations-and-sop/PAPERCLIP-DEPARTMENT-DEPLOYMENT-SETUP.md)
- [Dry-run validation report](docs/04-operations-and-sop/PAPERCLIP-DEPARTMENT-DRY-RUN-VALIDATION.md)
- [Project audit and expansion plan, 22 December 2026](docs/04-operations-and-sop/PROJECT-AUDIT-2026-12-22.md) (a dated snapshot with status notes)

### Audits (`docs/05-audits/`)
- [Audits index: all audits from 22 December 2026](docs/05-audits/README.md)
- [Media pipeline audit](docs/05-audits/MEDIA-PIPELINE-AUDIT-2026-12-22.md)
- [GitHub organization and workflow fit audit](docs/05-audits/GITHUB-ORG-WORKFLOW-AUDIT-2026-12-22.md)

---

## 9. For technical helpers

Everything in this section is optional for non-developers. Run these only with a named approver's agreement.

**Requirements:** Python 3.10 or newer, and PowerShell 7.2 or newer on Windows. The scripts use only the standard library.

**Offline check (safe; makes no network calls):**

```powershell
py -3 scripts/deploy-paperclip-departments.py --provider <provider> --model <model-id> --phase all --dry-run --state-file "$env:TEMP\offline-check.json"
```

Expect 38 unique agent slugs and `complete: true` in the receipt. Synthetic provider and model names work for this offline check. It cannot verify availability, pricing or access.

**Read-only check against a live system (reads only; writes are simulated):**

```powershell
py -3 scripts/deploy-paperclip-departments.py --provider <provider> --model <model-id> --phase all --live-dry-run --state-file "$env:TEMP\live-check.json"
```

**Live setup (changes the system; only after approval and a passing check):**

```powershell
py -3 scripts/deploy-paperclip-departments.py --provider <provider> --model <model-id> --phase foundation,search-pilot --apply
```

**Tests:**

```powershell
py -3 -B tests/test_deployment_preflight.py
```

The scripts refuse to run a live change without `--apply` (`-Apply` in PowerShell), and refuse `auto` or a blank provider or model.

For the full setup steps, see the [deployment setup guide](docs/04-operations-and-sop/PAPERCLIP-DEPARTMENT-DEPLOYMENT-SETUP.md).

---

## 10. Glossary

| Term | Plain meaning |
|---|---|
| **Agent / helper** | An AI assistant with a defined job |
| **Role** | The written job description for one helper |
| **Skill** | A step-by-step method a helper follows, with templates |
| **Department** | A group of helpers working on one area |
| **Paperclip** | The management system that would organise the team (org chart, budgets, approvals) |
| **Hermes** | The software that runs each helper's work |
| **Provider** | The company whose AI service does the work (for example, a model maker) |
| **Model** | The specific AI model from that provider |
| **Dry run** | A check that simulates the work without changing anything |
| **Live setup** | The step that actually changes the system. Needs approval |
| **Approval ID** | The record that a named person approved a specific paid or external action |
| **Rights status** | Whether we have permission to use an asset: `cleared`, `needs_license`, or `illustrative_only` |
| **Likeness** | A real person's face or voice. Off limits in the pilot |
| **Receipt** | A file recording what a check or setup did |

---

## 11. Questions people ask

**Is the team working now?**
No. This is the plan and the setup kit. Nothing is connected or running.

**Can the AI send emails or post to social media?**
Not without a named person's approval of that exact item. The rules forbid it during the pilot.

**Where is client information kept?**
Never in this shared folder. Each client has separate, private storage. Client files are excluded from version control.

**Can I change a helper's instructions?**
Yes, but only inside `departments/`. Keep the shared rules identical to `departments/GLOBAL-OPERATING-RULES.md`, and ask a technical helper to check them afterwards.

**What does "pilot" mean?**
A small first trial: two departments, one provider, one internal job, with a person checking every result.

**Why are there hidden folders?**
They hold tool session files. They are never shared.

---

## 12. Project status and known limits

| Area | Status |
|---|---|
| Team roles and rules (38 roles, 10 departments) | Written; checked offline |
| Setup tools | Checked offline; live check not yet run |
| Live setup into the management system | Not run |
| Media generation (images, video, audio) | Proposed only; no provider chosen |
| Rights and consent records | Rules written; no record system yet |
| Spending caps and budgets | Proposed; values to be set by the owner |

Known limits:
- Vendor terms, prices, and rate limits for AI models were not re-checked when this README was written. Check the vendor's current pages before choosing one.
- Some older documents still describe the earlier plan. Their status notes say which parts have changed.

Last updated: December 2026.
