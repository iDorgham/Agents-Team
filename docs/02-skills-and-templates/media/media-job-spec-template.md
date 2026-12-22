# Media job specification

Offline draft only. Complete one record per proposed job. No fields here initiate or authorize generation.

```yaml
media_job_spec:
  client_project: ""
  job_id: ""
  version: ""
  brief_ref: ""
  prompt_packet_ref: ""
  shot_list_ref: ""
  modality: ""
  output_spec: ""
  provider: ""
  model_id: ""
  estimate_usd: null
  cap_usd: null
  monthly_remaining_usd: null
  estimate_source_date: ""
  approver: ""
  approval_id: ""
  approval_scope: ""
  idempotency_key: ""
  source_refs: []
  likeness_present: false
  status: "blocked"
```

Each source_refs entry carries source_id, rights_status and a rights record reference. Confirm every input is cleared for the intended use and within term. Block unknown rights, likeness, voice and avatars. Record no sources only when confirmed.

For future human review, require an explicit provider and model, a dated estimate within both caps and a matching approval for the exact version, destination and amount. Unknown costs remain blocked. Never treat an empty estimate as zero. Any external generation needs separate approval even if free.

Preserve the job ID and idempotency key for an identical retry. Confirm prior status before considering one. Changed inputs require a new version and renewed review. Return blocked jobs to Design Lead and the human owner.
