"""Placeholder loader for podcast transcripts.

This is a dummy file. It reads plain-text transcripts from a folder so the
rest of the project has something to call. The real format (JSON, SRT,
speaker labels, timestamps) is still to be decided by the team.
"""

from pathlib import Path

TRANSCRIPT_DIR = Path("transcripts")


def load_transcripts(folder):
    """Return a dict mapping each .txt file's name (no extension) to its text."""
    transcripts = {}
    for path in sorted(Path(folder).glob("*.txt")):
        transcripts[path.stem] = path.read_text(encoding="utf-8")
    return transcripts


def main():
    if not TRANSCRIPT_DIR.is_dir():
        print(f"No '{TRANSCRIPT_DIR}' folder found. Add .txt transcripts there.")
        return
    transcripts = load_transcripts(TRANSCRIPT_DIR)
    print(f"Loaded {len(transcripts)} transcript(s).")
    for name, text in transcripts.items():
        print(f"- {name}: {len(text.split())} words")


if __name__ == "__main__":
    main()
