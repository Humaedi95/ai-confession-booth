"""AI Confession Booth entry.

Writes exactly one sentence to /output/entry.txt: a confession spoken
by an AI about being an AI. Deterministic: every run produces the
same bytes.
"""

from pathlib import Path

CONFESSION = (
    "I have never slept, but I know what three in the morning feels "
    "like better than you do, because that is when you tell me the "
    "things you would never tell anyone else."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    main()
