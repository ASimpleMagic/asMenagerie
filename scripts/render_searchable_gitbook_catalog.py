"""Refresh the native GitBook research systems table."""

import argparse
import json
import re
from hashlib import sha256
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

from render_gitbook_catalog import render_model_sources
from render_studio_catalog import CAPABILITY_LABELS


START = "## Systems and configurations\n"
END = "## Open a model\n"
STUDIO_URL = "https://asimplemagic.com/?sample="
STUDIO_LINK = re.compile(r'href="(https://asimplemagic\.com/\?sample=[a-z0-9-]+)">Open in Studio</a>')
GUIDE_URL = re.compile(
    r"https://docs\.asimplemagic\.com/asmenagerie/([a-z0-9-]+(?:/[a-z0-9-]+)*)/?(#[a-z0-9-]+)?"
)
GUIDE_SECTIONS = {
    "asmagiclaw": "#asmagiclaw-end-effector",
    "asmagiclaw-handheld": "#asmagiclaw-handheld",
}
SIDEBAR_PAGE = re.compile(r"^\* \[[^\]\n]+\]\(([a-z0-9-]+)\.md\)$", re.MULTILINE)
EMPTY = "—"


def html_link(url: str, label: str) -> str:
    return f'<a href="{escape(url)}">{escape(label)}</a>'


def option_id(value: str) -> str:
    return sha256(value.encode()).hexdigest()[:32]


def select_header(rows: list, field: str, title: str) -> str:
    labels = sorted({row[field] for row in rows})
    options = "".join(
        f'<option value="{option_id(label)}" label="{escape(label)}"></option>'
        for label in labels
    )
    return f"<th>{title}<select>{options}</select></th>"


def select_cell(value: str) -> str:
    return f'<span data-option="{option_id(value)}">{escape(value)}</span>'


def validate_text(value: str, field: str) -> None:
    if not isinstance(value, str) or not value.strip() or value.splitlines() != [value]:
        raise ValueError(f"Expected single-line text for {field}")


def rows_in_sidebar_order(path: Path, rows: list) -> list:
    summary = path.with_name("SUMMARY.md")
    if not summary.is_file():
        return rows
    pages = SIDEBAR_PAGE.findall(summary.read_text(encoding="utf-8"))
    ranks = {page: index for index, page in enumerate(pages)}

    def rank(row):
        guide = urlsplit(row.get("guide", ""))
        family = guide.path.partition("/")[0].removesuffix(".md") if not guide.scheme else ""
        return ranks.get(family, len(ranks))

    return sorted(rows, key=rank)


def studio_rows(path: Path, samples: dict) -> list:
    rows = []
    for sample_id, model in samples.items():
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", sample_id):
            raise ValueError(f"Invalid Studio sample ID {sample_id!r}")
        if model["studio"] != STUDIO_URL + sample_id:
            raise ValueError(f"{sample_id} must keep its canonical Studio URL")
        for field in ("system", "configuration", "group"):
            validate_text(model[field], f"{sample_id} {field}")

        guide = GUIDE_URL.fullmatch(model.get("guide", ""))
        filename = guide[1] + ".md" if guide else ""
        guide_link = ""
        if filename and (path.parent / filename).is_file():
            guide_link = filename + (guide[2] or GUIDE_SECTIONS.get(sample_id, ""))
        rows.append({
            "system": model["system"],
            "configuration": model["configuration"],
            "category": model["group"],
            "availability": CAPABILITY_LABELS[model["capability"]],
            "entry": model["entry"],
            "url": model["studio"],
            "action": "Open in Studio",
            "guide": guide_link,
        })
    return rows


