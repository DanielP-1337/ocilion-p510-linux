#!/usr/bin/env python3
"""Reproduce the P510 source inventory offline. Only the Python standard library is needed."""

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import tarfile

# These identify the exact inputs of the published comparison.
INPUTS = (
    ("linux-4.4.35.tar.gz", "08bdf20a689437c1543d15c8d8982dcaefa0c1326dfbc0e818451b10d2c83fd8"),
    ("fastboot.tar.bz2", "2227800d4704cd27f4a3228685c929f348c390f0b28466aa7d3c4a14589d3475"),
    ("u-boot-2015.04.tar.gz", "b7cc9d61eb958ed794918aef72a92f07f41315c164cd9ace5a6ca18e3db4b0e1"),
)
MODELS = re.compile(
    rb"mtk?[ _-]?5251|ocilion|(?:din[ _-]?)?4805v(?:ocl)?|din[ _-]?4805|"
    rb"(?<![a-z0-9])p[ _-]?510(?:uhd)?(?![a-z0-9])",
    re.IGNORECASE,
)
MODULES = (
    "common/spl/spl_mmc.c", "common/cmd_mmc.c", "drivers/mmc/mmc.c",
    "common/cmd_fastboot.c", "drivers/usb/gadget/f_fastboot.c",
)


def inventory(path, expected, scan):
    """Hash the input, then stream regular files without unpacking or executing them."""
    digest = hashlib.sha256()
    files, hits = {}, []
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
        if digest.hexdigest() != expected:
            raise ValueError(f"{path.name} has an unexpected SHA-256: {digest.hexdigest()}")
        size = stream.tell()
        stream.seek(0)
        with tarfile.open(fileobj=stream, mode="r|*") as archive:
            for entry in archive:
                if not entry.isfile():
                    continue
                # Ignore ./ and the archive-specific top directory.
                name = "/".join(PurePosixPath(entry.name).parts[1:])
                if not name or name in files:
                    raise ValueError(f"Unexpected member {entry.name!r}")
                with archive.extractfile(entry) as member:
                    data = member.read()
                files[name] = hashlib.sha256(data).digest()
                if scan and (MODELS.search(name.encode()) or MODELS.search(data)):
                    hits.append(name)
    info = {"bytes": size, "sha256": expected, "files": len(files),
            "c_files": sum(n.endswith(".c") for n in files)}
    if scan:
        info["model_match_paths"] = sorted(hits)
    return files, info


def report(folder):
    sources = {}
    trees = []
    for index, (filename, expected) in enumerate(INPUTS):
        tree, sources[filename] = inventory(folder / filename, expected, scan=index < 2)
        if index:
            trees.append(tree)
    vendor, upstream = trees
    both = vendor.keys() & upstream.keys()
    changed = sorted(name for name in both if vendor[name] != upstream[name])
    return {"inputs": sources, "fastboot_vs_u_boot": {
        "common": len(both),
        "identical": len(both) - len(changed),
        "different": changed,
        "vendor_only": len(vendor.keys() - upstream.keys()),
        "upstream_only": len(upstream.keys() - vendor.keys()),
        "selected_missing_modules": [n for n in MODULES if n in upstream and n not in vendor],
    }}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="directory with the three archives listed in docs")
    args = parser.parse_args()
    try:
        result = report(args.folder)
    except (ValueError, OSError, tarfile.TarError) as exc:
        parser.exit(1, f"Source check failed: {exc}\n")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
