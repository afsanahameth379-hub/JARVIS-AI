from datetime import datetime
from pathlib import Path

NOTES_FILE = Path("notes.txt")


def save_note(note_text: str) -> str:
    cleaned = note_text.strip()
    if not cleaned:
        return "Note empty-ah irukku. 'note <text>' nu ezhuthunga."
    with NOTES_FILE.open("a", encoding="utf-8") as f:
        f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M')}] {cleaned}\n")
    return f"Note save pannitten: {cleaned}"


def get_reply(user_text: str) -> str:
    text = user_text.strip()
    lower = text.lower()
    now = datetime.now()

    if not lower:
        return "Edhavadhu solunga, naan ketkuren."

    if any(word in lower for word in ("hi", "hello", "hey", "vanakkam")):
        return "Vanakkam! JARVIS ready. Enna help venum?"

    if "time" in lower or "neram" in lower:
        return f"Ippo neram: {now.strftime('%I:%M %p')}"

    if "date" in lower or "thethi" in lower:
        return f"Innaikku thethi: {now.strftime('%A, %d %B %Y')}"

    if "who are you" in lower or "jarvis" in lower:
        return "Naan JARVIS, ungaloda Python assistant."

    if lower.startswith("note "):
        return save_note(text[5:])

    if "help" in lower:
        return (
            "Commands:\n"
            "- 'hi' / 'hello' -> Greeting\n"
            "- 'time' / 'neram' -> Current time\n"
            "- 'date' / 'thethi' -> Today's date\n"
            "- 'note <text>' -> Note save pannum\n"
            "- 'exit' -> Quit"
        )

    return "Idhu enakku puriyala. 'help' nu type panni paarunga."


if __name__ == "__main__":
    print("JARVIS started. Type 'exit' to stop.")
    while True:
        try:
            query = input("You: ")
        except (KeyboardInterrupt, EOFError):
            print("\nJARVIS: Sari, apram paakkalam!")
            break

        if query.strip().lower() in ("exit", "quit", "bye"):
            print("JARVIS: Sari, apram paakkalam!")
            break

        print("JARVIS:", get_reply(query))