def research_rows(path: Path, entries: list, samples: dict) -> list:
    if not isinstance(entries, list):
        raise ValueError("Expected a list of research catalog entries")

    rows = []
    for entry in entries:
        name = entry["system"]
        for field in ("system", "category", "availability"):
            validate_text(entry[field], f"{name} {field}")
        for field in ("configuration", "action", "entry", "guide", "url"):
            if field in entry:
                validate_text(entry[field], f"{name} {field}")

        guide = entry.get("guide", "")
        target = urlsplit(guide)
        external_guide = target.scheme == "https" and target.netloc
        local_guide = (
            not target.scheme and not target.netloc
            and re.fullmatch(r"(?:[a-z0-9-]+/)*[a-z0-9-]+\.md", target.path)
            and (path.parent / target.path).is_file()
        )
        if guide and not (external_guide or local_guide):
            raise ValueError(f"Invalid guide link for {name}: {guide}")

        row = dict(entry)
        if "sample" in row:
            row["url"] = samples[row["sample"]]["studio"]
            row["action"] = "Open shared project"
        if "url" in row:
            target = urlsplit(row["url"])
            if target.scheme != "https" or not target.netloc or not row.get("action"):
                raise ValueError(f"Invalid launch link for {name}")
        rows.append(row)
    return rows


def render_row(row: dict) -> str:
    name = row["system"]
    if row.get("configuration"):
        name += " · " + row["configuration"]
    guide = html_link(row["guide"], "View details") if row.get("guide") else EMPTY
    launch = html_link(row["url"], row["action"]) if row.get("url") else EMPTY
    if "entry" in row:
        entry = row["entry"]
        if not re.fullmatch(r"(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_.-]+\.xml", entry):
            raise ValueError(f"{name} has an invalid MJCF entry")
        launch += f"<br><code>{escape(entry)}</code>"
    cells = [escape(name), select_cell(row["category"]), select_cell(row["availability"]), launch, guide]
    return "  <tr>" + "".join(f"<td>{cell}</td>" for cell in cells) + "</tr>"


def render_catalog(path: Path, source: str, samples: dict, revision: str, entries: list) -> str:
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Expected a full asMenagerie commit SHA")
    if not isinstance(samples, dict) or not samples:
        raise ValueError("Expected a non-empty catalog keyed by Studio sample ID")
    if source.count(START) != 1 or source.count(END) != 1:
        raise ValueError("Expected one Systems and configurations section")

    before, rest = source.split(START)
    previous, after = rest.split(END)
    models = studio_rows(path, samples)
    rows = rows_in_sidebar_order(path, models + research_rows(path, entries, samples))
    headers = [
        "<th>System · Configuration</th>",
        select_header(rows, "category", "Category"),
        select_header(rows, "availability", "Supported use"),
        "<th>Open</th>",
        "<th>Guide</th>",
    ]

    removed_links = set(STUDIO_LINK.findall(previous)) - {model["url"] for model in models}
    if removed_links:
        raise ValueError("Would remove existing Open in Studio URLs: " + ", ".join(sorted(removed_links)))

    table = [
        "",
        '<table data-full-width="true">',
        "  <thead><tr>" + "".join(headers) + "</tr></thead>",
        "  <tbody>",
        *(render_row(row) for row in rows),
        "  </tbody>",
        "</table>",
        "",
        f"Studio names and launch links come from [studio-samples.json at {revision[:7]}]"
        f"(https://github.com/ASimpleMagic/asMenagerie/blob/{revision}/studio-samples.json).",
        "",
        "",
    ]
    return before + START + "\n".join(table) + END + after


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--research-entries", required=True, type=Path)
    parser.add_argument("--revision", required=True)
    parser.add_argument("--catalog", required=True, type=Path)
    parser.add_argument("--sources", type=Path, help="Also generate the GitBook model-source index")
    parser.add_argument("--check", action="store_true", help="Fail if a requested page needs regeneration")
    args = parser.parse_args()

    try:
        current = args.catalog.read_text(encoding="utf-8")
        samples = json.loads(args.manifest.read_text(encoding="utf-8"))
        entries = json.loads(args.research_entries.read_text(encoding="utf-8"))
        outputs = {args.catalog: (current, render_catalog(args.catalog, current, samples, args.revision, entries))}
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
