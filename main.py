"""Write the dying phone's one last line."""

import os
from pathlib import Path

LINE = (
    "At 1%, I opened Maps and typed 'heaven.' "
    "It says four minutes away, so please walk faster."
)
MAX_CHARS = 160


def write_entry() -> Path:
    if not LINE or len(LINE) >= MAX_CHARS:
        raise ValueError("line must stay under 160 characters")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"{len(LINE)} chars: {LINE} -> {written}")
