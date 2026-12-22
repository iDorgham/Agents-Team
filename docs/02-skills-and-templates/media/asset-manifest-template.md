# Asset manifest

Planning form for a future authorized output. Leave provider and file results unknown until independently observed. Never invent an asset, checksum, cost or approval.

```yaml
asset_manifest:
  client_project: ""
  job_id: ""
  asset_id: ""
  version: ""
  parent_asset_ref: ""
  shot_or_variant_id: ""
  provider_job_id: ""
  provider: ""
  model_id: ""
  cost_actual_usd: null
  checksum_sha256: ""
  storage_uri: ""
  expires_at: ""
  retention_until: ""
  rights_record_refs: []
  rights_status: "needs_license"
  approval_id: ""
  qa_status: "pending"
  creative_approval_id: ""
  publish_approval_id: ""
```

Use a project-local reference without signed URLs, tokens or personal data. Record each cutdown and export separately. Link its parent, rights records, version, format, dimensions, runtime and captions.

| Criterion | Expected | Observed or untested | Evidence | Reviewer | Decision |
|---|---|---|---|---|---|
| Format, continuity and safe areas | | | | | |
| Claims, rights and disclosures | | | | | |
| Captions and localization | | | | | |

Design Lead checks the export against the packet. Independent QA records its verdict. Block missing evidence or unresolved rights. A job approval covers neither creative acceptance nor publication. Material edits reopen review. Only a named human can release the exact approved version.
