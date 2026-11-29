"""Refresh the asMenagerie tables in the published GitBook catalog."""

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path


START = "## Published research systems\n"
END = "## Run the research models\n"
STUDIO_URL = "https://asimplemagic.com/?sample="
GUIDE_URL = re.compile(
    r"https://docs\.asimplemagic\.com/asmenagerie/([a-z0-9-]+(?:/[a-z0-9-]+)*)/?(#[a-z0-9-]+)?"
)
GUIDE_LINK = re.compile(r"\[Read guide\]\(([a-z0-9-]+(?:/[a-z0-9-]+)*\.md)(#[a-z0-9-]+)?\)")
SIDEBAR_PAGE = re.compile(r"^\* \[[^\]\n]+\]\(([a-z0-9-]+)\.md\)$", re.MULTILINE)


def markdown_text(value: str) -> str:
    return re.sub(r"([\\|[\]*_~<>#`])", r"\\\1", value)


def samples_in_sidebar_order(path: Path, samples: dict):
    summary = path.with_name("SUMMARY.md")
    if not summary.is_file():
        return samples.items()
    pages = SIDEBAR_PAGE.findall(summary.read_text(encoding="utf-8"))
    ranks = {page: index for index, page in enumerate(pages)}

    def rank(item):
        guide = GUIDE_URL.fullmatch(item[1].get("guide", ""))
        family = guide[1].partition("/")[0] if guide else ""
        return ranks.get(family, len(ranks))

    return sorted(samples.items(), key=rank)


def render_catalog(path: Path, source: str, samples: dict, revision: str) -> str:
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Expected a full asMenagerie commit SHA")
    if not isinstance(samples, dict) or not samples:
        raise ValueError("Expected a non-empty catalog keyed by Studio sample ID")
    if source.count(START) != 1 or source.count(END) != 1:
        raise ValueError("Expected one published research systems section")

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
            f"| {name} | `{model['entry']}` | [Open in Studio]({studio}) | {guide} |"
        )
        new_links.add(studio)

    removed_links = existing_links.keys() - new_links
    if removed_links:
        raise ValueError("Would remove existing Open in Studio URLs: " + ", ".join(sorted(removed_links)))

    lines = [""]
    for group, rows in groups.items():
        lines.extend([
            f"### {markdown_text(group)}",
            "",
            "| Configuration | Entry scene | Studio | Guide |",
            "| --- | --- | --- | --- |",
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


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--revision", required=True)
    parser.add_argument("--catalog", required=True, type=Path)
    args = parser.parse_args()

    try:
        current = args.catalog.read_text(encoding="utf-8")
        samples = json.loads(args.manifest.read_text(encoding="utf-8"))
        generated = render_catalog(args.catalog, current, samples, args.revision)
        if generated != current:
            args.catalog.write_text(generated, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"GitBook catalog: {error}\n")


if __name__ == "__main__":
    main()
