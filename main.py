from datetime import datetime
from pathlib import Path
import random

NOTES_FILE = Path("notes.txt")


def save_note(note_text: str) -> str:
    cleaned = note_text.strip()
    if not cleaned:
        return "Note empty-ah irukku. 'note <text>' nu ezhuthunga."
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    with NOTES_FILE.open("a", encoding="utf-8") as f:
        f.write(f"[{stamp}] {cleaned}\n")
    return f"Note save pannitten: {cleaned}"


def get_reply(user_input: str) -> str:
    text = user_input.strip().lower()
    now = datetime.now()

    if not text:
        return "Konjam pesunga alladhu command type pannunga."

    if any(word in text for word in ("hi", "hello", "hey", "vanakkam")):
        return random.choice([
            "Vanakkam! Naan ready-aa irukken. Enna help venum?",
            "Hey! Ungalukku enna help pannanum?",
        ])

    if "time" in text or "neram" in text:
        return f"Ippo time {now.strftime('%I:%M %p')}."

    if "date" in text or "thethi" in text:
        return f"Innaikku {now.strftime('%A, %d %B %Y')}."

    if "who are you" in text or "jarvis" in text:
        return "Naan ungal personal AI assistant - JARVIS."

    if text.startswith("note "):
        return save_note(user_input.strip()[5:])

    if "help" in text:
        return (
            "JARVIS Commands:\n"
            "- 'time' / 'neram' -> Current time kaattum\n"
            "- 'date' / 'thethi' -> Innaikku date kaattum\n"
            "- 'hello' / 'hi' -> Greeting\n"
            "- 'note <text>' -> Note save pannum\n"
            "- 'exit' / 'bye' -> Veliya pogalam"
        )

    return f"Neenga '{user_input.strip()}' nu sonneenga. Adhukku naan innum upgrade pannala - 'help' nu type panni paakkunga!"


def main() -> None:
    print("JARVIS started. Type 'exit' or 'bye' to stop.")
    while True:
        try:
            user_input = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nJARVIS: Goodbye!")
            break

        cleaned = user_input.strip().lower()
        if not cleaned:
            print("JARVIS: Say something!")
            continue

        if cleaned in {"exit", "quit", "bye"}:
            print("JARVIS: See you!")
            break

        print("JARVIS:", get_reply(user_input))


if __name__ == "__main__":
    main()