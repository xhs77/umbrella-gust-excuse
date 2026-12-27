"""Write the one-line umbrella excuse entry to /output/entry.txt."""

from pathlib import Path

MAX_CHARS = 200


def main() -> None:
    source = Path(__file__).with_name("entry.txt")
    text = source.read_text(encoding="utf-8").strip()
    # Reject embedded line breaks and tabs so the judge sees one clean sentence.
    if any(ch in text for ch in "\n\r\t"):
        raise ValueError("entry must be a single line without tabs")
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
