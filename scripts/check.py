#!/usr/bin/env python3
"""Validate the plugin manifests and Agent Skills frontmatter."""
import json
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parent.parent
errors = []
paths = ["plugin.json", ".claude-plugin/plugin.json", ".codex-plugin/plugin.json",
         ".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json",
         "install/claude-marketplace.json"]
data = {}
for path in paths:
    try:
        data[path] = json.loads((root / path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        errors.append(f"{path}: {exc}")

for path in paths[:3]:
    if path in data and data[path].get("name") != "formation-ia":
        errors.append(f"{path}: incorrect plugin name")
for path in paths[3:]:
    if path not in data:
        continue
    manifest = data[path]
    if manifest.get("name") != "unkillable-formation-ia":
        errors.append(f"{path}: incorrect marketplace name")
    plugins = manifest.get("plugins", [])
    if len(plugins) != 1 or plugins[0].get("name") != "formation-ia":
        errors.append(f"{path}: expected formation-ia plugin")
if data.get("plugin.json", {}).get("version") != data.get(".codex-plugin/plugin.json", {}).get("version"):
    errors.append("plugin versions differ")
if data.get(".claude-plugin/marketplace.json", {}).get("plugins", [{}])[0].get("source") != "./":
    errors.append("Claude marketplace source must be ./")
if data.get(".agents/plugins/marketplace.json", {}).get("plugins", [{}])[0].get("source") != {"source": "local", "path": "./"}:
    errors.append("OpenAI marketplace source must be local ./")
if data.get("install/claude-marketplace.json", {}).get("plugins", [{}])[0].get("source") != {"source": "archive", "url": "https://github.com/go-silex/formation-ia/archive/refs/heads/main.zip"}:
    errors.append("archive marketplace source must be the main archive")

skills = sorted(p for p in (root / "skills").iterdir() if p.is_dir()) if (root / "skills").exists() else []
for directory in skills:
    file = directory / "SKILL.md"
    if not file.is_file():
        errors.append(f"{directory.name}: SKILL.md missing")
        continue
    match = re.match(r"^---\n(.*?)\n---\n", file.read_text(encoding="utf-8"), re.S)
    if not match:
        errors.append(f"{directory.name}: frontmatter missing")
        continue
    fields = dict(re.findall(r"^(name|description):\s*(.*)$", match.group(1), re.M))
    if fields.get("name") != directory.name or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", directory.name) or len(directory.name) > 64:
        errors.append(f"{directory.name}: invalid name")
    if not fields.get("description", "").strip(' \"\'') or len(fields["description"]) > 1024:
        errors.append(f"{directory.name}: invalid description")
if errors:
    print("FAIL\n" + "\n".join(" - " + error for error in errors))
    sys.exit(1)
print(f"OK: formation-ia, {len(skills)} skills")
