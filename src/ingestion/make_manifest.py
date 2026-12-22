import argparse
import hashlib
import json
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description="Build GeoSentinel raw data manifest.")
    parser.add_argument("--data-dir", type=Path, default=Path("data/raw"))
    parser.add_argument("--out", type=Path, default=Path("data/manifest.json"))
    args = parser.parse_args()

    entries = []
    if args.data_dir.exists():
        for p in sorted(args.data_dir.rglob("*")):
            if p.is_file() and not p.name.startswith("."):
                entries.append(
                    {
                        "rel_path": str(p.relative_to(args.data_dir)),
                        "size_bytes": p.stat().st_size,
                        "sha256": sha256_file(p),
                    }
                )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps({"files": entries}, indent=2) + "\n")
    print(f"Wrote {len(entries)} entries to {args.out}")


if __name__ == "__main__":
    main()
