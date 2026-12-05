import os
from pathlib import Path

ENTRY = "$46,870 — The flush cleared crowded longs, spot bids are rebuilding off the low, and thin weekend volume stalls the relief bounce at the first lower high."


def validate(entry: str) -> str:
    if not 1 <= len(entry) <= 280:
        raise ValueError("entry length out of range")
    if not entry.strip():
        raise ValueError("entry is blank")
    if entry.count("$") != 1:
        raise ValueError("entry must carry exactly one dollar target")
    entry.encode("utf-8")
    return entry


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(validate(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
