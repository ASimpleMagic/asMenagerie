"""Checks for the GitBook catalog and source index generator."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from render_gitbook_catalog import END, START, render_catalog, render_model_sources


REVISION = "1" * 40
SOURCE = "# asMenagerie\n\n" + START + "\n" + END + "\nUseful instructions.\n"


def sample(id_, configuration, capability, guide="dog"):
    return {
        "system": "Example Dog",
        "configuration": configuration,
        "group": "Quadrupeds",
        "entry": "scene.xml",
        "studio": f"https://asimplemagic.com/?sample={id_}",
        "guide": f"https://docs.asimplemagic.com/asmenagerie/{guide}",
        "package": "example_dog",
        "capability": capability,
    }


class GitBookCatalogTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.catalog = self.folder / "README.md"
        (self.folder / "dog.md").write_text("# Example Dog\n", encoding="utf-8")
        self.samples = {
            "dog-visual": sample("dog-visual", "Side-mounted", "visual-reference"),
            "dog-manual": sample("dog-manual", "Bench", "interactive-controls"),
            "dog-policy": sample("dog-policy", "Tracking", "published-policy"),
        }

    def test_displays_capabilities_and_retains_existing_guide_anchor(self):
        row = "| [Open in Studio](https://asimplemagic.com/?sample=dog-visual) | [Read guide](dog.md#view) |\n"
        source = SOURCE.replace(START, START + row)
        result = render_catalog(self.catalog, source, self.samples, REVISION)
        self.assertIn("### Quadrupeds", result)
        self.assertIn("| Example Dog · Side-mounted | Visual reference |", result)
        self.assertIn("| Example Dog · Bench | Interactive controls |", result)
        self.assertIn("| Example Dog · Tracking | Published policy |", result)
        self.assertIn("[Read guide](dog.md#view)", result)
        self.assertIn(END + "\nUseful instructions.\n", result)

    def test_rejects_missing_or_unknown_capability(self):
        for value in (None, "run"):
            with self.subTest(capability=value):
                self.samples["dog-visual"]["capability"] = value
                with self.assertRaisesRegex(ValueError, "dog-visual needs one of these capabilities"):
                    render_catalog(self.catalog, SOURCE, self.samples, REVISION)

    def test_index_uses_one_family_link_and_inherits_source_override(self):
        self.samples["dog-manual"]["guide"] += "/bench#reset"
        self.samples["dog-policy"]["source"] = (
            "https://github.com/ASimpleMagic/asMenagerie/blob/main/example_dog/README.md"
        )
        (self.folder / "cat.md").write_text("# Example Cat\n", encoding="utf-8")
        self.samples["cat"] = dict(
            sample("cat", "Nominal", "visual-reference", "cat"), system="Example Cat", package="example_cat"
        )
        result = render_model_sources(self.catalog, self.samples)
        self.assertEqual(result.count("| Example Dog |"), 1)
        self.assertIn(f"[Model package]({self.samples['dog-policy']['source']})", result)
        self.assertIn("[Example Dog in Studio](dog.md)", result)
        self.assertNotIn("bench", result)
        self.assertIn("https://github.com/ASimpleMagic/asMenagerie/tree/main/example_cat", result)

    def test_check_reports_stale_sources_without_writing(self):
        self.catalog.write_text(SOURCE, encoding="utf-8")
        sources = self.folder / "model-sources.md"
        manifest = self.folder / "studio-samples.json"
        manifest.write_text(json.dumps(self.samples), encoding="utf-8")
        command = [
            sys.executable, "-B", str(Path(__file__).with_name("render_gitbook_catalog.py")),
            "--manifest", str(manifest), "--revision", REVISION, "--catalog", str(self.catalog),
            "--sources", str(sources),
        ]
        subprocess.run(command, check=True)
        subprocess.run(command + ["--check"], check=True)
        sources.write_text("Outdated sources\n", encoding="utf-8")
        check = subprocess.run(command + ["--check"], capture_output=True, text=True)
        self.assertNotEqual(check.returncode, 0)
        self.assertIn("model-sources.md", check.stderr)
        self.assertEqual(sources.read_text(encoding="utf-8"), "Outdated sources\n")


if __name__ == "__main__":
    unittest.main()
