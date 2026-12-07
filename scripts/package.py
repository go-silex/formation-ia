#!/usr/bin/env python3
"""Package each skill as a ZIP containing its named directory."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

root = Path(__file__).resolve().parent.parent
skills = root / "skills"
dist = root / "dist"
dist.mkdir(exist_ok=True)

for skill in sorted(path for path in skills.iterdir() if path.is_dir()):
    if not (skill / "SKILL.md").is_file():
        raise SystemExit(f"{skill.name}: SKILL.md missing")
    archive = dist / f"{skill.name}.zip"
    with ZipFile(archive, "w", compression=ZIP_DEFLATED) as zipped:
        for path in sorted(skill.rglob("*")):
            if path.is_file():
                zipped.write(path, path.relative_to(skills))
    print(archive.relative_to(root))
