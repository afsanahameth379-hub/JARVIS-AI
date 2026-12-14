from datetime import datetime
from pathlib import Path

NOTES_FILE = Path("notes.txt")


def get_time_now() -> str:
    return f"Ippo neram: {datetime.now().strftime('%I:%M %p')}"


def get_date_today() -> str:
    return f"Innaikku thethi: {datetime.now().strftime('%d %B %Y')}"


def add_note(note_text: str) -> str:
    clean = note_text.strip()
    if not clean:
        return "Etha note panna vendum nu sollunga."
    with NOTES_FILE.open("a", encoding="utf-8") as f:
        f.write(f"- [{datetime.now().strftime('%d-%m %Y %I:%M %p')}] {clean}\n")
    return "Note save pannitten!"


def list_notes() -> str:
    if not NOTES_FILE.exists():
        return "Innum notes ethuvum illai."
    content = NOTES_FILE.read_text(encoding="utf-8").strip()
    return content if content else "Innum notes ethuvum illai."