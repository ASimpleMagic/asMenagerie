"""Refresh the published asMenagerie catalog and model-source index."""

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

from render_studio_catalog import CAPABILITY_LABELS


START = "## Studio configurations\n"
END = "## Run the research models\n"
STUDIO_URL = "https://asimplemagic.com/?sample="
PACKAGE_URL = "https://github.com/ASimpleMagic/asMenagerie/tree/main/"
SOURCE_URL = re.compile(r"https://[^\s<>(){}\\]+")
GUIDE_URL = re.compile(
    r"https://docs\.asimplemagic\.com/asmenagerie/([a-z0-9-]+(?:/[a-z0-9-]+)*)/?(#[a-z0-9-]+)?"
)
GUIDE_LINK = re.compile(r"\[Read guide\]\(([a-z0-9-]+(?:/[a-z0-9-]+)*\.md)(#[a-z0-9-]+)?\)")
SIDEBAR_PAGE = re.compile(r"^\* \[[^\]\n]+\]\(([a-z0-9-]+)\.md\)$", re.MULTILINE)


def markdown_text(value: str) -> str:
    return re.sub(r"([\\|[\]*_~<>#`])", r"\\\1", value)


def guide_family(model: dict) -> str:
    guide = GUIDE_URL.fullmatch(model.get("guide", ""))
    return guide[1].partition("/")[0] if guide else ""


def samples_in_sidebar_order(path: Path, samples: dict):
    summary = path.with_name("SUMMARY.md")
    if not summary.is_file():
        return samples.items()
    pages = SIDEBAR_PAGE.findall(summary.read_text(encoding="utf-8"))
    ranks = {page: index for index, page in enumerate(pages)}

    return sorted(samples.items(), key=lambda item: ranks.get(guide_family(item[1]), len(ranks)))


def render_catalog(path: Path, source: str, samples: dict, revision: str) -> str:
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Expected a full asMenagerie commit SHA")
    if not isinstance(samples, dict) or not samples:
        raise ValueError("Expected a non-empty catalog keyed by Studio sample ID")
    if source.count(START) != 1 or source.count(END) != 1:
        raise ValueError("Expected one Studio configurations section")

    before, rest = source.split(START)
    previous, after = rest.split(END)
    existing_links = {}
    for line in previous.splitlines():
        launch = re.search(r"\[Open in Studio\]\(([^)]+)\)", line)
        if launch:
            existing_links[launch[1]] = GUIDE_LINK.search(line)

    groups = defaultdict(list)
    new_links = set()
    for sample_id, model in samples_in_sidebar_order(path, samples):
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", sample_id):
            raise ValueError(f"Invalid Studio sample ID {sample_id!r}")
        studio = model["studio"]
        if studio != STUDIO_URL + sample_id:
            raise ValueError(f"{sample_id} must keep its canonical Studio URL")
        if not re.fullmatch(r"(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_.-]+\.xml", model["entry"]):
            raise ValueError(f"{sample_id} has an invalid MJCF entry")
        for field in ("system", "configuration", "group"):
            value = model[field]
            if not isinstance(value, str) or not value.strip() or value.splitlines() != [value]:
                raise ValueError(f"{sample_id} needs a single-line {field}")
        capability = model.get("capability")
        if not isinstance(capability, str) or capability not in CAPABILITY_LABELS:
            raise ValueError(f"{sample_id} needs one of these capabilities: {', '.join(CAPABILITY_LABELS)}")

        guide = "—"
        match = GUIDE_URL.fullmatch(model.get("guide", ""))
        if match:
            filename = match[1] + ".md"
            if (path.parent / filename).is_file():
                previous_guide = existing_links.get(studio)
                anchor = match[2] or ""
                if not anchor and previous_guide and previous_guide[1] == filename:
                    anchor = previous_guide[2] or ""
                guide = f"[Read guide]({filename}{anchor})"

        name = markdown_text(f"{model['system']} · {model['configuration']}")
        groups[model["group"]].append(
            f"| {name} | {CAPABILITY_LABELS[capability]} | `{model['entry']}` | [Open in Studio]({studio}) | {guide} |"
        )
        new_links.add(studio)

    removed_links = existing_links.keys() - new_links
    if removed_links:
        raise ValueError("Would remove existing Open in Studio URLs: " + ", ".join(sorted(removed_links)))

    lines = [
        "",
        "Use **Visual reference** to inspect geometry and poses, **Interactive controls** to apply manual "
        "simulation inputs, and **Published policy** to run a released controller.",
        "",
    ]
    for group, rows in groups.items():
        lines.extend([
            f"### {markdown_text(group)}",
            "",
            "| Configuration | Supported use | Entry scene | Studio | Guide |",
            "| --- | --- | --- | --- | --- |",
            *rows,
            "",
        ])
    lines.extend([
        "These tables are generated from the shared asMenagerie catalog.",
        f"[View studio-samples.json at {revision[:7]}]"
        f"(https://github.com/ASimpleMagic/asMenagerie/blob/{revision}/studio-samples.json)",
        "",
        "",
    ])
    return before + START + "\n".join(lines) + END + after


