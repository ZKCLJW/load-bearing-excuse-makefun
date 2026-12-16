"""Write the single excuse line for this make.fun entry."""

import os
from pathlib import Path

EXCUSE = (
    "I called it temporary, then three services started reading its retry "
    "flag as a feature flag — removing it now is a migration, not a cleanup."
)


def main() -> None:
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("excuse must fit the 1-200 character gate")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must stay on one line")
    if "temporary" not in text or "migration" not in text:
        raise ValueError("excuse lost its temporary-to-load-bearing arc")
    if "three services" not in text:
        raise ValueError("excuse must name who now depends on the workaround")
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
