# Deliverable handoff

The active template lives in `departments/<department>/skills/<slug>/templates/`. Keep the 11 embedded examples and their documentation copies aligned with those files. A specialist appendix travels with its parent handoff. Package only one role's skill per agent.

## Required header

Use one field per line. The example is synthetic. Replace every placeholder before review.

```yaml
handoff:
  client_project: "fictional-lamp / launch"
  deliverable_id: "concept-01"
  version: "v1"
  owner: "creative-brand-director"
  next_owner: "design-lead"
  status: "draft"
  evidence_source_ref: "fictional brief v2, section 3"
  scope: "Explore still concepts only"
  assumptions: []
  dependencies: ["human choice of concept"]
  due_condition: "before layout review"
  acceptance_criteria: ["three different ideas", "no unsupported claims"]
  approver: "Dorgham"
  approval_required: true
  executor: "none"
```

## Review

1. Match the project, version and scope against the authorized brief. Keep source IDs and dated evidence in the same project. Preserve specialized fields such as source lists, rights, tests and model IDs.
2. Name one accountable owner and one accepting owner. Identify the authorized human approver and any separately authorized human executor. Use `none` for an action with no executor. Older `approval_owner` examples map to `approver`.
3. Record assumptions and dependencies explicitly. Use empty lists only when there are none. Record a due condition and observable acceptance criteria. If essential evidence or authority is missing, mark the item blocked and ask the responsible manager and human owner.
4. A draft or QA pass grants no external permission. Record exact approval separately and repeat review after material changes. Stop after two Guardrail or Independent QA `needs_changes` decisions and escalate to the manager and human owner.

## Local verification

Run `python scripts/validate-department-packages.py` and `python -m unittest tests.test_department_packages`. The validator checks the flat header structure and package references. It does not parse arbitrary YAML, judge evidence or authorize a completed handoff.
