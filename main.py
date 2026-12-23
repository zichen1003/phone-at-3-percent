"""Your Phone at 3%: A One-Line Comedy Contest.

Writes the one-line joke to /output/entry.txt (the path the make.fun
grader reads) and prints it. Falls back to ./output/entry.txt when
/output is not writable, so it also runs locally.
"""

from pathlib import Path

LINE = (
    "At 3%, my final confession: your charger was in your other pocket "
    "all along, and I let you ransack the car because it was funny."
)


def output_path() -> Path:
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        return preferred / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    path = output_path()
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
