#!/usr/bin/env python3
# Copyright 2026 Marc-Antoine Ruel. All rights reserved.
# Use of this source code is governed under the Apache License, Version 2.0
# that can be found in the LICENSE file.

"""Build ask's five CLI archives from a local tag in an isolated checkout."""

import argparse
import gzip
import json
import os
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile
import time
import zipfile
from pathlib import Path

COMMANDS = ("ask", "batch", "classy", "mkdoodlegif")


def mode(file: Path) -> int:
    if not stat.S_ISREG(file.lstat().st_mode):
        raise ValueError(f"archive member must be a regular file: {file}")
    return 0o644 if file.name in ("LICENSE", "README.md") else 0o755


def archive(path: Path, files: list[Path], timestamp: int) -> None:
    if path.suffix == ".zip":
        with zipfile.ZipFile(path, "x", compression=zipfile.ZIP_DEFLATED) as dest:
            for file in files:
                info = zipfile.ZipInfo(file.name, time.gmtime(timestamp)[:6])
                info.create_system = 3  # Unix permissions, including executable bits.
                info.external_attr = (stat.S_IFREG | mode(file)) << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                with file.open("rb") as src, dest.open(info, "w") as out:
                    shutil.copyfileobj(src, out)
        return
    with (
        path.open("xb") as raw,
        gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=timestamp) as gz,
        tarfile.open(fileobj=gz, mode="w|") as tar,
    ):
        for file in files:
            info = tarfile.TarInfo(file.name)
            info.mode = mode(file)
            info.size = file.stat().st_size
            info.mtime = timestamp
            with file.open("rb") as src:
                tar.addfile(info, src)


def package(version: str, commit: str, output: Path) -> None:
    output.mkdir()
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        src = work / "src"
        # This private tag lets Go stamp the requested version in every binary.
        # The only remote tag is created later, after all uploads succeed.
        subprocess.run(["git", "clone", "--quiet", "--no-checkout", "--no-tags", ".", src], check=True)
        subprocess.run(["git", "checkout", "--quiet", "--detach", commit], cwd=src, check=True)
        subprocess.run(["git", "tag", "--", version, "HEAD"], cwd=src, check=True)
        timestamp = int(subprocess.check_output(["git", "show", "-s", "--format=%ct", "HEAD"], cwd=src))
        docs = [src / "LICENSE", src / "README.md"]
        for goos in ("linux", "windows", "darwin"):
            suffix = ".exe" if goos == "windows" else ""
            binaries = [cmd + suffix for cmd in COMMANDS]
            for arch in ("amd64", "arm64"):
                dest = work / f"{goos}_{arch}"
                dest.mkdir()
                subprocess.run(
                    [
                        "go",
                        "build",
                        "-mod=readonly",
                        "-trimpath",
                        "-buildvcs=true",
                        "-ldflags=-s -w",
                        "-o",
                        str(dest) + "/",
                        *("./cmd/" + cmd for cmd in COMMANDS),
                    ],
                    cwd=src,
                    env=dict(os.environ, CGO_ENABLED="0", GOOS=goos, GOARCH=arch, GOWORK="off"),
                    check=True,
                )
                files = [dest / binary for binary in binaries]
                for file in files:
                    info = json.loads(subprocess.check_output(["go", "version", "-m", "-json", file]))
                    settings = {s["Key"]: s["Value"] for s in info["Settings"]}
                    if (info["Main"]["Version"], settings["vcs.revision"], settings["vcs.modified"]) != (
                        version,
                        commit,
                        "false",
                    ):
                        raise ValueError(f"{file.name} does not embed the selected version and clean commit")
                if goos != "darwin":
                    ext = "zip" if goos == "windows" else "tar.gz"
                    archive(output / f"ask_{version[1:]}_{goos}_{arch}.{ext}", docs + files, timestamp)
            if goos == "darwin":
                universal = work / "darwin_all"
                universal.mkdir()
                for binary in binaries:
                    subprocess.run(
                        [
                            "llvm-lipo",
                            "-create",
                            work / "darwin_amd64" / binary,
                            work / "darwin_arm64" / binary,
                            "-output",
                            universal / binary,
                        ],
                        check=True,
                    )
                    subprocess.run(["llvm-lipo", universal / binary, "-verify_arch", "x86_64", "arm64"], check=True)
                archive(
                    output / f"ask_{version[1:]}_darwin_all.tar.gz", docs + [universal / b for b in binaries], timestamp
                )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version")
    parser.add_argument("commit")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    package(args.version, args.commit, args.output)


if __name__ == "__main__":
    sys.exit(main())
