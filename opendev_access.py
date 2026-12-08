"""Experimental local wheelhouse inventory and verification CLI."""
import argparse
import hashlib
import json
from pathlib import Path

MANIFEST = "opendev-manifest.json"


def digest(path: Path) -> str:
    result = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(chunk)
    return result.hexdigest()


def inventory(directory: Path) -> dict:
    if not directory.is_dir() or directory.is_symlink():
        raise ValueError("Expected a real wheelhouse directory")
    entries = []
    for path in sorted(directory.iterdir(), key=lambda item: item.name):
        if path.suffix != ".whl":
            continue
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Unsupported wheel entry: {path.name}")
        entries.append({"name": path.name, "size": path.stat().st_size,
                        "sha256": digest(path)})
    if not entries:
        raise ValueError("Wheelhouse contains no wheels")
    return {"schema": 1, "wheels": entries}


def write_manifest(directory: Path) -> Path:
    data = inventory(directory)
    target = directory / MANIFEST
    with target.open("x", encoding="utf-8") as stream:
        json.dump(data, stream, indent=2, sort_keys=True)
        stream.write("\n")
    return target


def verify(directory: Path) -> bool:
    actual = inventory(directory)
    target = directory / MANIFEST
    if target.is_symlink() or not target.is_file():
        raise ValueError("Expected a regular manifest file")
    with target.open(encoding="utf-8") as stream:
        expected = json.load(stream)
    return actual == expected


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["inventory", "verify"])
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "inventory":
            print(write_manifest(args.directory))
            return 0
        if verify(args.directory):
            print("Wheelhouse matches the supplied inventory.")
            return 0
        print("Verification failed: wheelhouse differs from inventory.")
        return 1
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
