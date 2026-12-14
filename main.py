import os
from pathlib import Path


def build_entry():
    opening = "Honest answer: it was finished Tuesday."
    reason = (
        "I held it because Marcus approved the outline in four minutes "
        "without opening it \u2014 yesterday he asked me to walk him "
        "through 'my' deck, and I watched him take notes on his own "
        "approval."
    )
    return f"{opening} {reason}"


def main():
    entry = build_entry()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
