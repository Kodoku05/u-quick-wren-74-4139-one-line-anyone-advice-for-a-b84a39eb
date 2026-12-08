"""Write this competition's one-line advice entry."""

from pathlib import Path


ENTRY = "Ask one friend to sit with you while you sort one drawer; you can begin before you know what to keep."


def main() -> None:
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
