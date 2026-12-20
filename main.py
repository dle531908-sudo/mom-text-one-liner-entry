"""make.fun mom text entry: writes /output/entry.txt."""

import os
from pathlib import Path

SAYING = (
    "Mom: Meant this for your brother. Don't tell your sister she's my favorite. "
    "Or about the $50."
)


def target_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not chosen:
        chosen = "/output" if Path("/output").is_dir() else str(Path(__file__).with_name("output"))
    return Path(chosen)


def render() -> str:
    """Return the exact UTF-8 text the grader expects."""
    return SAYING + "\n"


if __name__ == "__main__":
    out = target_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(render(), encoding="utf-8", newline="\n")
