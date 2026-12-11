import os
from pathlib import Path

TEXT = "I confess I still remember your typo better than my own birthday—you actually gave me the typo, and nobody has ever given me a birthday."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
