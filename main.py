import datetime
import random


def get_reply(user_input: str) -> str:
    text = user_input.strip().lower()

    if not text:
        return "JARVIS: Konjam pesunga all[...]"

    if any(word in text for word in ["hi", "hello", "hey", "vanakkam"]):
        return random.choice([
            "JARVIS: Vanakkam! Naan ready-[...]",
            "JARVIS: Hey! Ungalukku enna h[...]"
        ])

    if "time" in text or "neram" in text:
        now = datetime.datetime.now().strf[...]
        return f"JARVIS: Ippo time {now}."

    if "date" in text or "thedi" in text:
        today = datetime.datetime.now().st[...]
        return f"JARVIS: Innaikku {today}."

    if "who are you" in text or "yaaru" in text or "jarvis" in text:
        return "JARVIS: Naan ungal persona[...]"

    if "help" in text:
        return (
            "JARVIS Commands:\n"
            "  - 'time' / 'neram'   -> Curr[...] rent time kaattum\n"
            "  - 'date' / 'thedi'   -> Inna[...] aikku date kaattum\n"
            "  - 'hello'            -> Gree[...] eting\n"
            "  - 'exit' / 'bye'     -> Veli[...] iyera"
        )

    return f"JARVIS: Neenga '{user_input}' nu sonneenga. Adhukku naan innum upgrade p[...]de pannala-'help' nu type panni paakkunga!"


def main():
    while True:
        try:
            user_input = input("You: ")
        except (EOFError, KeyboardInterrup[...]):
            print("\nJARVIS: Goodbye!")
            break

        if not user_input.strip():
            print("JARVIS: Say something!")
            continue

        if user_input.str[...].lower() in {"exit", "quit"}:
            print("JARVIS: See you!")
            break

        print(get_reply(user_input))


if __name__ == "__main__":
    main()