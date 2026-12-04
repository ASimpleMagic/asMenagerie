"""Generate the README's Studio launch table from studio-samples.json."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
START = "<!-- BEGIN STUDIO CATALOG -->"
END = "<!-- END STUDIO CATALOG -->"
PREVIEW = "https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/"
MENAGERIE = "ASimpleMagic/mujoco_menagerie"
MENAGERIE_SOURCE = f"https://github.com/{MENAGERIE}/"
CAPABILITY_LABELS = {
    "visual-reference": "Visual reference",
    "interactive-controls": "Interactive controls",
    "published-policy": "Published policy",
}


def menagerie_revision(model: dict) -> str | None:
    """Recognize models whose source lives in the ASimpleMagic Menagerie fork."""
    source = model.get("source", "")
    if not isinstance(source, str) or not source.startswith(MENAGERIE_SOURCE):
        return None
    match = re.fullmatch(
        rf"{re.escape(MENAGERIE_SOURCE)}tree/([0-9a-f]{{40}})/{re.escape(model['package'])}",
        source,
    )
    if not match:
        raise ValueError(f"{model['package']} needs a pinned Menagerie source package URL")
    return match[1]


def read_catalog() -> dict:
    samples = json.loads((ROOT / "studio-samples.json").read_text(encoding="utf-8"))
    for sample, model in samples.items():
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", sample):
            raise ValueError(f"Invalid Studio sample ID {sample!r}")
        if model["studio"] != f"https://asimplemagic.com/?sample={sample}":
            raise ValueError(f"{sample} must use its stable Studio URL")
        for field in ("system", "configuration", "group"):
            if not isinstance(model[field], str) or not model[field].strip():
                raise ValueError(f"{sample} needs a {field}")
        capability = model.get("capability")
        if not isinstance(capability, str) or capability not in CAPABILITY_LABELS:
            raise ValueError(f"{sample} needs a recognized Studio capability")
        if (capability == "published-policy") != bool(model.get("requirePolicy")):
            raise ValueError(f"{sample} policy requirement disagrees with its Studio capability")
        if not re.fullmatch(r"assets/[A-Za-z0-9_.-]+\.zip", model["archive"]):
            raise ValueError(f"{sample} needs a ZIP path under assets/")
        if not re.fullmatch(r"[0-9a-f]{40}", model["archiveRevision"]):
            raise ValueError(f"{sample} needs a full archive revision")
        if not re.fullmatch(r"[a-zA-Z0-9_-]+", model["package"]):
            raise ValueError(f"{sample} needs a model package directory")
        entries = [model["entry"], *(scene["entry"] for scene in model.get("additionalScenes", []))]
        external = menagerie_revision(model) is not None
        with ZipFile(ROOT / model["archive"]) as archive:
            for entry in entries:
                if not re.fullmatch(r"(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_.-]+\.xml", entry):
                    raise ValueError(f"{sample} has an invalid scene path {entry!r}")
                if external or entry == model["entry"]:
                    archive.getinfo(entry)
                if not external and not (ROOT / model["package"] / entry).is_file():
                    raise ValueError(f"Missing scene {model['package']}/{entry}")
    return samples


def markdown_text(value: str) -> str:
    return value.replace("\\", "\\\\").replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")


def render_readme(source: str, samples: dict) -> str:
    if source.count(START) != 1 or source.count(END) != 1:
        raise ValueError("The README must contain one generated Studio catalog block")
    rows = [
        "| System · Configuration | Supported use | MJCF | MuJoCo Live | Studio | Docs |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    linked_packages = set()
    for model in samples.values():
        name = markdown_text(f"{model['system']} · {model['configuration']}")
        package = model["package"]
        capability = CAPABILITY_LABELS[model["capability"]]
        revision = menagerie_revision(model)
        package_link = file_root = f"{package}/"
        preview_root = f"{PREVIEW}{package}/"
        if revision:
            package_link = model["source"]
            file_root = f"{MENAGERIE_SOURCE}blob/{revision}/{package}/"
            preview_root = f"https://live.mujoco.org/?model=github:{MENAGERIE}/{revision}/{package}/"
        if package not in linked_packages:
            name = f"[{name}]({package_link})"
        linked_packages.add(package)
        scenes = [{
            "entry": model["entry"],
            "label": model["entry"],
            "previewLabel": model.get("previewLabel", "Preview"),
        }, *model.get("additionalScenes", [])]
        files = " · ".join(
            f"[{markdown_text(scene['label'])}]({file_root}{scene['entry']})"
            for scene in scenes
        )
        previews = " · ".join(
            f"[{markdown_text(scene['previewLabel'])}]({preview_root}{scene['entry']})"
            for scene in scenes
        )
        rows.append(
            f"| {name} | {capability} | {files} | {previews} | "
            f"[Open in Studio]({model['studio']}) | [Guide]({model['guide']}) |"
        )
    before, block = source.split(START, 1)
    _, after = block.split(END, 1)
    return before + START + "\n\n" + "\n".join(rows) + "\n\n" + END + after


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the README table needs regeneration")
    args = parser.parse_args()
    readme = ROOT / "README.md"
    try:
        source = readme.read_text(encoding="utf-8")
        rendered = render_readme(source, read_catalog())
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"Studio catalog: {error}\n")
    if args.check:
        if rendered != source:
            parser.exit(1, "Run python3 scripts/render_studio_catalog.py and commit the generated table.\n")
    elif rendered != source:
        readme.write_text(rendered, encoding="utf-8")


if __name__ == "__main__":
    main()
