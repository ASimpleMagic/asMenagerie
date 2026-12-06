"""Check the catalog and the rendered launch links in a Studio and Docs release."""

import argparse
import json
import subprocess
from html.parser import HTMLParser
from pathlib import Path

from render_studio_catalog import ROOT, menagerie_revision, render_readme


STUDIO_URL = "https://asimplemagic.com/?sample="

STUDIO_CHECK = r"""
import assert from "node:assert/strict";
import {execFileSync} from "node:child_process";
import {readFileSync} from "node:fs";
import {join} from "node:path";
import {pathToFileURL} from "node:url";

const [studio, catalogPath, repository] = process.argv.slice(1);
const catalog = JSON.parse(readFileSync(catalogPath, "utf8"));
const {studioCatalog} = await import(pathToFileURL(join(studio, "studio-catalog.js")));
assert.deepEqual(studioCatalog, catalog, "Built Studio catalog differs from the release manifest");
const {asMenagerieSamples, linkedSample, loadLinkedSample, policyProject} =
  await import(pathToFileURL(join(studio, "policy-project.js")));
assert.deepEqual([...asMenagerieSamples.keys()], Object.keys(catalog), "asMenagerie picker sample IDs differ");

for (const [id, expected] of Object.entries(catalog)) {
  const launch = linkedSample(new URL(expected.studio).searchParams);
  assert.ok(launch, "Studio does not recognize " + expected.studio);
  assert.equal(launch.label, expected.system + " · " + expected.configuration, id + " picker label");
  assert.equal(launch.entry, expected.entry, id + " entry scene");
  assert.equal(launch.studio, expected.studio, id + " launch URL");
  assert.equal(launch.capability, expected.capability, id + " supported use");
  assert.equal(Boolean(launch.requirePolicy), Boolean(expected.requirePolicy), id + " policy flag");
  const archive = expected.archiveRevision + ":" + expected.archive;
  const archiveURL = "https://raw.githubusercontent.com/ASimpleMagic/asMenagerie/" +
    expected.archiveRevision + "/" + expected.archive;
  let requests = 0;
  globalThis.fetch = async (url) => {
    assert.equal(String(url), archiveURL, id + " archive URL");
    requests += 1;
    // Serve the exact pinned bytes from Git so this check is repeatable offline.
    const bytes = execFileSync("git", ["-C", repository, "show", archive], {
      maxBuffer: 129 * 1024 * 1024,
    });
    return new Response(bytes);
  };
  const files = await loadLinkedSample(launch);
  assert.equal(requests, 1, id + " archive requests");
  assert.ok(files.get(expected.entry)?.byteLength, id + " entry scene is missing or empty");
  assert.equal(Boolean(policyProject(files, expected.entry)), Boolean(expected.requirePolicy),
    id + " controller availability differs from the catalog");
}
console.log("Studio loader verified " + asMenagerieSamples.size + " research launch URLs and pinned project archives.");
"""


class DocsCatalog(HTMLParser):
    """Read the labels and launch URLs from the built model cards and rows."""

    def __init__(self) -> None:
        super().__init__()
        self.rows = []
        self.container = None
        self.label_tag = None
        self.label = None
        self.reading_label = False
        self.urls = []
        self.launch_url = None
        self.launch_text = []

    def handle_starttag(self, tag, attributes) -> None:
        attributes = dict(attributes)
        card = tag in {"li", "figure"} and "model-card" in attributes.get("class", "").split()
        if self.container is None and (tag == "tr" or card):
            self.container = tag
            self.label_tag = "td" if tag == "tr" else "h3"
            self.label = None
            self.urls = []
        if self.container is None:
            return
        if tag == self.label_tag and self.label is None:
            self.label = []
            self.reading_label = True
        if tag == "a" and (url := attributes.get("href", "")).startswith(STUDIO_URL):
            self.launch_url = url
            self.launch_text = []

    def handle_data(self, data) -> None:
        if self.reading_label:
            self.label.append(data)
        if self.launch_url:
            self.launch_text.append(data)

    def handle_endtag(self, tag) -> None:
        if tag == self.label_tag:
            self.reading_label = False
        if tag == "a" and self.launch_url:
            if " ".join("".join(self.launch_text).split()) != "Open in Studio":
                raise ValueError(f"Missing Open in Studio link text for {self.launch_url}")
            self.urls.append(self.launch_url)
            self.launch_url = None
        if tag == self.container:
            label = " ".join("".join(self.label or []).split())
            self.rows.extend((url, label) for url in self.urls)
            self.container = None


def ensure_existing_links(catalog: dict, baseline: dict) -> int:
    if not isinstance(catalog, dict) or not catalog or not isinstance(baseline, dict):
        raise ValueError("Expected a nonempty catalog and a baseline catalog keyed by sample ID")
    # Historical releases kept course links here. Studio now handles them in its course catalog.
    lab_baseline = {sample: model for sample, model in baseline.items() if menagerie_revision(model) is None}
    for sample, previous in lab_baseline.items():
        if catalog.get(sample, {}).get("studio") != previous["studio"]:
            raise ValueError(f"Existing Open in Studio URL was removed or changed: {previous['studio']}")
    for sample, model in catalog.items():
        if model["studio"] != STUDIO_URL + sample:
            raise ValueError(f"{sample} must use its stable Open in Studio URL")
    return len(lab_baseline)


def check_release(args) -> int:
    catalog = json.loads(args.catalog.read_text(encoding="utf-8"))
    baseline = json.loads(args.baseline.read_text(encoding="utf-8"))
    preserved = ensure_existing_links(catalog, baseline)

    readme = args.readme.read_text(encoding="utf-8")
    if render_readme(readme, catalog) != readme:
        raise ValueError("The generated README table differs from the release catalog")

    docs = DocsCatalog()
    docs.feed((args.docs / "asmenagerie/index.html").read_text(encoding="utf-8"))
    docs.close()
    expected = {m["studio"]: f"{m['system']} · {m['configuration']}" for m in catalog.values()}
    found = dict(docs.rows)
    if len(found) != len(docs.rows) or found != expected:
        differences = sorted(url for url in found.keys() | expected.keys() if found.get(url) != expected.get(url))
        detail = ", ".join(differences) if differences else "duplicate catalog links"
        raise ValueError(f"Built Docs labels or destinations differ from the release catalog: {detail}")

    subprocess.run([
        args.node, "--input-type=module", "-e", STUDIO_CHECK,
        str(args.studio.resolve()), str(args.catalog.resolve()), str(args.catalog_root.resolve()),
    ], check=True)
    print(f"Preserved {preserved} existing research launch URLs. README and Docs match all {len(catalog)} entries.")
    return preserved


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", required=True, type=Path)
    parser.add_argument("--baseline", required=True, type=Path, help="Manifest used for the previous public release")
    parser.add_argument("--readme", required=True, type=Path)
    parser.add_argument("--studio", required=True, type=Path, help="Built Studio directory")
    parser.add_argument("--docs", required=True, type=Path, help="Built Docs directory")
    parser.add_argument("--node", default="node", help="Node.js 22 or newer")
    parser.add_argument("--catalog-root", default=ROOT, type=Path, help="Git checkout with the pinned ZIP objects")
    try:
        check_release(parser.parse_args())
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Catalog link check failed: {error}\n")


if __name__ == "__main__":
    main()
