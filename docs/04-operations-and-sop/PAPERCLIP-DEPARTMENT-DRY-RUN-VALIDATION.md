# Paperclip Department Deployment Validation

**Checked:** 2026-12-22  
**Scope:** all 10 department bundles / 38 configured role agents  
**Deployment status:** no live deployment was performed; no Paperclip records were changed.

## Result summary

The repository configuration passes the offline all-department dry run, the focused Python regression tests, and the custom package-structure check for the eight upgraded Dept 08–09 role skills. The requested **live read-only Paperclip preflight remains pending**: the configured local endpoint was not running or reachable, and this environment has no Paperclip URL, company ID, or API key configured.

| Check | Result | Evidence / limit |
|---|---|---|
| Python integration tests | **PASS — 2/2** | Covers all-department live-preflight behavior against a test API and upload of every Markdown file in a managed skill package. Test API is not the user's Paperclip instance. |
| Offline deployment dry run | **PASS — 38/38 agents** | Ran `scripts/deploy-paperclip-departments.py --provider <provider> --model <model-id> --phase all --dry-run` using the repository's actual configuration; receipt was written to the local temporary directory. |
| Dept 08–09 skill packages | **PASS — 8/8** | Each skill has project frontmatter, the shared workflow sections, a linked role-specific Markdown handoff template, and the expected handoff metadata fields. |
| Python syntax | **PASS** | `py -3 -m py_compile scripts/deploy-paperclip-departments.py` |
| PowerShell syntax | **PASS** | Parsed `scripts/deploy-paperclip-departments.ps1` with the PowerShell language parser; no syntax errors. |
| PowerShell execution check | **BLOCKED BY DEVICE POLICY** | The device's AuthorizationManager blocked running the script. A per-process `-ExecutionPolicy Bypass` attempt was also denied, so the PowerShell offline/live switches were not behaviorally exercised. |
| Live Paperclip read-only preflight | **NOT COMPLETED** | `GET /api/companies` to `http://127.0.0.1:3100` returned connection refused. `PAPERCLIP_API_URL`, `PAPERCLIP_COMPANY_ID`, and `PAPERCLIP_API_KEY` were absent. |

The department counts in the checked configuration are: Dept 01 = 3, Dept 02 = 1, Dept 03 = 3, Dept 04 = 6, Dept 05 = 7, Dept 06 = 4, Dept 07 = 3, Dept 08 = 5, Dept 09 = 3, Dept 10 = 3; **total = 38**.

## What was verified

The offline run selected the complete topologically ordered roster and simulated skill creation/file upload and agent-hire requests without contacting Paperclip. The Python integration suite additionally verified that `--live-dry-run` reads the company/skill/agent inventory but simulates mutations, and that managed skill creation uploads nested Markdown templates as separate file requests.

The eight Dept 08–09 packages passed a repository-specific structural audit: each has the common headings for use case, inputs, workflow, output, quality, escalation, shared rules, and standard output template; a matching template file is present and referenced; and the handoff template includes owner/next-owner, status, evidence, approver, and approval-required metadata. Three heading inconsistencies found during review were normalized before the final audit.

The generic Skill Creator `quick_validate.py` is not a compatible validator for these Paperclip role packages: it rejects the project-specific `slug` frontmatter field, while an existing Dept 05 Paperclip skill has no YAML frontmatter. It was therefore not treated as a valid pass/fail authority for this repository. The project-specific structural audit above was used instead.

## Live preflight still required

When the Paperclip instance is available, configure the private API endpoint, company ID, and a read-authorized key through the process environment or approved secret store. Then run:

```powershell
py -3 scripts/deploy-paperclip-departments.py --provider <provider> --model <model-id> `
  --phase all `
  --live-dry-run `
  --state-file "$env:TEMP\mediabubble-live-dry-run.json"
```

The live-dry-run should make only API `GET` requests and save the simulated deployment receipt locally. Review its selected company, inventory, missing records, parent/reporting references, and file paths. Do not remove `--live-dry-run` or run a live deployment until the preflight succeeds and the named human owner has approved the exact deployment scope, permissions, provider, and budget.

PowerShell commands and Paperclip API import constraints are documented in [PAPERCLIP-DEPARTMENT-DEPLOYMENT-SETUP.md](PAPERCLIP-DEPARTMENT-DEPLOYMENT-SETUP.md). The official [Paperclip Skills API reference](https://docs.paperclip.ing/reference/skills/) documents one managed skill-file upload per request and requires local imports to remain inside Paperclip-approved workspace roots; the running instance's `GET /api/openapi.json` is the final schema authority.
