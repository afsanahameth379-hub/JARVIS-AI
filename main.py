import datetime
import random


def get_reply(user_input: str) -> str:
    text = user_input.strip().lower()

    if not text:
        return "JARVIS: Konjam pesunga alladhu command type pannunga."

    if any(word in text for word in ["hi", "hello", "hey", "vanakkam"]):
        return random.choice([
            "JARVIS: Vanakkam! Naan ready-aa irukken. Enna help venum?",
            "JARVIS: Hey! Ungalukku enna help pannanum?",
        ])

    if "time" in text or "neram" in text:
        now = datetime.datetime.now().strftime("%I:%M %p")
        return f"JARVIS: Ippo time {now}."

    if "date" in text or "thedi" in text:
        today = datetime.datetime.now().strftime("%A, %d %B %Y")
        return f"JARVIS: Innaikku {today}."

    if "who are you" in text or "neenga yaaru" in text or "jarvis" == text:
        return "JARVIS: Naan ungal personal AI assistant—JARVIS."

    if "help" in text:
        return (
            "JARVIS Commands:\n"
            "  - 'time' / 'neram'  -> Current time kaattum\n"
            "  - 'date' / 'thedi'  -> Innaikku date kaattum\n"
            "  - 'hello'           -> Greeting\n"
            "  - 'exit' / 'bye'    -> Veliyera"
        )

    return f"JARVIS: Neenga '{user_input}' nu sonneenga. Adhukku naan innum upgrade pannala—'help' nu type panni paakkunga!"


def main():
    print("=== JARVIS Started (Type 'exit' to quit) ===")
    while True:
        try:
            user_input = input("\nYou: ")
        except (EOFError, KeyboardInterrupt):
            print("\nJARVIS: Bye! Take care.")
            break

        if user_input.strip().lower() in ["exit", "quit", "bye"]:
            print("JARVIS: Saridhaan, bye! Eppothum venumna koopdunga.")
            break

        print(get_reply(user_input))


if __name__ == "__main__":
    main()