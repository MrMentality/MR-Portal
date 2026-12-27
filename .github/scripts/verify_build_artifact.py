#!/usr/bin/env python3
"""Validate the normal remapped Gradle artifact, without publishing it."""

import argparse
import hashlib
import json
from pathlib import Path
import zipfile


def verify(root: Path) -> tuple[Path, str]:
    props = dict(
        line.split("=", 1)
        for line in (root / "gradle.properties").read_text().splitlines()
        if line.strip() and not line.lstrip().startswith("#") and "=" in line
    )
    base, version = props["archives_base_name"], props["mod_version"]
    jar = root / "build" / "libs" / f"{base}-{version}.jar"
    expected = json.loads(
        (root / "src/main/resources/fabric.mod.json").read_text().replace("${version}", version)
    )
    with zipfile.ZipFile(jar) as archive:
        names = archive.namelist()
        if len(set(names)) != len(names):
            raise ValueError("duplicate JAR entries")
        corrupt = archive.testzip()
        if corrupt:
            raise ValueError(f"corrupt JAR entry: {corrupt}")
        actual = json.loads(archive.read("fabric.mod.json"))
        if actual != expected:
            raise ValueError("packaged fabric.mod.json differs from expanded source metadata")
        if archive.read(f"LICENSE_{base}") != (root / "LICENSE").read_bytes():
            raise ValueError("packaged license differs from the repository license")
        for entrypoints in expected["entrypoints"].values():
            for entrypoint in entrypoints:
                classfile = entrypoint.replace(".", "/") + ".class"
                if not archive.read(classfile).startswith(b"\xca\xfe\xba\xbe"):
                    raise ValueError(f"invalid entrypoint class: {classfile}")
    return jar, hashlib.sha256(jar.read_bytes()).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    jar, digest = verify(args.root)
    print(f"Verified playable JAR: {jar.name}")
    print(f"SHA-256: {digest}")


if __name__ == "__main__":
    main()
