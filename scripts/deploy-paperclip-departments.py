#!/usr/bin/env python3
"""
MediaBubble Paperclip Department Initializer (Cross-Platform: Linux VM / WSL2 / Windows)

Reads departments/INDEX.json and each department's department.json,
imports or creates Paperclip company-managed skills, and creates agents in topological
reporting order (managers before specialists) using Paperclip's built-in `hermes_local`
adapter with pilot safety defaults.

Zero external dependencies (Python 3.10+ stdlib only).

Examples:
  # Dry run foundation + Search pilot (recommended first launch)
  python scripts/deploy-paperclip-departments.py --provider <provider> --model <model-id> \
    --api-url http://127.0.0.1:3100 \
    --phase foundation,search-pilot \
    --dry-run

  # Live deploy specific departments (requires --apply; dry runs never do)
  python scripts/deploy-paperclip-departments.py --provider <provider> --model <model-id> \
    --api-url http://127.0.0.1:3100 \
    --api-key "$PAPERCLIP_API_KEY" \
    --company-id "<company-uuid>" \
    --departments 01-agency-governance,02-client-delivery,04-search-seo-aeo-geo \
    --apply

Receipts default to scripts/receipts/<mode>-<timestamp>.json unless --state-file is given.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

# Least-privilege Hermes toolsets by role category (pilot safe defaults)
ROLE_TOOLSETS: dict[str, str] = {
    "studio-orchestrator": "file",
    "brand-compliance-guardrail": "file",
    "independent-qa-reviewer": "file",
    "client-delivery-manager": "file",
    "research-intelligence-manager": "file,web",
    "market-competitor-research": "file,web",
    "social-listening-trend": "file,web",
    "search-growth-manager": "file,web",
    "organic-search-analyst": "file,web",
    "technical-search-specialist": "file,web",
    "ai-visibility-analyst": "file,web",
    "search-content-strategist": "file,web",
    "client-reporting-delivery-coordinator": "file",
    "creative-brand-director": "file",
    "brand-manager": "file",
    "brand-systems": "file",
    "design-lead": "file",
    "visual-art-direction": "file",
    "product-ux-ui-design": "file",
    "motion-video-design": "file",
    "content-social-manager": "file,web",
    "content-script-studio": "file",
    "social-publishing-calendar": "file",
    "community-care": "file",
    "advertising-growth-manager": "file,web",
    "paid-media-ad-ops": "file",
    "creator-partnerships": "file,web",
    "product-engineering-lead": "file,terminal",
    "product-business-analyst": "file",
    "application-developer": "file,terminal",
    "application-qa-test": "file,terminal",
    "devops-ai-integration": "file,terminal",
    "ai-analytics-manager": "file",
    "ai-workflows-prompt-ops": "file",
    "attribution-bi-analyst": "file",
    "cro-web-ops": "file,web",
    "lifecycle-crm": "file",
    "localization": "file",
}

# Paperclip accepts only its own role values. Anything not listed is "general".
# Executive roles (ceo, cto, cmo, cfo) are left unused: they carry extra permissions.
PAPERCLIP_ROLE_BY_SLUG: dict[str, str] = {
    "product-engineering-lead": "engineer",
    "application-developer": "engineer",
    "independent-qa-reviewer": "qa",
    "application-qa-test": "qa",
    "devops-ai-integration": "devops",
    "client-delivery-manager": "pm",
    "product-business-analyst": "pm",
    "creative-brand-director": "designer",
    "brand-manager": "designer",
    "brand-systems": "designer",
    "design-lead": "designer",
    "visual-art-direction": "designer",
    "product-ux-ui-design": "designer",
    "motion-video-design": "designer",
    "research-intelligence-manager": "researcher",
    "market-competitor-research": "researcher",
    "social-listening-trend": "researcher",
}

# Icon names from Paperclip's own list.
ROLE_ICONS: dict[str, str] = {
    "manager": "target",
    "cross-team control": "shield",
    "independent reviewer": "eye",
    "specialist": "bot",
}


class PaperclipClient:
    def __init__(self, api_url: str, api_key: str | None = None, dry_run: bool = False) -> None:
        self.api_url = api_url.rstrip("/")
        self.api_key = api_key
        self.dry_run = dry_run

    def request(self, method: str, path: str, payload: dict[str, Any] | None = None) -> Any:
        url = f"{self.api_url}{path}"
        headers = {"Accept": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        data = None
        if payload is not None:
            headers["Content-Type"] = "application/json"
            data = json.dumps(payload).encode("utf-8")

        if self.dry_run and method.upper() != "GET":
            print(f"  [DRY-RUN] {method.upper()} {path}")
            return {"dryRun": True, "id": f"dryrun-{abs(hash(path + json.dumps(payload or {}, sort_keys=True))) % 100000}"}

        req = urllib.request.Request(url, data=data, headers=headers, method=method.upper())
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = resp.read().decode("utf-8").strip()
                return json.loads(raw) if raw else {}
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"HTTP {exc.code} on {method} {path}: {body}") from exc
        except urllib.error.URLError as exc:
            raise RuntimeError(f"Connection error on {method} {path}: {exc.reason}") from exc


def normalize_phase_tag(activation: str) -> str:
    low = activation.lower()
    if "foundation" in low:
        return "foundation"
    if "search-pilot" in low:
        return "search-pilot"
    if "phase-2" in low:
        return "phase-2"
    if "scoped" in low:
        return "scoped"
    if "gated-future" in low:
        return "gated-future"
    if "shared support" in low:
        return "shared-support"
    if "on-demand" in low:
        return "on-demand"
    return "other"


def resolve_manager_slug(reports_to: str, name_to_slug: dict[str, str]) -> str | None:
    """Resolve human-readable reportsTo string to a parent agent slug (None if human owner)."""
    if not reports_to or "dorgham" in reports_to.lower() or "human owner" in reports_to.lower():
        return None
    # Exact match first
    if reports_to in name_to_slug:
        return name_to_slug[reports_to]
    # Prefix / substring match for qualified strings like
    # "Studio Orchestrator (functional reporting); Client Delivery Manager coordinates..."
    # or "Search Growth Manager during Search pilot; transition to Client Delivery Manager..."
    first_clause = reports_to.split(";")[0].split("(")[0].strip()
    if first_clause in name_to_slug:
        return name_to_slug[first_clause]
    for name, slug in sorted(name_to_slug.items(), key=lambda kv: -len(kv[0])):
        if name.lower() in first_clause.lower():
            return slug
    return None


def topological_sort_agents(agents: list[dict[str, Any]], name_to_slug: dict[str, str]) -> list[dict[str, Any]]:
    """Order agents so managers are always created before their direct reports."""
    by_slug = {a["slug"]: a for a in agents}
    visited: set[str] = set()
    ordered: list[dict[str, Any]] = []

    def visit(slug: str, stack: set[str]) -> None:
        if slug in visited:
            return
        if slug in stack:
            raise RuntimeError(f"Cycle detected in reporting hierarchy at '{slug}'")
        stack.add(slug)
        agent = by_slug[slug]
        parent_slug = resolve_manager_slug(agent.get("reportsTo", ""), name_to_slug)
        if parent_slug and parent_slug in by_slug:
            visit(parent_slug, stack)
        stack.remove(slug)
        visited.add(slug)
        ordered.append(agent)

    for a in agents:
        visit(a["slug"], set())
    return ordered


def load_department_packages(config_root: Path) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    index_path = config_root / "INDEX.json"
    if not index_path.exists():
        raise FileNotFoundError(f"INDEX.json not found at {index_path}")
    index_data = json.loads(index_path.read_text(encoding="utf-8"))
    all_agents: list[dict[str, Any]] = []

    for dept_entry in index_data["departments"]:
        dept_json_path = config_root / dept_entry["manifestFile"]
        dept_data = json.loads(dept_json_path.read_text(encoding="utf-8"))
        dept_dir = dept_json_path.parent
        for agent in dept_data["agents"]:
            enriched = dict(agent)
            enriched["departmentId"] = dept_data["departmentId"]
            enriched["departmentName"] = dept_data["departmentName"]
            enriched["departmentMission"] = dept_data["mission"]
            enriched["phaseTag"] = normalize_phase_tag(agent.get("activation", ""))
            enriched["entryAbsPath"] = dept_dir / agent["entryFile"]
            enriched["supportingAbsPath"] = dept_dir / agent["supportingFile"]
            enriched["skillAbsPath"] = dept_dir / agent["skillFile"]
            all_agents.append(enriched)

    return index_data, all_agents


def read_skill_package(skill_file: Path) -> dict[str, str]:
    """Read a role skill's Markdown files using safe, stable relative API paths."""
    package_root = skill_file.parent
    if package_root.is_symlink():
        raise RuntimeError(f"Skill package root must not be a symlink: {package_root}")
    package_files: dict[str, str] = {}
    for path in sorted(package_root.rglob("*")):
        if path.is_symlink():
            raise RuntimeError(f"Skill packages cannot contain symlinks: {path}")
        if not path.is_file():
            continue
        relative_path = path.relative_to(package_root).as_posix()
        if path.suffix.lower() != ".md":
            raise RuntimeError(f"Only Markdown package files are supported: {path}")
        package_files[relative_path] = path.read_text(encoding="utf-8")
    if "SKILL.md" not in package_files:
        raise FileNotFoundError(f"SKILL.md not found in role package: {package_root}")
    return package_files


