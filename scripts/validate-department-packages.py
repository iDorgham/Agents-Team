"""Read-only checks for the flat Markdown/YAML conventions of this export."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = set("client_project deliverable_id version owner next_owner status evidence_source_ref "
             "scope assumptions dependencies due_condition acceptance_criteria approver "
             "approval_required executor".split())


def fields(block, prefix, path, errors):
    """Read one-line fields only. Never evaluate YAML tags or follow source references."""
    result = {}
    for line in block.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = re.fullmatch(prefix + r"([a-z_]+):[ \t]*(.*)", line)
        if not match:
            errors.append(f"{path}: expected a single-line field")
            continue
        key, value = match.groups()
        if key in result:
            errors.append(f"{path}: duplicate {key}")
        result[key] = value.split(" #", 1)[0].strip().strip("\"'")
    return result


def check_header(text, slug, path, errors):
    block = re.search(r"^```yaml\nhandoff:\n(.*?)^```[ \t]*$", text, re.M | re.S)
    if not block:
        errors.append(f"{path}: missing fenced YAML handoff")
        return
    header = fields(block[1], "  ", path, errors)
    for key in sorted(FIELDS - header.keys()):
        errors.append(f"{path}: missing {key}")
    if header.get("owner") != slug:
        errors.append(f"{path}: expected owner {slug}")
    if header.get("approval_required") != "true":
        errors.append(f"{path}: approval_required must be true")


def validate(root=ROOT):
    errors = []
    base = root / "departments"
    docs = root / "docs/02-skills-and-templates"

    def read(path):
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            errors.append(f"{path}: missing or unreadable UTF-8 file")
            return ""
        if not text.strip() or text.startswith("\ufeff"):
            errors.append(f"{path}: expected nonempty UTF-8 without BOM")
        return text

    def manifest(path):
        try:
            content = json.loads(read(path))
        except json.JSONDecodeError as exc:
            errors.append(f"{path}: invalid JSON at line {exc.lineno}")
            return {}
        if not isinstance(content, dict):
            errors.append(f"{path}: expected a JSON object")
            return {}
        return content

    def rows(data, key, path):
        items = data.get(key)
        if not isinstance(items, list) or any(not isinstance(item, dict) for item in items):
            errors.append(f"{path}: {key} must be a list of objects")
            return []
        return items

    index_path = base / "INDEX.json"
    index = manifest(index_path)
    rules = read(base / "GLOBAL-OPERATING-RULES.md").strip()
    seen = set()
    departments = rows(index, "departments", index_path)
    if len(departments) != 10 or index.get("departmentCount") != len(departments):
        errors.append("INDEX.json: expected ten departments")
    seen_departments = set()
    for item in departments:
        dept = item.get("id")
        if not isinstance(dept, str) or not re.fullmatch(r"\d\d-[a-z0-9-]+", dept) or dept in seen_departments:
            errors.append("INDEX.json: duplicate or invalid department id")
            continue
        seen_departments.add(dept)
        folder = base / dept
        path = folder / "department.json"
        data = manifest(path)
        agents = rows(data, "agents", path)
        read(folder / "DEPARTMENT-CONFIG.md")
        if (item.get("manifestFile") != f"{dept}/department.json"
                or item.get("configFile") != f"{dept}/DEPARTMENT-CONFIG.md"
                or data.get("departmentId") != dept or data.get("agentCount") != len(agents)
                or item.get("agentCount") != len(agents)
                or item.get("roles") != [a.get("slug") for a in agents]):
            errors.append(f"{path}: department or roster differs from INDEX.json")
        for agent in agents:
            slug = agent.get("slug", "")
            if not isinstance(slug, str) or not re.fullmatch("[a-z0-9-]+", slug) or slug in seen:
                errors.append(f"{path}: duplicate or invalid slug {slug!r}")
                continue
            seen.add(slug)
            if (agent.get("skillSlug") != slug or agent.get("desiredSkills") != [slug]
                    or agent.get("entryFile") != f"roles/{slug}/AGENTS.md"
                    or agent.get("supportingFile") != f"roles/{slug}/SOUL.md"
                    or agent.get("skillFile") != f"skills/{slug}/SKILL.md"):
                errors.append(f"{path}: inconsistent files or skill assignment for {slug}")
            role = folder / "roles" / slug
            read(role / "SOUL.md")
            if rules not in read(role / "AGENTS.md"):
                errors.append(f"{role}/AGENTS.md: shared rules differ")
            skill = folder / "skills" / slug / "SKILL.md"
            body = read(skill)
            front = re.match(r"---\n(.*?)\n---\n", body, re.S)
            meta = fields(front[1], "", skill, errors) if front else {}
            if meta.get("slug") != slug or not meta.get("name") or not meta.get("description"):
                errors.append(f"{skill}: invalid name, slug or description")
            templates = sorted((skill.parent / "templates").glob("*.md"))
            if not templates:
                errors.append(f"{skill}: missing template")
            for filename in re.findall(r"templates/([\w.-]+\.md)", body):
                if skill.parent / "templates" / filename not in templates:
                    errors.append(f"{skill}: broken template reference {filename}")
            for template in templates:
                text = read(template)
                if f"templates/{template.name}" not in body:
                    errors.append(f"{skill}: unreferenced {template.name}")
                check_header(text, slug, template, errors)
                mirror = docs / dept[3:] / template.name
                inline = f"## Standard Output Template (templates/{template.name})" in body
                if (inline or mirror.exists()) and read(mirror) != text:
                    errors.append(f"{mirror}: differs from {template}")
                if inline and text.strip() not in body:
                    errors.append(f"{skill}: inline copy differs from {template}")
    if len(seen) != 38 or index.get("totalCurrentRoles") != len(seen):
        errors.append("INDEX.json: expected 38 unique roles")
    return errors


if __name__ == "__main__":
    findings = validate()
    for finding in findings:
        print(finding)
    if not findings:
        print("10 departments, 38 unique roles. Package checks passed.")
    raise SystemExit(bool(findings))
