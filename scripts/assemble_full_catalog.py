"""Add the asMenagerie packages to a clean checkout of pinned Menagerie."""

import argparse
import ast
import json
import shutil
import subprocess
import sys
from pathlib import Path

from render_studio_catalog import read_catalog, render_readme

ROOT = Path(__file__).resolve().parents[1]

MODELS = {
    "asroballet/asRoBallet_floating_ball": ("HUMANOID", "asroballet/scene.xml"),
    "asroballet/asRoBallet": ("HUMANOID", "asroballet/scene_ball_joint.xml"),
    "asoverdog/asoverdog_bennett": ("QUADRUPED", "asoverdog/scene.xml"),
    "asoverdog/asoverdog_planar": ("QUADRUPED", "asoverdog/scene_planar.xml"),
    "asoverdog/asoverdog_spherical": ("QUADRUPED", "asoverdog/scene_spherical.xml"),
    "asmagiclaw/asmagiclaw": ("END_EFFECTOR", "asmagiclaw/scene.xml"),
    "asmagiclaw/asmagiclaw_handheld": ("END_EFFECTOR", "asmagiclaw/scene_handheld_umi.xml"),
    "asmagicbrain_platform/asmagicbrain_platform": ("MISC", "asmagicbrain_platform/scene.xml"),
}

NAMES = {
    "asroballet/asRoBallet_floating_ball": "asRoBallet Floating Ball",
    "asroballet/asRoBallet": "asRoBallet Ball Joint",
    "asoverdog/asoverdog_bennett": "asOverDog Bennett",
    "asoverdog/asoverdog_planar": "asOverDog Planar",
    "asoverdog/asoverdog_spherical": "asOverDog Spherical",
    "asmagiclaw/asmagiclaw": "asMagiClaw End-Effector",
    "asmagiclaw/asmagiclaw_handheld": "asMagiClaw Handheld",
    "asmagicbrain_platform/asmagicbrain_platform": "asMagicBrain Platform",
}

def git(checkout: Path, *arguments: str) -> str:
    return subprocess.check_output(
        ["git", "-C", str(checkout), *arguments], encoding="utf-8"
    ).strip()

def add_entries(source: str, name: str, entries: dict[str, str]) -> str:
    for statement in ast.parse(source).body:
        if not isinstance(statement, ast.Assign):
            continue
        if not any(isinstance(target, ast.Name) and target.id == name for target in statement.targets):
            continue
        if not isinstance(statement.value, ast.Dict):
            break
        keys = {key.value for key in statement.value.keys if isinstance(key, ast.Constant)}
        if overlap := keys.intersection(entries):
            raise ValueError(f"Entries already exist in {name}: {sorted(overlap)}")
        lines = source.splitlines(keepends=True)
        end = statement.value.end_lineno - 1
        if lines[end].strip() != "}":
            break
        injected = [f"  {key!r}: {value},\n" for key, value in entries.items()]
        return "".join(lines[:end] + injected + lines[end:])
    raise ValueError(f"Cannot find the {name} dictionary in catalog.py")

def assemble(checkout: Path) -> None:
    lock = json.loads((ROOT / "upstream.lock").read_text(encoding="utf-8"))
    if git(checkout, "rev-parse", "HEAD") != lock["commit"]:
        raise ValueError(f"Check out {lock['tag']} ({lock['commit']}) first.")
    if git(checkout, "status", "--porcelain", "--untracked-files=all"):
        raise ValueError("Use a clean upstream checkout.")

    models = sorted({name.split("/", 1)[0] for name in MODELS})
    directories = [ROOT / name for name in (*models, "research", "scripts")]
    assets = sorted((ROOT / "assets").iterdir())
    files = [ROOT / "upstream.lock", ROOT / "studio-samples.json"]
    for path in directories + assets + files:
        target = checkout / path.relative_to(ROOT)
        if target.exists():
            raise ValueError(f"Upstream already contains {path.relative_to(ROOT)}.")
    for name, (_, scene) in MODELS.items():
        if not (ROOT / f"{name}.xml").is_file() or not (ROOT / scene).is_file():
            raise ValueError(f"Missing model or scene for {name}.")

    catalog = checkout / "catalog.py"
    source = catalog.read_text(encoding="utf-8")
    source = add_entries(source, "MODEL_MAP", {
        name: f"ModelType.{category}" for name, (category, _) in MODELS.items()
    })
    source = add_entries(source, "PREVIEW_OVERRIDES", {
        name: repr(scene) for name, (_, scene) in MODELS.items()
    })
    source = add_entries(source, "DISPLAY_NAME_OVERRIDE", {
        name: repr(label) for name, label in NAMES.items()
    })
    readme = checkout / "README.md"
    upstream_readme = readme.read_text(encoding="utf-8")
    research_readme = render_readme((ROOT / "README.md").read_text(encoding="utf-8"), read_catalog())
    research = research_readme.split("## Research models", 1)[1].split("## Repository layout", 1)[0]

    for path in directories:
        shutil.copytree(path, checkout / path.relative_to(ROOT))
    for path in assets + files:
        shutil.copy2(path, checkout / path.relative_to(ROOT))
    catalog.write_text(source, encoding="utf-8")
    readme.write_text(
        "# asMenagerie full catalog\n\n"
        f"Built from DeepMind Menagerie {lock['tag']} and the ASimpleMagic model packages. "
        "The upstream model catalog follows the research models below.\n\n"
        "[Research repository](https://github.com/ASimpleMagic/asMenagerie/tree/main) · "
        "[Docs](https://docs.asimplemagic.com/asmenagerie/) · "
        "[Studio](https://asimplemagic.com/) · [Upstream revision](upstream.lock)\n\n"
        f"## Research models{research}---\n\n{upstream_readme}",
        encoding="utf-8",
    )
    subprocess.run([sys.executable, "regenerate_license.py"], cwd=checkout, check=True)

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path, help="A clean checkout of the upstream commit")
    args = parser.parse_args()
    try:
        assemble(args.checkout.resolve())
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{error}\n")

if __name__ == "__main__":
    main()
