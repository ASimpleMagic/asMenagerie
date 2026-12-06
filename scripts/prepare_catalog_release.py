"""Generate and check a coordinated Studio and Docs release from one catalog commit."""

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
from shutil import copyfileobj
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from check_studio_release import check_release, ensure_existing_links
from render_studio_catalog import ROOT, read_catalog, render_readme


CATALOG = "studio-samples.json"
README = ROOT / "README.md"
AGENT_MARKER = '<meta name="studio-hosted-agent" content="enabled">\n'


def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(ROOT), *args], encoding="utf-8")


def prepare_catalog(message: str, baseline: dict) -> str:
    catalog = read_catalog()
    ensure_existing_links(catalog, baseline)
    current_readme = README.read_text(encoding="utf-8")
    rendered = render_readme(current_readme, catalog)
    if rendered != render_readme(git("show", "HEAD:README.md"), catalog):
        raise ValueError("Commit README edits outside the generated table before preparing a catalog release")
    if rendered != current_readme:
        README.write_text(rendered, encoding="utf-8")
    if git("status", "--porcelain", "--", CATALOG, "README.md"):
        subprocess.run(
            ["git", "commit", "--only", "-m", message, "--", CATALOG, "README.md"],
            cwd=ROOT, check=True,
        )
    return git("rev-parse", "HEAD").strip()


def write_bundle(destination: Path, directory: Path, prefix: str) -> None:
    with ZipFile(destination, "w", ZIP_DEFLATED, compresslevel=4) as bundle:
        for file in sorted(directory.rglob("*")):
            if file.is_file():
                entry = ZipInfo.from_file(file, prefix + file.relative_to(directory).as_posix())
                entry.compress_type = ZIP_DEFLATED
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                with file.open("rb") as source, bundle.open(entry, "w") as target:
                    copyfileobj(source, target)
    with ZipFile(destination) as bundle:
        if bad := bundle.testzip():
            raise ValueError(f"Build archive failed integrity check at {bad}")


def package_release(folder: Path, studio: Path, docs: Path, commit: str) -> dict:
    index_path = studio / "index.html"
    index = index_path.read_text(encoding="utf-8")
    if index.count("<head>\n") != 1 or "<base " in index:
        raise ValueError("The Studio build must supply an unversioned index")
    if AGENT_MARKER not in index:
        index = index.replace("<head>\n", "<head>\n" + AGENT_MARKER, 1)
        index_path.write_text(index, encoding="utf-8")
    digest = sha256(commit.encode())
    for file in sorted(studio.rglob("*")):
        if file.is_file():
            digest.update(file.relative_to(studio).as_posix().encode() + b"\0")
            with file.open("rb") as stream:
                for block in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(block)

    release = digest.hexdigest()[:12]
    staged = f"studio-stage-{release}.zip"
    promoted = f"studio-promote-{release}.zip"
    docs_bundle = "docs.zip"
    write_bundle(folder / staged, studio, f"asimplemagic.com/releases/{release}/")
    with ZipFile(folder / promoted, "w", ZIP_DEFLATED) as bundle:
        entry = ZipInfo("asimplemagic.com/index.html")
        entry.create_system = 3
        entry.external_attr = 0o100644 << 16
        bundle.writestr(entry, index.replace(
            "<head>\n", f'<head>\n<base href="/releases/{release}/">\n', 1,
        ), compress_type=ZIP_DEFLATED)
    write_bundle(folder / docs_bundle, docs, "docs.asimplemagic.com/")
    return {"studioRelease": release, "studioStage": staged, "studioPromotion": promoted, "docs": docs_bundle}


def prepare(args) -> None:
    destination = args.output.resolve()
    if destination.exists():
        raise ValueError(f"Build destination already exists: {destination}")

    editor = args.studio_source.resolve() / "editor"
    docs_source = args.docs_source.resolve()
    build_script = editor / "build.py"
    astro = docs_source / "node_modules/astro/bin/astro.mjs"
    if not build_script.is_file() or not astro.is_file():
        raise ValueError("Supply the Studio checkout and a Docs checkout with its pnpm dependencies installed")
    runtime = (args.controller_runtime or editor / ".cache/mujoco-controller-4.0.1").resolve()
    if not all((runtime / file).is_file() for file in ("mujoco_studio.js", "mujoco_studio.wasm")):
        raise ValueError("Supply the controller-enabled MuJoCo runtime with --controller-runtime")
    node = str(args.node.resolve()) if args.node else "node"

    baseline_ref = args.baseline_ref
    if not baseline_ref:
        subprocess.run(["git", "fetch", "--no-tags", "origin", "main"], cwd=ROOT, check=True)
        baseline_ref = "FETCH_HEAD"
    baseline_commit = git("rev-parse", "--verify", f"{baseline_ref}^{{commit}}").strip()
    old_catalog = git("show", f"{baseline_commit}:{CATALOG}")
    baseline = json.loads(old_catalog)
    revision = prepare_catalog(args.message, baseline)
    print(f"Building Studio and Docs from catalog commit {revision}", flush=True)

    destination.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="catalog-build-", dir=destination.parent) as temporary:
        output = Path(temporary) / "release"
        output.mkdir()
        manifest = output / CATALOG
        manifest.write_text(git("show", f"{revision}:{CATALOG}"), encoding="utf-8")
        readme = output / "README.md"
        readme.write_text(git("show", f"{revision}:README.md"), encoding="utf-8")
        old = output / "baseline.json"
        old.write_text(old_catalog, encoding="utf-8")

        env = {**os.environ, "ASMENAGERIE_CATALOG_FILE": str(manifest), "ASMENAGERIE_CATALOG_REF": revision}
        studio, docs = output / "studio", output / "docs"
        studio_command = [
            sys.executable, "-B", str(build_script), "--controller-runtime", str(runtime), "--output", str(studio),
        ]
        for flag, path in (("--archive", args.stock_archive), ("--monaco-archive", args.monaco_archive),
                           ("--ort-archive", args.ort_archive)):
            if path:
                studio_command.extend((flag, str(path.resolve())))
        subprocess.run(studio_command, cwd=editor.parent, env=env, check=True)
        subprocess.run([node, str(astro), "build", "--outDir", str(docs)], cwd=docs_source, env=env, check=True)
        preserved = check_release(argparse.Namespace(
            catalog=manifest, baseline=old, readme=readme, studio=studio, docs=docs, node=node, catalog_root=ROOT,
        ))
        artifacts = package_release(output, studio, docs, revision)
        report = {
            "catalogCommit": revision, "baselineCommit": baseline_commit,
            "existingLinksVerified": preserved, "catalogLinksVerified": len(json.loads(manifest.read_text())),
            **artifacts,
        }
        (output / "verified-release.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        output.rename(destination)

    print(f"Verified release bundles are in {destination}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--studio-source", required=True, type=Path)
    parser.add_argument("--docs-source", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--message", default="Update the Studio catalog", help="Local commit message for catalog edits")
    parser.add_argument("--baseline-ref", help="Previously published catalog commit (default: fetch origin main)")
    parser.add_argument("--controller-runtime", type=Path, help="Controller-enabled MuJoCo JS/WASM directory")
    parser.add_argument("--stock-archive", type=Path, help="Override the Studio build's stock MuJoCo archive")
    parser.add_argument("--monaco-archive", type=Path)
    parser.add_argument("--ort-archive", type=Path)
    parser.add_argument("--node", type=Path, help="Node.js 22 or newer executable")
    try:
        prepare(parser.parse_args())
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Catalog release preparation failed: {error}\n")


if __name__ == "__main__":
    main()
