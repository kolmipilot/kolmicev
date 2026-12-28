#!/usr/bin/env python3
"""
Author: kolmipilot

Builds the release of the pack: HEMTT builds and signs the pack's own addon, then the
signed PBOs and keys from the releases of the mods in sources.toml are added unchanged.

Usage: python tools/build_pack.py [--from FOLDER] [--threads N]
"""

import argparse
import re
import shutil
import subprocess
import sys
import tomllib
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent
RELEASES = ROOT / "releases"
PACK = "kolmicev"


def fail(message: str) -> None:
    """Print the message and stop."""
    sys.exit(f"ERROR: {message}")


def read_version() -> str:
    """Return the pack's version as major.minor.patch."""
    text = (ROOT / "addons" / "main" / "script_version.hpp").read_text(encoding="utf-8")
    parts = [re.search(rf"#define {name} (\d+)", text) for name in ("MAJOR", "MINOR", "PATCH")]
    if None in parts:
        fail("cannot read addons/main/script_version.hpp")
    return ".".join(part.group(1) for part in parts)


def check_versions(sources: list[dict]) -> None:
    """The versions the pack asks for in the game must be the ones it contains."""
    text = (ROOT / "addons" / "main" / "script_component.hpp").read_text(encoding="utf-8")
    found = {name: ".".join(numbers.split(", ")) for name, numbers in re.findall(r'\["(\w+)", \[([\d, ]+)\]\]', text)}
    if found != {source["prefix"]: source["version"] for source in sources}:
        fail(f"SOURCES in addons/main/script_component.hpp does not match sources.toml: {found}")


def add_source(source: dict, folder: Path | None, target: Path) -> None:
    """Copy the PBOs, signatures, keys and notices of one mod's release into the pack."""
    prefix = source["prefix"]
    archive = (folder or ROOT / source["path"] / "releases") / f"{prefix}_v{source['version']}.zip"
    if not archive.is_file():
        fail(f"{archive} not found. Release {prefix} {source['version']} first.")

    count = 0
    with zipfile.ZipFile(archive) as release:
        for entry in release.infolist():
            path = PurePosixPath(entry.filename.replace("\\", "/"))
            if entry.is_dir() or len(path.parts) < 2:
                continue
            inner = path.parts[1:]
            if inner == ("THIRD-PARTY-NOTICES.md",):
                output = target / "notices" / f"{prefix}.md"
            elif len(inner) == 2 and inner[0] in ("addons", "keys") and inner[1].startswith(f"{prefix}_"):
                output = target / inner[0] / inner[1]
                count += inner[1].endswith(".pbo")
            else:
                continue
            if output.exists():
                fail(f"{output.name} is in the pack twice")
            output.parent.mkdir(parents=True, exist_ok=True)
            with release.open(entry) as data, output.open("wb") as file:
                shutil.copyfileobj(data, file)
    if not count:
        fail(f"{archive.name} contains no addons of {prefix}")
    print(f"{prefix} {source['version']}: {count} addons")


def check(target: Path, sources: list[dict]) -> None:
    """Every PBO needs a signature that belongs to one of the keys, every mod its notices."""
    keys = {key.stem for key in (target / "keys").glob("*.bikey")}
    for pbo in (target / "addons").glob("*.pbo"):
        signatures = [file.name[len(pbo.name) + 1 : -len(".bisign")] for file in pbo.parent.glob(f"{pbo.name}.*.bisign")]
        if len(signatures) != 1 or signatures[0] not in keys:
            fail(f"{pbo.name} has no signature that belongs to a key in the pack")
    for source in sources:
        if not (target / "notices" / f"{source['prefix']}.md").is_file():
            fail(f"the release of {source['prefix']} has no THIRD-PARTY-NOTICES.md")


def main() -> None:
    """Build the pack."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--from", dest="folder", type=Path, help="folder with the release zips of the source mods")
    parser.add_argument("--threads", type=int, help="number of threads for HEMTT")
    args = parser.parse_args()

    sources = tomllib.loads((ROOT / "sources.toml").read_text(encoding="utf-8"))["source"]
    version = read_version()
    check_versions(sources)

    command = ["hemtt", "release", "--no-archive"]
    if args.threads:
        command += ["-t", str(args.threads)]
    if subprocess.run(command, cwd=ROOT, check=False).returncode:
        fail("hemtt release failed")

    target = RELEASES / f"@{PACK}"
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(ROOT / ".hemttout" / "release", target)
    for source in sources:
        add_source(source, args.folder, target)
    check(target, sources)

    archive = RELEASES / f"{PACK}_v{version}.zip"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as output:
        for file in sorted(target.rglob("*")):
            if file.is_file():
                output.write(file, file.relative_to(RELEASES))
    print(f"Pack {version}: {archive}")


if __name__ == "__main__":
    main()
