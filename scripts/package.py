"""Build a reproducible portable plugin ZIP and verify its contents."""

import argparse
import hashlib
import stat
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import yaml

from validate import ROOT, require, validate


def package(root=ROOT, output=None, tag=None):
    root = root.resolve()
    plugin, files = validate(root, tag)
    output = Path(output or root / "dist").resolve()
    output.mkdir(parents=True, exist_ok=True)
    archive = output / f"{plugin['name']}-v{plugin['version']}.zip"
    members = {path.relative_to(root).as_posix(): path for path in files}
    require(len(members) == len(files), "Duplicate package paths")
    with ZipFile(archive, "w", compression=ZIP_DEFLATED) as target:
        for name, path in sorted(members.items()):
            info = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            mode = 0o755 if path.stat().st_mode & 0o111 else 0o644
            info.external_attr = (stat.S_IFREG | mode) << 16
            target.writestr(info, path.read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(archive) as source:
        require(sorted(source.namelist()) == sorted(members), "Unexpected ZIP contents")
        require(source.testzip() is None, "ZIP integrity check failed")
        for name, path in members.items():
            require(source.read(name) == path.read_bytes(), f"ZIP content mismatch: {name}")
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    checksums = output / "SHA256SUMS"
    checksums.write_text(f"{digest}  {archive.name}\n", encoding="utf-8")
    print(f"Built {archive} ({len(members)} files); SHA-256 {digest}")
    return archive, checksums


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", help="Require this release tag to match the manifest version.")
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    try:
        package(output=args.output, tag=args.tag)
    except (ValueError, OSError, yaml.YAMLError) as error:
        parser.exit(1, f"Packaging failed: {error}\n")