def skill_file_idempotency_key(slug: str, relative_path: str, content: str) -> str:
    digest = hashlib.sha256(f"{relative_path}\0{content}".encode("utf-8")).hexdigest()[:20]
    return f"mediabubble-skill-{slug}-{digest}"


def ensure_company_skill(
    client: PaperclipClient,
    company_id: str,
    agent: dict[str, Any],
    existing_skills_by_slug: dict[str, dict[str, Any]],
    skill_mode: str,
    update_existing: bool,
) -> str:
    """Import or create the role's Paperclip company skill and return its canonical key or slug."""
    slug = agent["skillSlug"]
    skill_file: Path = agent["skillAbsPath"]
    package_files = read_skill_package(skill_file)

    if slug in existing_skills_by_slug:
        existing = existing_skills_by_slug[slug]
        skill_key = existing.get("key") or slug
        if update_existing and skill_mode == "managed-api":
            skill_id = existing.get("id") or slug
            print(f"  [SKILL UPDATE] {slug} ({skill_key}) — {len(package_files)} Markdown files")
            for relative_path, content in package_files.items():
                client.request(
                    "PATCH",
                    f"/api/companies/{company_id}/skills/{skill_id}/files",
                    {
                        "path": relative_path,
                        "content": content,
                        "encoding": "utf8",
                        "idempotencyKey": skill_file_idempotency_key(slug, relative_path, content),
                    },
                )
        else:
            print(f"  [SKILL EXISTS] {slug} -> {skill_key}")
        return skill_key

    if skill_mode == "import-local":
        print(f"  [SKILL IMPORT] {slug} from {skill_file.parent}")
        res = client.request(
            "POST",
            f"/api/companies/{company_id}/skills/import",
            {"source": str(skill_file.parent.resolve())},
        )
        imported = res.get("imported") or []
        if imported and isinstance(imported, list):
            key = imported[0].get("key") or slug
            existing_skills_by_slug[slug] = imported[0]
            return key
        return slug

    # Default: managed-api (works even when config folder is outside Paperclip's workspace root)
    print(f"  [SKILL CREATE] {slug} (Paperclip-managed)")
    created = client.request(
        "POST",
        f"/api/companies/{company_id}/skills",
        {
            "name": agent["name"],
            "slug": slug,
            "description": f"MediaBubble role skill for {agent['name']} ({agent['departmentName']})",
        },
    )
    skill_id = created.get("id") or slug
    for relative_path, content in package_files.items():
        client.request(
            "PATCH",
            f"/api/companies/{company_id}/skills/{skill_id}/files",
            {
                "path": relative_path,
                "content": content,
                "encoding": "utf8",
                "idempotencyKey": skill_file_idempotency_key(slug, relative_path, content),
            },
        )
    skill_key = created.get("key") or f"company/{company_id}/{slug}"
    existing_skills_by_slug[slug] = {"id": skill_id, "key": skill_key, "slug": slug}
    return skill_key


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Initialize MediaBubble department configurations into a live Paperclip instance."
    )
    parser.add_argument(
        "--config-root",
        default="departments",
        help="Path to departments directory (default: departments)",
    )
    parser.add_argument(
        "--api-url",
        default=os.environ.get("PAPERCLIP_API_URL", "http://127.0.0.1:3100"),
        help="Paperclip API base URL (default: $PAPERCLIP_API_URL or http://127.0.0.1:3100)",
    )
    parser.add_argument(
        "--api-key",
        default=os.environ.get("PAPERCLIP_API_KEY"),
        help="Paperclip Bearer API key (default: $PAPERCLIP_API_KEY)",
    )
    parser.add_argument(
        "--company-id",
        default=os.environ.get("PAPERCLIP_COMPANY_ID"),
        help="Target Paperclip company UUID (auto-detected if only one company exists)",
    )
    parser.add_argument(
        "--phase",
        default="foundation,search-pilot",
        help=(
            "Comma-separated activation phases to deploy: "
            "foundation, search-pilot, phase-2, scoped, gated-future, shared-support, on-demand, or all "
            "(default: foundation,search-pilot)"
        ),
    )
    parser.add_argument(
        "--departments",
        default="",
        help="Optional comma-separated department IDs (overrides --phase when provided)",
    )
    parser.add_argument(
        "--skill-mode",
        choices=["managed-api", "import-local"],
        default="managed-api",
        help="How to install role skills: managed-api (POST+PATCH) or import-local (POST /skills/import)",
    )
    parser.add_argument(
        "--agent-endpoint",
        choices=["agent-hires", "agents"],
        default="agent-hires",
        help="Paperclip creation route: agent-hires (governance-aware, default) or agents",
    )
    parser.add_argument(
        "--model",
        default="",
        help="Required Hermes model ID, pinned in every agent's adapter config (no default)",
    )
    parser.add_argument(
        "--provider",
        default="",
        help="Required Hermes provider name, pinned in every agent's adapter config (no default; 'auto' is not accepted)",
    )
    parser.add_argument(
        "--timeout-sec",
        type=int,
        default=1800,
        help="Hermes adapter timeoutSec (default: 1800)",
    )
    parser.add_argument(
        "--update-existing-skills",
        action="store_true",
        help="Patch SKILL.md content if the skill already exists (managed-api mode only)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate files, ordering, and payloads without making mutating API calls",
    )
    parser.add_argument(
        "--live-dry-run",
        action="store_true",
        help="Read Paperclip company/skill/agent inventories, then simulate all writes without mutating the API",
    )
    parser.add_argument(
        "--state-file",
        default=None,
        help=(
            "Receipt JSON path. Default: scripts/receipts/<mode>-<timestamp>.json, so a dry run "
            "never overwrites a live receipt."
        ),
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Required for a live deployment that creates or changes Paperclip records.",
    )
    args = parser.parse_args()
    if args.live_dry_run:
        args.dry_run = True

    # Provider and model must be pinned explicitly, so cost, quality and data
    # handling cannot change silently. 'auto' is refused on purpose.
    args.provider = args.provider.strip()
    args.model = args.model.strip()
    if not args.provider or args.provider.lower() == "auto":
        parser.error("--provider is required and must name a provider (for example: --provider <name>). 'auto' is not accepted.")
    if not args.model or args.model.lower() == "auto":
        parser.error("--model is required and must name a model ID. 'auto' is not accepted.")

    # A live deployment must be requested explicitly. Dry runs never need --apply.
    if not args.dry_run and not args.apply:
        print(
            "Refusing a live deployment without --apply. Run a dry run or --live-dry-run first, "
            "then repeat the command with --apply.",
            file=sys.stderr,
        )
        return 2

    if args.state_file is None:
        from datetime import datetime

        mode = "live-dry-run" if args.live_dry_run else ("dry-run" if args.dry_run else "live")
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        args.state_file = str(Path("scripts") / "receipts" / f"{mode}-{stamp}.json")

    config_root = Path(args.config_root).resolve()
    _, all_agents = load_department_packages(config_root)
    name_to_slug = {a["name"]: a["slug"] for a in all_agents}

    # Filter agents by --departments or --phase
    if args.departments.strip():
        wanted_depts = {d.strip() for d in args.departments.split(",") if d.strip()}
        selected = [a for a in all_agents if a["departmentId"] in wanted_depts]
    else:
        wanted_phases = {p.strip().lower() for p in args.phase.split(",") if p.strip()}
        if "all" in wanted_phases:
            selected = list(all_agents)
        else:
            selected = [a for a in all_agents if a["phaseTag"] in wanted_phases]

    if not selected:
        print("No agents matched the selected --phase / --departments filter.", file=sys.stderr)
        return 1

    # Ensure any manager required by a selected specialist is included or warned
    selected_slugs = {a["slug"] for a in selected}
    for a in list(selected):
        parent = resolve_manager_slug(a.get("reportsTo", ""), name_to_slug)
        if parent and parent not in selected_slugs:
            print(
                f"[WARN] Agent '{a['slug']}' reports to '{parent}', which is not in the current filter. "
                "Ensure that manager already exists in Paperclip."
            )

    ordered = topological_sort_agents(selected, name_to_slug)

    print(f"=== MediaBubble Paperclip Deployment ===")
    print(f"Config root : {config_root}")
    print(f"API URL     : {args.api_url}")
    mode = "LIVE DRY-RUN" if args.live_dry_run else ("DRY-RUN" if args.dry_run else "LIVE")
    print(f"Mode        : {mode} | Skills: {args.skill_mode} | Endpoint: {args.agent_endpoint}")
    print(f"Agents      : {len(ordered)} selected (topologically ordered)\n")

    # Verify all referenced files exist before touching the API
    missing_files = []
    for a in ordered:
        for key in ("entryAbsPath", "supportingAbsPath", "skillAbsPath"):
            if not a[key].exists():
                missing_files.append(str(a[key]))
    if missing_files:
        print("ERROR: Missing required role/skill files:", file=sys.stderr)
        for mf in missing_files:
            print(f"  - {mf}", file=sys.stderr)
        return 1

    client = PaperclipClient(args.api_url, args.api_key, dry_run=args.dry_run)

    # Resolve and verify the target company. A live dry run performs GET-only preflight reads.
    company_id = args.company_id
    if args.live_dry_run or (not args.dry_run and not company_id):
        companies = client.request("GET", "/api/companies")
        if isinstance(companies, dict):
            companies = companies.get("companies") or companies.get("items") or []
        if company_id:
            matches = [company for company in companies if company.get("id") == company_id]
            if not matches:
                print(f"ERROR: Company '{company_id}' was not returned by Paperclip.", file=sys.stderr)
                return 1
        elif len(companies) == 1:
            company_id = companies[0]["id"]
            print(f"Auto-detected company: {companies[0].get('name')} ({company_id})")
        else:
            print(
                f"ERROR: Found {len(companies)} companies. Pass --company-id explicitly.",
                file=sys.stderr,
            )
            return 1
    elif not company_id:
        company_id = "<company-id-placeholder>"

    # Fetch existing skills and agents for idempotency
    existing_skills_by_slug: dict[str, dict[str, Any]] = {}
    existing_agents_by_slug: dict[str, dict[str, Any]] = {}
    if not args.dry_run or args.live_dry_run:
        skills_resp = client.request("GET", f"/api/companies/{company_id}/skills")
        skills_list = skills_resp if isinstance(skills_resp, list) else skills_resp.get("skills", [])
        for s in skills_list:
            if s.get("slug"):
                existing_skills_by_slug[s["slug"]] = s

        agents_resp = client.request("GET", f"/api/companies/{company_id}/agents")
        agents_list = agents_resp if isinstance(agents_resp, list) else agents_resp.get("agents", [])
        for ag in agents_list:
            # Index every stable identifier. The slug is stored in metadata on create.
            # `role` is not usable: many agents share the same Paperclip role.
            for key in {
                (ag.get("metadata") or {}).get("mediabubbleSlug"),
                ag.get("urlKey"),
                ag.get("slug"),
                ag.get("name", "").lower().replace(" ", "-"),
            }:
                if key:
                    existing_agents_by_slug.setdefault(key, ag)

    created_ids_by_slug: dict[str, str] = {
        slug: ag["id"] for slug, ag in existing_agents_by_slug.items() if ag.get("id")
    }
    receipt: dict[str, Any] = {
        "companyId": company_id,
        "apiUrl": args.api_url,
        "dryRun": args.dry_run,
        "livePreflight": args.live_dry_run,
        "skillMode": args.skill_mode,
        "complete": False,
        "agents": [],
    }

    def write_receipt() -> None:
        # Written after every step so a failed run leaves an accurate record.
        state_path = Path(args.state_file)
        state_path.parent.mkdir(parents=True, exist_ok=True)
        state_path.write_text(json.dumps(receipt, indent=2), encoding="utf-8")

    try:
        run_agents(args, client, company_id, ordered, name_to_slug, existing_skills_by_slug,
                   existing_agents_by_slug, created_ids_by_slug, receipt, write_receipt)
    except Exception:
        receipt["failed"] = True
        write_receipt()
        print(
            "\nRun stopped. The receipt records every completed step. If a skill upload failed, "
            "the skill may exist without its files: rerun with --update-existing-skills "
            "for the same scope to re-upload every Markdown file.",
            file=sys.stderr,
        )
        raise

    receipt["complete"] = True
    write_receipt()
    print(f"\nDeployment complete. State written to: {args.state_file}")
    return 0


