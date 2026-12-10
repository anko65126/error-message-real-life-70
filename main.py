"""Writes one real-life error message to /output/entry.txt."""

from pathlib import Path

MUG_REPORT = (
    "Error 0x3F9: since 9:12 I have reheated this coffee 4 times "
    "for 90 seconds each, and the microwave has filed for custody of the mug."
)


def emit_message() -> None:
    assert len(MUG_REPORT) <= 180 and len(MUG_REPORT.split()) <= 25
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(MUG_REPORT + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit_message()