def render_model_sources(catalog: Path, samples: dict) -> str:
    families = defaultdict(list)
    for _, model in samples_in_sidebar_order(catalog, samples):
        families[model["system"]].append(model)

    lines = [
        "# Model sources",
        "",
        "Each package README explains what the model includes and how it was tested. "
        "Check the package's license and citations before reusing its files.",
        "",
        "For reproducible results, cite the model package at the commit or release you tested.",
        "",
        "| Research system | Source package | Studio guide |",
        "| --- | --- | --- |",
    ]
    for system, members in families.items():
        packages = {model["package"] for model in members}
        guides = {guide_family(model) for model in members}
        sources = {model["source"] for model in members if "source" in model}
        if len(packages) != 1 or len(guides) != 1 or len(sources) > 1:
            raise ValueError(f"{system} needs a consistent package, family guide, and source URL")
        package = next(iter(packages))
        family = next(iter(guides))
        if not re.fullmatch(r"[a-zA-Z0-9_-]+", package):
            raise ValueError(f"{system} has an invalid model package directory")
        if not family or not (catalog.parent / f"{family}.md").is_file():
            raise ValueError(f"{system} needs a local GitBook family guide")
        url = next(iter(sources), PACKAGE_URL + package)
        if not isinstance(url, str) or not SOURCE_URL.fullmatch(url):
            raise ValueError(f"{system} needs a valid HTTPS source URL")
        title = markdown_text(system)
        lines.append(f"| {title} | [Model package]({url}) | [{title} in Studio]({family}.md) |")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--revision", required=True)
    parser.add_argument("--catalog", required=True, type=Path)
    parser.add_argument("--sources", type=Path, help="Also generate the GitBook model-source index")
    parser.add_argument("--check", action="store_true", help="Fail if a requested page needs regeneration")
    args = parser.parse_args()

    try:
        current = args.catalog.read_text(encoding="utf-8")
        samples = json.loads(args.manifest.read_text(encoding="utf-8"))
        outputs = {args.catalog: (current, render_catalog(args.catalog, current, samples, args.revision))}
        if args.sources:
            if args.sources.resolve() == args.catalog.resolve():
                raise ValueError("The catalog and model-source index need different paths")
            index = args.sources.read_text(encoding="utf-8") if args.sources.is_file() else None
            outputs[args.sources] = (index, render_model_sources(args.catalog, samples))
        stale = {path: generated for path, (current, generated) in outputs.items() if generated != current}
        if args.check and stale:
            raise ValueError("Regenerate: " + ", ".join(str(path) for path in stale))
        for path, generated in stale.items():
            path.write_text(generated, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"GitBook catalog: {error}\n")


if __name__ == "__main__":
    main()