def run_agents(
    args: argparse.Namespace,
    client: PaperclipClient,
    company_id: str,
    ordered: list[dict[str, Any]],
    name_to_slug: dict[str, str],
    existing_skills_by_slug: dict[str, dict[str, Any]],
    existing_agents_by_slug: dict[str, dict[str, Any]],
    created_ids_by_slug: dict[str, str],
    receipt: dict[str, Any],
    write_receipt: Any,
) -> None:
    for idx, agent in enumerate(ordered, start=1):
        slug = agent["slug"]
        print(f"[{idx}/{len(ordered)}] {agent['name']} ({slug}) — {agent['departmentId']} [{agent['phaseTag']}]")

        # 1. Ensure company skill
        skill_ref = ensure_company_skill(
            client,
            company_id,
            agent,
            existing_skills_by_slug,
            args.skill_mode,
            args.update_existing_skills,
        )

        # 2. Skip agent if already exists (by stored slug, else by name)
        by_name = existing_agents_by_slug.get(agent["name"].lower().replace(" ", "-"))
        if slug not in existing_agents_by_slug and by_name:
            existing_agents_by_slug[slug] = by_name
            if by_name.get("id"):
                created_ids_by_slug[slug] = by_name["id"]
        if slug in existing_agents_by_slug:
            existing_id = existing_agents_by_slug[slug].get("id")
            print(f"  [AGENT EXISTS] {slug} -> {existing_id}")
            receipt["agents"].append(
                {"slug": slug, "id": existing_id, "status": "existing", "skillRef": skill_ref}
            )
            write_receipt()
            continue

        # 3. Resolve parent manager UUID. Never create an agent whose manager is unresolved.
        parent_slug = resolve_manager_slug(agent.get("reportsTo", ""), name_to_slug)
        reports_to_id = created_ids_by_slug.get(parent_slug) if parent_slug else None
        if parent_slug and not reports_to_id:
            raise RuntimeError(
                f"Manager '{parent_slug}' for '{slug}' has no Paperclip ID yet. "
                "Deploy the manager first (managers are ordered before reports)."
            )

        # 4. Build hermes_local adapter config (pilot-safe defaults)
        adapter_config: dict[str, Any] = {
            "provider": args.provider,
            "toolsets": ROLE_TOOLSETS.get(slug, "file"),
            # Shared per-agent sessions can carry one client's context into another's run.
            # Off by default; enable only after per-client isolation is tested.
            "persistSession": False,
            "checkpoints": True,
            "worktreeMode": slug in {"application-developer", "devops-ai-integration"},
            "timeoutSec": args.timeout_sec,
            "graceSec": 10,
            "quiet": True,
        }
        if args.model:
            adapter_config["model"] = args.model

        agents_md = agent["entryAbsPath"].read_text(encoding="utf-8")
        soul_md = agent["supportingAbsPath"].read_text(encoding="utf-8")

        desired_skills = [skill_ref]
        for extra_skill in agent.get("desiredSkills", []):
            if extra_skill and extra_skill != agent["skillSlug"] and extra_skill not in desired_skills:
                desired_skills.append(extra_skill)

        payload: dict[str, Any] = {
            "name": agent["name"],
            "role": PAPERCLIP_ROLE_BY_SLUG.get(slug, "general"),
            "metadata": {"mediabubbleSlug": slug},
            "title": agent["name"],
            "icon": ROLE_ICONS.get(agent.get("agentType", "specialist"), "bot"),
            "capabilities": f"{agent['departmentName']}: {agent['departmentMission']}",
            "desiredSkills": desired_skills,
            "adapterType": "hermes_local",
            "adapterConfig": adapter_config,
            "instructionsBundle": {
                "entryFile": "AGENTS.md",
                "files": {
                    "AGENTS.md": agents_md,
                    "SOUL.md": soul_md,
                },
            },
            "runtimeConfig": {
                "heartbeat": {
                    "enabled": False,
                    "wakeOnDemand": True,
                }
            },
        }
        if reports_to_id:
            payload["reportsTo"] = reports_to_id

        res = client.request("POST", f"/api/companies/{company_id}/{args.agent_endpoint}", payload)
        new_id = (
            res.get("id")
            or (res.get("agent") or {}).get("id")
            or f"pending-{slug}"
        )
        created_ids_by_slug[slug] = new_id
        approval = res.get("approval")
        status = "pending_approval" if approval else ("dry_run" if args.dry_run else "created")
        print(f"  [AGENT {status.upper()}] {slug} -> {new_id} (reportsTo: {parent_slug or 'Dorgham (owner)'})")

        receipt["agents"].append(
            {
                "slug": slug,
                "name": agent["name"],
                "departmentId": agent["departmentId"],
                "id": new_id,
                "reportsToSlug": parent_slug,
                "reportsToId": reports_to_id,
                "skillRef": skill_ref,
                "toolsets": adapter_config["toolsets"],
                "status": status,
                "approvalId": approval.get("id") if isinstance(approval, dict) else None,
            }
        )
        write_receipt()


if __name__ == "__main__":
    raise SystemExit(main())
