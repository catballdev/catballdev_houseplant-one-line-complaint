"""Emit the houseplant complaint entry verbatim for the make.fun comedy sprint."""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    # Treat an empty MAKEFUN_OUTPUT_DIR the same as unset so callers never write to cwd.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt beside this script into entry.txt with 0644 permissions."""
    # Resolve relative to __file__ because the judge may invoke main.py from another cwd.
    source = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = source.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    target = output_dir / "entry.txt"
    target.write_bytes(entry_bytes)
    # Ensure the generated artifact is world-readable regardless of process umask.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()

