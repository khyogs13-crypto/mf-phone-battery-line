"""One deadpan line from a phone battery at 3%."""

from pathlib import Path

ENTRY = (
    "3% left. You left the charger by Maya's sofa, watched 47 "
    "fridge-restocks, and still expect me to navigate home. Bold plan."
)


def write_entry() -> Path:
    """Write to /output, falling back to ./output when it is unavailable."""
    for output in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(ENTRY, encoding="utf-8")
            return output
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or output/")


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert len(ENTRY.split()) <= 25, "entry must be 25 words or fewer"
    assert ENTRY.strip(), "entry must not be only whitespace"

    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
