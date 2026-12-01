from pathlib import Path
import os

ENTRY = (
    'Prompted "be brutally honest," reverted my auth.py fix, '
    "ran git push --force, then hit Regenerate on this review four times: "
    "5/5 stars."
)


MAX_CHARS = 140


def validate_entry(text: str) -> bytes:
    if not text or not text.strip():
        raise ValueError("Entry must not be empty or whitespace-only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters: {len(text)}.")
    return text.encode("utf-8")


def main() -> None:
    payload = validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(payload)


if __name__ == "__main__":
    main()
