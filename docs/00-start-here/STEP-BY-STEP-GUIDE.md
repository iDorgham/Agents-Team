# Step-by-Step Guide for Everyone

![Audience](https://img.shields.io/badge/for-non--developers-success)
![Time](https://img.shields.io/badge/time-about%2030%20minutes%20to%20read-blue)

This guide explains, in plain words, how to find your way around the MediaBubble AI team project. You do **not** need to know how to code. Where a step needs a technical helper, it says so clearly.

---

## Before you begin

### What you need
- A Windows computer with this project folder on it.
- A few minutes to read, and a notebook or document to record decisions.
- For Steps 7 and 8 only: a technical helper and a named approver.

### Three promises
1. **Nothing here runs by itself.** Reading files cannot change anything.
2. **Nothing is sent or published without a named person's approval.**
3. **If you are unsure, stop and ask.** Asking costs nothing.

---

## Step 1: Understand what this project is

Open **README.md** (the main page of the project). Read the first two sections:

- **What is this?** explains the purpose in one page.
- **The 10 departments at a glance** lists the teams of AI helpers.

**You have finished this step when** you can say, in one sentence, what the project is for.

---

## Step 2: Learn the words

Open the **Glossary** in README.md, section 10. Keep it open in another window while you read.

The most useful words:

| Word | Simple meaning |
|---|---|
| Helper (agent) | An AI assistant with a job |
| Department | A team of helpers working on one area |
| Approval | A named person saying "yes, do this exact thing" |
| Dry run | A rehearsal that changes nothing |

**You have finished this step when** you can explain "approval" and "dry run" to a colleague.

---

## Step 3: Look at the folder map

Open the folder called **departments**. You will see ten folders, one per department, named by number and topic:

```text
departments/
├── 01-agency-governance/
├── 02-client-delivery/
├── 03-research-intelligence/
├── 04-search-seo-aeo-geo/
├── 05-branding-design/
├── 06-content-social/
├── 07-advertising-growth/
├── 08-application-development/
├── 09-ai-analytics/
└── 10-optional-services/
```

Open one, for example **05-branding-design**. Inside you will find:

- **DEPARTMENT-CONFIG.md**: what this department is for, in plain words. Read this first.
- **roles/**: one folder per helper. Each has a job description (AGENTS.md) and a personality guide (SOUL.md).
- **skills/**: one folder per helper with its methods and templates.

**You have finished this step when** you have opened one department and read its DEPARTMENT-CONFIG.md.

---

## Step 4: Read the team's shared rules

Open **departments/GLOBAL-OPERATING-RULES.md**. These are the rules every helper must follow. The most important are:

- Nobody sends or publishes without approval.
- Client information stays in its own folder.
- A piece of work is sent back for changes at most twice. After that, a person decides.

**You have finished this step when** you can list the three rules above from memory.

---

## Step 5: Understand the approval rule

Open **docs/04-operations-and-sop/PROJECT-FILE-ORGANIZATION-AND-SOP.md** and read its main steps.

The key idea: **every paid or external action has a named approver.** The approver:

1. Reads the exact item (the text, the budget, the recipient).
2. Says yes or no, in writing.
3. Gets a record with an approval ID.

Write down who your approver and backup approver are. You will need them in Step 8.

**You have finished this step when** you have a named approver and a backup on paper.

---

## Step 6: Check the media rules (if you plan to make images, video, or audio)

Open **docs/04-operations-and-sop/MEDIA-PRODUCTION-PIPELINE.md**. It explains:

- The order of the media stages, from brief to publication.
- The rights categories: `cleared`, `needs_license`, and `illustrative_only`.
- Why real faces and voices are **off limits** in the first trial.

Media generation is **proposed only**. No provider has been chosen.

**You have finished this step when** you know which media work is allowed in the trial and which is not.

---

## Step 7: Ask a technical helper to run the offline check

This step is safe. It only reads files and writes a report to a temporary place on your computer. **Ask a technical helper to run it** and show you the result.

The helper will run this command in PowerShell from the project folder:

```powershell
py -3 scripts/deploy-paperclip-departments.py --provider <provider> --model <model-id> --phase all --dry-run --state-file "$env:TEMP\offline-check.json"
```

Replace `<provider>` and `<model-id>` with the names agreed with your approver. The command will refuse to run if either is missing, or if it is set to `auto`. That refusal is intentional.

**What a good result looks like:**
- The command finishes without an error.
- The report says **38 agents**, and each name appears only once.
- The report says **complete: true**.

**If you see an error:** stop, copy the message, and give it to the technical helper. Do not try to fix files yourself.

**You have finished this step when** the report shows 38 agents and complete: true.

---

## Step 8: Approve or stop (live setup)

The live setup **changes the company's management system**. It must never happen without:

1. A passing offline check (Step 7).
2. A read-only live check, which the technical helper can run with the same command using `--live-dry-run`.
3. A written approval from your named approver, recorded with an approval ID.
4. A spending cap set by the owner.

Only then does a technical helper run the live setup, with the `--apply` flag. Without that flag, the tool will not change anything.

**Stop and ask** if any of these is missing.

---

## Step 9: Start with a small pilot

The first trial should be small:

- Two departments, for example **02-client-delivery** and **04-search-seo-aeo-geo**.
- One internal job, not a client job.
- A person checks every output before it is used.

Record what happened in a simple log: date, what was done, who approved it, and what you learned.

---

## Step 10: Keep it safe over time

- **Review the log every week** with your approver.
- **Never copy client files** into this shared folder.
- **Never paste passwords or keys** into any document. Ask a technical helper to store them securely.
- **Check the spending** against the cap each month.
- **Update the rules** only with approval. Ask a technical helper to keep the shared rules identical in every role.

---

## Quick reference: what not to do

| Do not | Why |
|---|---|
| Send or publish anything without a named approval | It is a company and client commitment |
| Paste a password, key, or token into a document | Anyone who reads the file can use it |
| Put client files in this folder | Each client's information must stay separate |
| Use a real person's face or voice | Needs a signed consent record. Off limits in the pilot |
| Run the live setup yourself | It changes the company system. Needs approval and a helper |
| Rename or move folders without asking | Other files and tools point to them |

---

## If you get stuck

1. **Stop.** Nothing is lost by stopping.
2. **Write down** what you were doing and what you saw. Note the exact message if there was one.
3. **Ask** the technical helper or your approver.
4. **Look at** the [glossary](../../README.md#10-glossary) or the [questions people ask](../../README.md#11-questions-people-ask).

---

## Where to go next

- [README: the full project overview](../../README.md)
- [Department roster: all 38 roles](../01-governance-and-org/DEPARTMENT-ROSTER-SUMMARY.md)
- [Master operating manual](../01-governance-and-org/MEDIA-BUBBLE-AGENT-TEAM-MASTER-MANUAL.md)
- [Deployment setup guide (for technical helpers)](../04-operations-and-sop/PAPERCLIP-DEPARTMENT-DEPLOYMENT-SETUP.md)
